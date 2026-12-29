"""Render scene pages, shot lists and per-target shot prompts with dependency digests.

Pure: takes the validated project dict and selected profile dicts, returns bytes.
Nothing here writes files, runs commands or contacts a service.
"""
import hashlib
import json
from typing import NamedTuple, Optional, Tuple

from .vocab import Invalid

RENDER_VERSION = 1  # scene pages and shot lists
PROMPT_VERSION = 2  # prompt text changed; pages did not, so they keep their own version
SCENE_KEYS = ("id", "title", "dramatic_question", "location", "geography")
ROLE = {"character": "character identity", "prop": "prop state", "location": "location space"}
USE = {
    "character": "Take identity only from it; pose, framing and viewpoint come from this prompt.",
    "prop": "Take this prop state only from it; placement comes from this prompt.",
    "location": ("Take the geography of the space only from it; "
                 "camera, composition and colour come from this prompt."),
}


class Expected(NamedTuple):
    data: bytes
    dependency_sha256: str
    owner: Optional[Tuple[str, str]]


def _digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _geography(g):
    lines = [g["text"]]
    if g["landmarks"]:
        lines.append("Landmarks: " + ", ".join(g["landmarks"]))
    lines += [f"Camera side: {g['camera_side']}", f"Reverse: {g['reverse_rule']}"]
    return "\n".join(lines)


def _token(profile, asset, index):
    tmpl = profile.get("reference_token_template") or "{tag}"
    tok = tmpl.replace("{index}", str(index)).replace("{tag}", asset["tag"])
    return tok if "{tag}" in tmpl else f"{tok} = {asset['tag']}"


def _roster(label, items):
    names = ", ".join(a["tag"] for a in items)
    return f"{label} in frame: exactly {len(items)}" + (f" ({names})." if items else ".")


def _blocks(project, profile, scene, shot, assets):
    f = project["formula"]
    where = f"{scene['id']}/{shot['id']}"
    cast = [assets[e["asset"]] for e in shot["active"]]
    if len({a["tag"] for a in cast}) != len(cast):
        raise Invalid(f"shot {where} binds the same reference twice")
    people = [a for a in cast if a["kind"] == "character"]
    props = [a for a in cast if a["kind"] == "prop"]
    if sorted(e["asset"] for e in shot["first_frame"]) != sorted(a["id"] for a in people + props):
        raise Invalid(f"first frame of {where} must place each active character and prop once")

    ctx = [f"Scene: {scene['title']}", f"Question: {scene['dramatic_question']}",
           f"Shot purpose: {shot['purpose']}"]
    if shot.get("from_shot"):
        ctx.append("Continuity: this shot picks up from the final frame of an earlier shot. "
                   "Match its positions, light and object states.")

    refs = []
    for index, a in enumerate(cast, 1):
        use = a.get("inheritance_clause") if a["kind"] == "location" else None
        refs.append(f"{_token(profile, a, index)} ({ROLE[a['kind']]}): "
                    f"{a['descriptor']} {use or USE[a['kind']]}")

    ff = [_roster("Characters", people) + (" Nobody else appears." if people else " No person appears."),
          _roster("Props", props)]
    for e in shot["first_frame"]:
        a = assets[e["asset"]]
        line = f"{a['tag']}: {e['distance_m']} m from {e['landmark']}, {e['frame_side']} side of frame"
        if e.get("gaze"):
            line += f", {'gaze' if a['kind'] == 'character' else 'orientation'} {e['gaze']}"
        ff.append(line)

    act = [f"Runs {shot['duration']} s."]
    for ident in shot.get("state_changes", {}):
        now = next((a for a in cast if a["identity"] == ident), None)
        if now is None:
            raise Invalid(f"state change in {where} names {ident!r}, which is not active")
        act.append(f"Current state of {now['tag']}: {now['descriptor']}")
    act += [f"{b['start']}-{b['end']} s: {b['action']}" for b in shot["beats"]]

    by_id = {a["id"]: a for a in people}
    for d in shot["dialogue"]:
        if d["speaker"] not in by_id:
            raise Invalid(f"speaker {d['speaker']!r} in {where} is not an active character id")
    speakers = {d["speaker"] for d in shot["dialogue"]}
    aud = []
    for n, d in enumerate(shot["dialogue"], 1):
        a = by_id[d["speaker"]]
        aud += [f"Line {n} speaker: {a['tag']}", f"  Voice: {a['voice']}",
                f"  Says exactly: \"{d['line']}\""]
        if d.get("action"):
            aud.append(f"  Action while speaking: {d['action']}")
        if d.get("reaction"):
            aud.append(f"  Reaction: {d['reaction']}")
        others = [p["tag"] for p in people if p["id"] in speakers and p["id"] != a["id"]]
        if others:
            aud.append("  Silent during this line: " + ", ".join(others))
    quiet = [p["tag"] for p in people if p["id"] not in speakers]
    if quiet:
        aud.append("Silent for the whole shot: " + ", ".join(quiet))
    if not people:
        aud.append("No character is in this shot, so nobody speaks.")
    aud.append(f"Diegetic sound: {shot['sfx']}" if shot.get("sfx")
               else "Diegetic sound: the natural ambience of this location only.")
    aud.append("Music is added in post, so the soundtrack carries diegetic sound only.")
    if f.get("silence_rule"):
        aud.append(f["silence_rule"])

    if people:
        acting, acts = shot["acting"], []
        for a in people:
            key = next((k for k in (a["id"], a["tag"], a["identity"]) if k in acting), None)
            if key is None:
                raise Invalid(f"no acting direction for {a['tag']} in {where}")
            acts.append(f"{a['tag']}: {acting[key]}")
    else:
        carry = ", ".join(p["tag"] for p in props) or "the location"
        acts = [f"No character performs in this shot. "
                f"The moment rests on {carry} and the action as written."]

    light = shot["light"]
    return {
        "scene_context": "\n".join(ctx),
        "references": "\n".join(refs),
        "location_map": _geography(scene["geography"]),
        "first_frame": "\n".join(ff),
        "format": " ".join(x for x in (profile.get("format_prefix"), shot["format"]) if x),
        "optics": shot["optics"],
        "camera": shot["camera"],
        "action": "\n".join(act),
        "physics": shot["physics"],
        "lighting": f"One source: {light['source']}\nMotivation: {light['motivation']}",
        "audio": "\n".join(aud),
        "acting": "\n".join(acts),
        "style": f["style_constant"],
        "quality": shot["quality"],
        "constraints": "\n".join("- " + c for c in shot["constraints"]),
        "technical": shot["technical"],
    }


