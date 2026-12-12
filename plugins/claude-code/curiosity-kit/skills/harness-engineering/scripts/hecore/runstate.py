"""Durable state for a bounded harness run: caps, receipts, stop states, resume and closeout.

The run never gains authority beyond its approved plan. A step that changes nothing
counts as a low-yield wave; one such wave stops the run for re-planning. The closeout
opens with the requested target and its recorded outcome, and states a cause only
from a recorded verifier receipt.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

from .common import HectlError, load_json, now_iso, sha256_file, write_json
from .plans import validate_plan

TERMINAL = {"waiting-input", "blocked", "exhausted", "failed", "cancelled", "completed"}


def _count(value, label: str, minimum: int = 0) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < minimum:
        raise HectlError(f"{label} must be an integer of at least {minimum}")
    return value


def init(state_path: Path, run_id: str, objective: str, plan: Path, max_steps: int, max_launches: int,
         unresolved: Optional[int], requirements: Optional[list[str]] = None) -> dict[str, Any]:
    if state_path.exists():
        raise HectlError(f"state already exists; resume it instead: {state_path}")
    if not plan.is_file():
        raise HectlError(f"approved plan not found: {plan}")
    plan_data = load_json(plan)
    errors = validate_plan(plan_data)
    if errors:
        raise HectlError("the run needs a valid approved plan: " + "; ".join(errors[:5]))
    if not objective.strip() or not run_id.strip():
        raise HectlError("run id and objective are required")
    _count(max_steps, "max_steps", 1)
    _count(max_launches, "max_launches")
    budget_cap = plan_data["resource_budget"]["max_task_launches"]
    if max_launches > budget_cap:
        raise HectlError(f"max_launches {max_launches} exceeds the plan's max_task_launches {budget_cap}")
    planned = plan_data["outcome"]["unresolved_before"]
    unresolved = planned if unresolved is None else _count(unresolved, "unresolved")
    requirements = list(requirements or [])
    if any(not isinstance(r, str) or not r.strip() for r in requirements) or len(set(requirements)) != len(requirements):
        raise HectlError("each --requirement is a distinct non-empty item from the user's request")
    state = {"schema_version": 1, "run_id": run_id, "objective": objective, "plan": str(plan.resolve()),
             "plan_sha256": sha256_file(plan), "plan_run_id": plan_data["run_id"], "state": "running", "created_at": now_iso(),
             "caps": {"max_steps": max_steps, "max_task_launches": max_launches, "max_low_yield_waves": 1},
             "unresolved": unresolved, "launches": 0, "low_yield_waves": 0, "steps": []}
    if requirements:
        state["requirements"] = requirements
    write_json(state_path, state)
    return state


def _load(state_path: Path) -> dict[str, Any]:
    state = load_json(state_path)
    if state.get("schema_version") != 1 or "steps" not in state:
        raise HectlError("not a run state file")
    return state


def step(state_path: Path, action: str, delta: str, unresolved: int, checks: list[str], launches: int,
         group: Optional[str]) -> dict[str, Any]:
    state = _load(state_path)
    if state["state"] in TERMINAL:
        raise HectlError(f"run is {state['state']}; start a new run or re-plan")
    if not action.strip():
        raise HectlError("each step names its action")
    _count(unresolved, "unresolved")
    _count(launches, "launches")
    if not _plan_unchanged(state):
        state["state"] = "blocked"
        state["stop_reason"] = "approved plan changed during the run"
        write_json(state_path, state)
        return state
    progressed = bool(delta.strip()) and unresolved <= state["unresolved"]
    receipt = {"n": len(state["steps"]) + 1, "at": now_iso(), "action": action, "approval_group": group,
               "target_delta": delta, "unresolved_before": state["unresolved"], "unresolved_after": unresolved,
               "checks": checks, "launches": launches, "progressed": progressed}
    state["steps"].append(receipt)
    state["unresolved"] = unresolved
    state["launches"] += launches
    if not progressed:
        state["low_yield_waves"] += 1
    if state["launches"] > state["caps"]["max_task_launches"]:
        state["state"], state["stop_reason"] = "exhausted", "task launch cap exceeded"
    elif state["low_yield_waves"] >= state["caps"]["max_low_yield_waves"] and not progressed:
        state["state"], state["stop_reason"] = "exhausted", "a wave produced no target-state change; re-plan"
    elif len(state["steps"]) >= state["caps"]["max_steps"] and unresolved > 0:
        state["state"], state["stop_reason"] = "exhausted", "step cap reached with work unresolved"
    write_json(state_path, state)
    return state


def stop(state_path: Path, new_state: str, reason: str, verifier_receipt: Optional[Path]) -> dict[str, Any]:
    state = _load(state_path)
    if new_state not in TERMINAL:
        raise HectlError(f"state must be one of {sorted(TERMINAL)}")
    if state["state"] in TERMINAL and state["state"] != new_state:
        raise HectlError(f"run already ended as {state['state']}; a terminal state is not renamed")
    if verifier_receipt and not verifier_receipt.is_file():
        raise HectlError(f"verifier receipt not found: {verifier_receipt}")
    receipt = load_json(verifier_receipt) if verifier_receipt else None
    completing = new_state == "completed"
    if completing:
        if not _plan_unchanged(state):
            raise HectlError("cannot complete: the approved plan changed or is missing")
        if state["unresolved"] != 0:
            raise HectlError(f"cannot complete with {state['unresolved']} unresolved required items")
        if receipt is None:
            raise HectlError("completion needs a verifier receipt file")
    if receipt is not None:
        # Every stop shares the structure, run identity and freshness checks; any other stop may
        # keep a genuine failed or unknown result as the evidence of what did not pass.
        problems = check_receipt(receipt, state, completing)
        if problems:
            raise HectlError(("verifier receipt does not support completion: " if completing else
                              "verifier receipt is not current evidence for this run: ") + "; ".join(problems))
        state["verifier_receipt"] = str(verifier_receipt.resolve())
        state["verifier_receipt_sha256"] = sha256_file(verifier_receipt)
        state["verifier_summary"] = {k: receipt.get(k) for k in
                                     ("candidate", "verified_at", "functional_result", "qualitative_result", "unresolved_required")}
        state["verifier_summary"]["checks"] = [c for c in receipt.get("checks", []) if isinstance(c, dict)]
    state["state"], state["stop_reason"], state["ended_at"] = new_state, reason, now_iso()
    write_json(state_path, state)
    return dict(state, closeout=closeout(state))


def _plan_unchanged(state: dict[str, Any]) -> bool:
    path = Path(state["plan"])
    return path.is_file() and sha256_file(path) == state["plan_sha256"]


def _last_change(state: dict[str, Any]) -> str:
    return state["steps"][-1]["at"] if state["steps"] else state["created_at"]


def _instant(value: Any) -> Optional[datetime]:
    """A timezone-aware ISO 8601 time, or None. Aware values compare as instants, whatever their offsets."""
    if not isinstance(value, str):
        return None
    try:
        # Python 3.9 needs the explicit UTC offset.
        parsed = datetime.fromisoformat(value[:-1] + "+00:00" if value.endswith("Z") else value)
    except ValueError:
        return None
    return parsed if parsed.utcoffset() is not None else None


def _time_error(value: Any, state: dict[str, Any]) -> str:
    verified = _instant(value)
    if verified is None:
        return "receipt requires a timezone-aware verification time"
    last = _instant(_last_change(state))
    if last is None:
        return "the run record has no timezone-aware time for its last step"
    if verified < last:
        return "receipt is older than the last recorded step"
    if verified > datetime.now(timezone.utc):
        return "receipt verification time is in the future"
    return ""


def _filled(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and not value.lstrip().startswith("[fill:")


def check_receipt(receipt: Any, state: dict[str, Any], completing: bool = True) -> list[str]:
    """The receipt contract from assets/templates/verifier-receipt.json. Parsing cannot prove the
    evidence is true; it can refuse a malformed, foreign or stale receipt for any stop, and for
    completion also one that records a failure or leaves a requested item uncovered."""
    if not isinstance(receipt, dict):
        return ["receipt must be a JSON object"]
    problems = []
    if type(receipt.get("schema_version")) is not int or receipt["schema_version"] != 1:
        problems.append("schema_version must be 1")
    if receipt.get("run_id") != state["run_id"]:
        problems.append("receipt run_id does not match this run")
    if not _filled(receipt.get("candidate")):
        problems.append("receipt needs the verified candidate revision or digest")
    functional, qualitative, open_items = (receipt.get(k) for k in ("functional_result", "qualitative_result", "unresolved_required"))
    if functional not in (("pass",) if completing else ("pass", "fail")):
        problems.append(f"functional_result is {functional!r}, not {'pass' if completing else 'pass or fail'}")
    if qualitative not in (("pass", "not-required") if completing else ("pass", "fail", "not-required")):
        problems.append(f"qualitative_result is {qualitative!r}, not pass{'' if completing else ', fail'} or not-required")
    if not isinstance(open_items, int) or isinstance(open_items, bool) or open_items < 0 or (completing and open_items != 0):
        problems.append("unresolved_required must be 0" if completing else "unresolved_required must be a non-negative integer")
    checks = receipt.get("checks")
    allowed = ("pass",) if completing else ("pass", "fail", "unknown")
    passed = set()
    if not isinstance(checks, list) or not checks:
        problems.append("checks must list every required check")
    else:
        for i, check in enumerate(checks):
            if (not isinstance(check, dict) or check.get("status") not in allowed
                    or not _filled(check.get("evidence")) or not _filled(check.get("check"))):
                problems.append(f"checks[{i}] is not a passing check with evidence" if completing else
                                f"checks[{i}] needs check, evidence and a status of pass, fail or unknown")
            elif check["status"] == "pass":
                passed.add(check["check"])
    if completing:
        for item in state.get("requirements", []):
            if item not in passed:
                problems.append(f"no passing check covers required item: {item}")
    time_error = _time_error(receipt.get("verified_at"), state)
    if time_error:
        problems.append(time_error)
    return problems


def _items(n: int) -> str:
    return f"{n} required item{'' if n == 1 else 's'}"


def closeout(state: dict[str, Any]) -> dict[str, Any]:
    """The reply's opening, composed from the recorded run: the requested target and its outcome come
    first, then the receipt's checks in their recorded order. Figures outside those checks come later."""
    target, outcome, unresolved = state["objective"], state["state"], state["unresolved"]
    summary = state.get("verifier_summary")
    # Only a receipt verified after the last step can supply a current cause or count.
    problem = ""
    if summary:
        # Earlier releases persisted some malformed receipts. Status must remain readable.
        receipt = dict(summary, schema_version=1, run_id=state["run_id"])
        problems = check_receipt(receipt, state, completing=outcome == "completed")
        problem = "; ".join(problems)
    if problem:
        summary = None
    verified = summary.get("unresolved_required") if summary else None
    if outcome == "completed" and problem:
        first = f'Requested target "{target}" was recorded complete, but its receipt does not verify completion.'
        detail = ""
    elif outcome == "completed":
        first = f'Requested target "{target}" is complete.'
        detail = f"Verifier receipt {Path(state['verifier_receipt']).name} records every required check passing."
    elif outcome == "running":
        first = f'Requested target "{target}" is not complete yet.'
        detail = f"The run is in progress with {_items(unresolved)} unresolved."
    else:
        first = f'Requested target "{target}" is not complete.'
        detail = f"The run stopped as {outcome} with {_items(unresolved)} unresolved."
        if isinstance(verified, int) and verified != unresolved:
            detail = (f"The run stopped as {outcome}. The verifier receipt records {_items(verified)} unresolved, "
                      f"while the run record says {unresolved}.")
    lines = [line for line in (first, detail) if line]
    if problem:
        lines.append("The recorded verifier receipt predates the last step, so it establishes no current cause."
                     if problem == "receipt is older than the last recorded step" else
                     f"The recorded verifier receipt is invalid ({problem}).")
    if summary:
        checks = summary["checks"]
        if checks:
            lines.append("Recorded checks, in order: " + "; ".join(
                f"{c.get('check')} {c.get('status')} ({c.get('evidence')})" for c in checks) + ".")
        failing = [str(c.get("check")) for c in checks if c.get("status") != "pass"]
        if failing and outcome != "completed":
            lines.append("The receipt shows these checks did not pass: " + ", ".join(failing) + ".")
    elif outcome not in ("completed", "running") and not problem:
        lines.append("No verifier receipt is recorded, so no cause is established by evidence. "
                     f"The stop reason was recorded without verification: {state.get('stop_reason')}.")
    passed = {c.get("check") for c in (summary or {}).get("checks", []) if c.get("status") == "pass"}
    uncovered = [r for r in state.get("requirements", []) if r not in passed]
    if uncovered and outcome != "completed":
        lines.append("Requested items without a passing check: " + "; ".join(uncovered) + ".")
    return {"target": target, "outcome": outcome, "complete": outcome == "completed" and not problem,
            "unresolved": verified if isinstance(verified, int) else unresolved, "run_unresolved": unresolved,
            "first_sentence": first, "opening": " ".join(lines)}


def status(state_path: Path) -> dict[str, Any]:
    state = _load(state_path)
    last = state["steps"][-1] if state["steps"] else None
    plan_ok = _plan_unchanged(state)
    nxt = ("resume: observe fresh state, choose one bounded action, record it with `run step`"
           if state["state"] == "running" and plan_ok else
           "re-plan: the approved plan changed" if not plan_ok else f"ended as {state['state']}")
    started = _instant(state.get("created_at"))
    elapsed = int((datetime.now(timezone.utc) - started).total_seconds()) if started else None
    return {"run_id": state["run_id"], "state": state["state"], "unresolved": state["unresolved"],
            "steps": len(state["steps"]), "elapsed_seconds": elapsed, "launches": state["launches"], "caps": state["caps"],
            "plan_unchanged": plan_ok, "last_step": last, "stop_reason": state.get("stop_reason"), "next": nxt,
            "closeout": closeout(state)}
