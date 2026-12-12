"""Deterministic over-constraint scan of persistent context. Read-only.

It finds the line-level patterns the context doctrine treats as model compensation
and the file-level shapes that suggest progressive disclosure. Advisory unhobbling
categories (boosters, rituals, stacked review, scaffolds, delegation, fixed sequences,
small caps) only flag lines for review; they never change the exit status. Judgement about
user policy versus compensation stays with the agent; the scanner only supplies evidence.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

FAIL, WARN, INFO = "FAIL", "WARN", "INFO"
CATALOGUE = "context-scan: catalogue"
IGNORE = "context-scan: ignore"


def _rx(*parts: str) -> list[re.Pattern]:
    return [re.compile(p, re.IGNORECASE) for p in parts]


# category -> (severity, action, reason, patterns)
RULES: dict[str, tuple[str, str, str, list[re.Pattern]]] = {
    "reasoning-echo": (FAIL, "remove", "Asking a model to expose its reasoning can trigger refusals and leaks working notes. Use the host's thinking or progress channel.", _rx(
        r"\bshow (?:your|its|the) (?:thinking|reasoning|thought process|work)\b",
        r"\b(?:explain|describe|walk through) (?:your|its) (?:internal )?reasoning\b",
        r"\b(?:echo|transcribe|reproduce|narrate|output|print) (?:your|its|the) (?:thinking|reasoning|thought process|chain of thought)\b",
        r"\bchain[- ]of[- ]thought\b",
        r"\breflect on (?:your|its) (?:reasoning|thinking)\b",
        r"\breason(?:ing)? (?:step by step )?(?:first|before) (?:you )?answer",
        r"\bthink (?:out loud|aloud)\b",
        r"<(?:reflection|thinking|scratchpad)>",
    )),
    "verification-instruction": (WARN, "review", "Explicit verify or double-check lines can cause over-verification on capable models. A signal to test with the target model, not proof the line is unneeded.", _rx(
        r"\bdouble[- ]check\b",
        r"\bre-?verify\b",
        r"\bverify (?:your|its|the) (?:own )?(?:work|answer|output|response|result)s?\b",
        r"\bfinal (?:verification|check) step\b",
        r"\bcheck (?:your|its) (?:own )?work\b",
        r"\bsubagent (?:to|that) (?:verify|check|double[- ]check)\b",
        r"\bscore (?:it |yourself )?(?:from )?0 ?(?:to|-) ?10\b",
    )),
    "anti-laziness": (WARN, "review", "Early-stopping compensation can drive over-elaboration. Test before removing.", _rx(
        r"\bbe (?:thorough|exhaustive|comprehensive)\b",
        r"\bdo ?n[o']t stop (?:early|until)\b",
        r"\bleave nothing out\b",
        r"\bcomplete (?:ALL|every single)\b",
        r"\bdo not be lazy\b",
        r"\bexhaustive(?:ly)?\b",
    )),
    "capitalised-emphasis": (WARN, "rewrite", "Shouted rules can read as conflicts; a plain statement is usually enough.", [
        re.compile(r"\b(?:CRITICAL|MANDATORY|YOU MUST|ALWAYS|NEVER|MUST NOT)\b|\bIMPORTANT:"),
    ]),
    "forced-summary": (WARN, "review", "Fixed-cadence summaries and restatements add noise unless the run needs them.", _rx(
        r"\bsummari[sz]e (?:after )?every \d+\b",
        r"\bafter every \d+ (?:tool calls|steps|turns)\b",
        r"\brestate (?:the )?(?:task|contract|plan|goal) (?:each|every|before)\b",
    )),
    "narration-suppression": (WARN, "review", "Suppressing progress updates can silence useful behavior. Check whether the reader needs them.", _rx(
        r"\bhold (?:all )?(?:findings|updates|results) (?:for|until) the (?:final|end)\b",
        r"\bdo not (?:send|give|write) (?:progress|interim) updates\b",
        r"\bno (?:interim|progress) (?:updates|messages)\b",
    )),
    "anti-formatting": (WARN, "rewrite", "Blanket formatting bans can remove structure the content needs. State when structure is wanted instead.", _rx(
        r"\b(?:use )?minimal formatting\b",
        r"\bno (?:bullet points|bullets|headers|headings|lists)\b",
        r"\bnever use (?:bullet points|bullets|headers|headings|lists|markdown)\b",
        r"\bavoid (?:bullet points|bullets|headers|headings|markdown)\b",
    )),
    "think-prompting": (WARN, "review", "Where the host offers reasoning or effort settings, prefer them over prompt pressure. Test with the target model.", _rx(
        r"\bthink (?:carefully|hard|deeply|step[- ]by[- ]step)\b",
        r"\btake a deep breath\b",
        r"\bultrathink\b",
    )),
    "subagent-pressure": (WARN, "rewrite", "Blanket spawning pressure over-delegates. Say when delegation helps instead.", _rx(
        r"\b(?:always|aggressively) (?:use|spawn|launch) (?:a |many |multiple )?(?:sub-?agents?|parallel agents)\b",
        r"\bspawn (?:multiple|several|many|as many) (?:sub-?agents|agents)\b",
    )),
    "tool-pressure": (WARN, "move", "Tool guidance belongs once, in the tool's own description.", _rx(
        r"\byou must (?:call|use) the \w+ tool\b",
        r"\bremember to (?:call|use) the \w+ tool\b",
        r"\balways (?:call|use) the \w+ tool (?:first|before)\b",
    )),
}

_N = r"(?:\d+|two|three|four|five|six|seven|eight|nine|ten)"

# Advisory unhobbling signals: WARN or INFO with action "review", never FAIL, so they never change the exit
# status. A match whose own sentence names the pattern to forbid or describe it (DESCRIPTIVE) is not flagged.
ADVISORY: dict[str, tuple[str, str, list[re.Pattern]]] = {
    "booster": (WARN, "Emphasis written for weaker models can make capable models over-cautious. Keep it only where it states real policy.", [
        re.compile(r"(?i)\bbe (?:very |extra |really )?careful\b|\bextra careful\b|\bthink (?:very|really|extra) (?:carefully|hard|deeply)\b"),
        re.compile(r"(?<!YOU )\bMUST\b(?! NOT)"),
    ]),
    "verification-ritual": (WARN, "Repeat-the-check rituals add cost without new evidence. One final check against written criteria usually suffices.", _rx(
        r"\blook (?:it |them |this )?up again\b",
        r"\bre-?check (?:every|each)\b",
        r"\bre-?read (?:the|your) (?:output|answer|response|draft)\b",
        r"\bgo back and (?:check|verify)\b",
        r"\bconfirm (?:it |this )?(?:again|once more)\b",
    )),
    "stacked-review": (WARN, "Per-step or stacked reviewers add cost without accuracy gains. Prefer one final reviewer over a few rounds, unless a written policy requires more.", _rx(
        rf"(?P<prohibition>\bnever\s+(?:use\s+)?)?\b{_N} (?:independent |separate |parallel )?(?:reviewers|judges|critics|verifiers)\b",
        r"\breview(?:s|ed|ing)? (?:after|at|on|for) (?:each|every) (?:step|stage|phase|task|tool call|milestone|edit|change|commit)\b",
        r"\breviewers? (?:for|per|on) (?:each|every)\b",
        r"\bafter (?:each|every) (?:step|stage|phase|task|edit|change),? (?:run |have |get |do )?(?:a |an )?(?:independent )?review",
    )),
    "reasoning-scaffold": (WARN, "Prompted reasoning scaffolds duplicate the host's own reasoning. Prefer the host's reasoning or effort settings.", _rx(
        r"<(?:brainstorm|think|analysis|thoughts?|inner_monologue)>",
        r"\bthink tool\b",
        r"\bwrite out (?:your |its )?(?:reasoning|thinking|thoughts)\b",
        r"\bbefore (?:answering|responding|you answer|you respond),? (?:first )?(?:list|brainstorm|outline|write out)\b",
    )),
    "mandatory-delegation": (WARN, "Fixed team sizes and mandatory delegation mis-size work. Say when delegation helps and let the task set the count.", _rx(
        r"\b(?:always|must) delegate\b",
        rf"\bat least {_N} (?:sub-?agents|agents|workers|helpers)\b",
        rf"(?P<prohibition>\bnever\s+)?\b(?:spawn|launch|use exactly|exactly) {_N} (?:sub-?agents|parallel agents|agents|workers)\b",
        r"\b(?:each|every) (?:file|item|task|ticket) (?:to|gets) (?:its own|a separate|a) (?:worker|agent|sub-?agent)\b",
    )),
    "fixed-sequence": (INFO, "A fixed order without a stated reason narrows how a capable model works. Say when and why the order matters, or drop it.", _rx(
        r"\bfollow (?:these|the) (?:\d+ |exact )?steps (?:in order|exactly)\b",
        r"\bin exactly this order\b",
    )),
}
SMALL_CAP = 20
SMALL_TOKEN_CAP = 4000
# Read a complete cap, not the first group of a number such as 8,000.
# A suffix, decimal or exponent (8k, 8.5, 1e4) is not a supported literal, so no cap is read from it.
CAP_NUMBER = r"(?:\d{1,3}(?:[,_]\d{3})+|\d+)(?!\w|[,_.]\d)"
CAP = re.compile(rf"\bmax[_ -]?(?P<u1>turns|steps|iterations|tool[_ ]calls|tokens)\s*[:=]\s*(?P<n1>{CAP_NUMBER})"
                 rf"|\bstop after (?P<n2>{CAP_NUMBER}) (?P<u2>turns|steps|tool calls|attempts|iterations)\b"
                 rf"|\b(?:limit|cap)\b.{{0,40}}?\bto (?P<n3>{CAP_NUMBER}) (?P<u3>tool calls|turns|steps|iterations|tokens)\b", re.IGNORECASE)
CAP_REASON = ("A small fixed cap can end useful work early. Size it to the task, give the run a time or progress signal, "
              "and say how it reports a blocker.")
STEP_HEAD = re.compile(r"^\s{0,3}(?:#{1,6}\s*|\*\*)(?:step|phase|stage)\s+\d+\b", re.IGNORECASE)
REASON_WORD = re.compile(r"\b(?:because|so that|why|otherwise|the reason)\b", re.IGNORECASE)
STEP_LIMIT = 5


SENTENCE_END = re.compile(r"[.!?;]\s")


ADVERSATIVE = re.compile(r"\s(?:but|however)\b", re.IGNORECASE)
NEGATING = re.compile(r"not|don't|avoid|never write|never add|no need|do not (?:use|add|write|instruct)", re.IGNORECASE)


def _described(line: str, start: int, end: int) -> bool:
    """Whether the match at start..end is named to forbid or describe it (DESCRIPTIVE).

    A negating word counts only inside the match's own clause, bounded by "but"/"however" on both
    sides, so a prohibition in the other clause of a mixed sentence never hides a requirement in
    either order. Other descriptive words (removed, legacy, rather than...) cover the whole sentence."""
    before = [m.end() for m in SENTENCE_END.finditer(line, 0, start)]
    begin = before[-1] if before else 0
    after = SENTENCE_END.search(line, end)
    stop = after.start() + 1 if after else len(line)
    turns = [m.end() for m in ADVERSATIVE.finditer(line, begin, start)]
    turn = ADVERSATIVE.search(line, end, stop)
    clause = line[turns[-1] if turns else begin:turn.start() if turn else stop]
    return bool(DESCRIPTIVE.search(clause)) or any(
        not NEGATING.fullmatch(m.group(0)) for m in DESCRIPTIVE.finditer(line[begin:stop]))


CLAUSE_END = re.compile(r"[.!?;,:]\s|\s(?:but|then|however)\s", re.IGNORECASE)
# A plain negation earlier in the match's own clause forbids the action rather than requiring it.
NEGATED = re.compile(r"\b(?:never|not|no|don't|avoid|without)\b", re.IGNORECASE)


def _negated(line: str, start: int) -> bool:
    ends = [m.end() for m in CLAUSE_END.finditer(line, 0, start)]
    return bool(NEGATED.search(line[ends[-1] if ends else 0:start]))


def _flagged(patterns: list[re.Pattern], line: str) -> bool:
    return any(not m.groupdict().get("prohibition") and not _negated(line, m.start())
               and not _described(line, m.start(), m.end())
               for p in patterns for m in p.finditer(line))


def _small_cap(line: str) -> bool:
    for match in CAP.finditer(line):
        if _described(line, match.start(), match.end()):
            continue
        unit = next(match.group(k) for k in ("u1", "u2", "u3") if match.group(k))
        digits = next(match.group(k) for k in ("n1", "n2", "n3") if match.group(k))
        number = int(digits.replace(",", "").replace("_", ""))
        if number <= (SMALL_TOKEN_CAP if unit.lower() == "tokens" else SMALL_CAP):
            return True
    return False


DESCRIPTIVE = re.compile(
    r"\b(?:not|never write|never add|avoid|remove[sd]?|removing|removal|delete[sd]?|cut|strip|ban(?:ned)?|"
    r"forbid(?:den)?|instead of|rather than|no need|legacy|obsolete|stale|used to|previously|anti-pattern|"
    r"compensat\w*|deprune|don't|do not (?:use|add|write|instruct))\b", re.IGNORECASE)
PROHIBITION = re.compile(r"^\s*(?:[-*]|\d+[.)])?\s*(?:Do not|Don't|Never|Avoid|No)\b", re.IGNORECASE)
EXAMPLE_HEAD = re.compile(r"^\s{0,3}#{1,6}\s.*\bexamples?\b", re.IGNORECASE)
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")

PROHIBITION_LIMIT = 8
WORD_LIMIT = 800
EXAMPLE_LIMIT = 3


VERIFICATION_POLICIES = ("review-all", "keep-one")
REPEAT_CHECK = re.compile(r"double[- ]check|re-?verify", re.IGNORECASE)


def scan_text(path: str, text: str, long_run: bool = False, verification_policy: str = "review-all") -> list[dict[str, Any]]:
    """Signals for judgement and testing, not proof. `verification_policy`: review-all flags every
    verification line; keep-one keeps the first test-your-work line and flags the rest."""
    kept_one = False
    lines = text.splitlines()
    head = "\n".join(lines[:20])
    findings: list[dict[str, Any]] = []
    fence = None
    prohibitions = 0
    examples = 0
    body_words = 0
    steps = 0
    reasons = 0
    catalogue = CATALOGUE in head
    for number, line in enumerate(lines, 1):
        marker = FENCE.match(line)
        if marker:
            token = marker.group(1)[0]
            fence = None if fence == token else (fence or token)
            continue
        if fence:
            continue
        body_words += len(line.split())
        if PROHIBITION.match(line):
            prohibitions += 1
        if EXAMPLE_HEAD.match(line):
            examples += 1
        if catalogue or IGNORE in line:
            continue
        for category, (severity, action, reason, patterns) in RULES.items():
            if not any(p.search(line) for p in patterns):
                continue
            level = severity
            note = reason
            if (severity == FAIL or category == "verification-instruction") and DESCRIPTIVE.search(line):
                level, note = INFO, "Names the pattern to forbid or describe it. Confirm by hand. " + reason
            elif category == "verification-instruction" and long_run:
                level, note = INFO, "Often kept in a long unattended run where no person reviews intermediate work. " + reason
            elif (category == "verification-instruction" and verification_policy == "keep-one"
                  and not kept_one and not REPEAT_CHECK.search(line)):
                kept_one = True
                level, note = INFO, "Kept as the one test-your-work line under --verification-policy keep-one. " + reason
            findings.append({"file": path, "line": number, "category": category, "severity": level,
                             "text": line.strip()[:240], "reason": note, "action": action})
        if STEP_HEAD.match(line):
            steps += 1
        if REASON_WORD.search(line):
            reasons += 1
        for category, (level, note, patterns) in ADVISORY.items():
            if _flagged(patterns, line):
                findings.append({"file": path, "line": number, "category": category, "severity": level,
                                 "text": line.strip()[:240], "reason": note, "action": "review"})
        if _small_cap(line):
            findings.append({"file": path, "line": number, "category": "undersized-limit", "severity": INFO,
                             "text": line.strip()[:240], "reason": CAP_REASON, "action": "review"})
    if not catalogue:
        if steps >= STEP_LIMIT and not reasons:
            findings.append({"file": path, "line": 0, "category": "fixed-sequence", "severity": INFO,
                             "text": f"{steps} numbered step or phase headings and no reason line",
                             "reason": ADVISORY["fixed-sequence"][1], "action": "review"})
        if prohibitions >= PROHIBITION_LIMIT:
            findings.append({"file": path, "line": 0, "category": "prohibition-density", "severity": WARN,
                             "text": f"{prohibitions} prohibition lines",
                             "reason": "Long prohibition lists conflict. Describe the wanted shape once.", "action": "rewrite"})
        if body_words >= WORD_LIMIT:
            findings.append({"file": path, "line": 0, "category": "progressive-disclosure", "severity": INFO,
                             "text": f"{body_words} words outside code",
                             "reason": "Detail only some tasks need can load on demand from a linked file.", "action": "move"})
        if examples >= EXAMPLE_LIMIT:
            findings.append({"file": path, "line": 0, "category": "example-weight", "severity": INFO,
                             "text": f"{examples} example sections",
                             "reason": "Examples narrow exploration. Prefer interface design or a test fixture.", "action": "rewrite"})
    return findings


def collect(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        path = Path(raw).expanduser()
        if path.is_dir():
            files.extend(sorted(p for p in path.rglob("*.md") if ".git" not in p.parts))
        elif path.is_file():
            files.append(path)
    return files


def scan_paths(paths: list[str], long_run: bool = False, verification_policy: str = "review-all") -> dict[str, Any]:
    files = collect(paths)
    rows: list[dict[str, Any]] = []
    for path in files:
        found = scan_text(str(path), path.read_text(encoding="utf-8", errors="replace"), long_run, verification_policy)
        rows.extend(found or [{"file": str(path), "line": 0, "category": "clean", "severity": INFO,
                               "text": "", "reason": "No scanner findings.", "action": "keep"}])
    order = {"reasoning-echo": 0, "verification-instruction": 1}
    rank = {FAIL: 0, WARN: 1, INFO: 2}
    rows.sort(key=lambda r: (rank[r["severity"]], order.get(r["category"], 2), r["file"], r["line"]))
    counts = {level: sum(1 for r in rows if r["severity"] == level and r["category"] != "clean") for level in (FAIL, WARN, INFO)}
    return {"files": len(files), "counts": counts, "findings": rows}