def _layout(formula):
    if formula.get("layout"):
        return [(g["heading"], g["blocks"]) for g in formula["layout"]]
    return [(f"[{name}]", [name]) for name in formula["blocks"]]


def _render(formula, blocks):
    groups = []
    for heading, names in _layout(formula):
        groups.append("\n".join([heading] + [blocks[n] for n in names if blocks[n]]))
    return "\n\n".join(groups) + "\n"


def _prompt_dep(project, profile, key, index, assets, memo):
    if key in memo:
        if memo[key] is None:
            raise Invalid(f"from_shot loop at {key[0]}/{key[1]}")
        return memo[key]
    memo[key] = None
    scene, shot = index[key]
    # each active state is its own asset; an earlier state of the same identity is not an input here
    bound = [assets[e["asset"]] for e in shot["active"]]
    dep = {"render": PROMPT_VERSION, "formula": project["formula"], "profile": profile,
           "scene": {k: scene[k] for k in SCENE_KEYS}, "shot": shot, "assets": bound}
    if shot.get("from_shot"):
        parent = tuple(shot["from_shot"].split("/", 1))
        if parent not in index:
            raise Invalid(f"from_shot {shot['from_shot']!r} names no shot")
        dep["from"] = _prompt_dep(project, profile, parent, index, assets, memo)
    memo[key] = _digest(dep)
    return memo[key]


def _put(out, seen, path, expected):
    folded = path.casefold()
    if folded in seen:
        raise Invalid(f"output {path} collides with {seen[folded]}")
    seen[folded] = path
    out[path] = expected


def expect(project, profiles):
    assets = {a["id"]: a for a in project["assets"]}
    index = {(sc["id"], sh["id"]): (sc, sh) for sc in project["scenes"] for sh in sc["shots"]}
    out, seen = {}, {}
    for sc in project["scenes"]:
        page = (f"# {sc['title']}\n\nQuestion: {sc['dramatic_question']}\nLocation: {sc['location']}\n\n"
                f"## Geography\n\n{_geography(sc['geography'])}\n\n## Scene\n\n{sc['prose']}\n")
        page_dep = {"render": RENDER_VERSION, "page": "scene",
                    "scene": {k: sc[k] for k in SCENE_KEYS + ("prose",)}}
        _put(out, seen, f"scenes/{sc['id']}.md", Expected(page.encode("utf-8"), _digest(page_dep), None))
        rows = [{k: sh.get(k) for k in ("id", "duration", "purpose", "from_shot")} for sh in sc["shots"]]
        lines = [f"# Shots: {sc['title']}", ""]
        for r in rows:
            tail = f" Continues from {r['from_shot']}." if r["from_shot"] else ""
            lines.append(f"- {r['id']} ({r['duration']} s): {r['purpose']}{tail}")
        list_dep = {"render": RENDER_VERSION, "page": "shotlist", "title": sc["title"], "shots": rows}
        _put(out, seen, f"shotlists/{sc['id']}.md",
             Expected(("\n".join(lines) + "\n").encode("utf-8"), _digest(list_dep), None))
    for profile in profiles:
        memo = {}
        for key, (sc, sh) in index.items():
            text = _render(project["formula"], _blocks(project, profile, sc, sh, assets))
            dep = _prompt_dep(project, profile, key, index, assets, memo)
            _put(out, seen, f"prompts/{profile['id']}/{key[0]}--{key[1]}.txt",
                 Expected(text.encode("utf-8"), dep, key))
    return out
