"""Load and validate film project and target profile JSON.

Both loaders return the parsed JSON exactly as written. Validation never
trims, fills or reorders a value. Every problem is reported together in one
Invalid message, one "where: what to fix" line each, before compilation.
"""
import json
import math
import re
from pathlib import Path

BLOCKS = ("scene_context", "references", "location_map", "first_frame", "format",
          "optics", "camera", "action", "physics", "lighting", "audio", "acting",
          "style", "quality", "constraints", "technical")
ROLES = {"character": "identity", "prop": "prop-state", "location": "geography"}
DEFAULT_TOKEN_TEMPLATE = "{tag}"  # meaning of an absent reference_token_template
DESCRIPTOR_POLICY = "verbatim"  # the only accepted formula.descriptor_policy
TOKEN_TEMPLATES = ("{tag}", "@Image {index}")  # the only reference token forms a profile may use
GENERIC = {
    "id": "generic",
    "label": "Generic tag reference",
    "captured": "2026-12-28",
    "source": "built into film.py",
    "reference_token_template": "{tag}",
    "capability_status": "portable text only; no service capability claimed",
}

_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
_TAG = re.compile(r"@[A-Za-z0-9_-]+")
_TARGET = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")
_SHA = re.compile(r"[0-9a-f]{64}")
_WORD = re.compile(r"[^\W_]+(?:['\u2019][^\W_]+)*")
_QUOTES = ('"', "\u201c", "\u201d", "\u00ab", "\u00bb")
_STOP = re.compile(r"[.!?\u2026]+(?=\s|$)")
_HEADING = re.compile(r"\[[^\[\]]*\]")  # the shape of a default block heading
# shortcut: a word list misses negatives such as "fails to"; extend it when review finds one.
_NEGATIVE = re.compile(r"\b(?:not|no|never|none|nobody|nothing|nowhere|neither|nor|cannot|without)\b"
                       r"|n['\u2019]t\b", re.IGNORECASE)
# shortcut: a word test also refuses "black and white monitor"; add an allow list if real sources trip it.
_COMPOUND = re.compile(r"[;+&/]|\b(?:and|plus)\b", re.IGNORECASE)

_ASSET = ("id", "identity", "state", "parent", "kind", "tag", "descriptor", "version")
_SCENE = ("id", "title", "dramatic_question", "prose", "location", "geography", "shots")
_SHOT = ("id", "purpose", "duration", "active", "first_frame", "format", "optics", "camera",
         "beats", "physics", "light", "dialogue", "acting", "quality", "constraints", "technical")
_SHOT_OPT = ("sfx", "state_changes", "from_shot", "frame_sha256")
_SHOT_TEXT = ("purpose", "format", "optics", "camera", "physics", "quality", "technical", "sfx")
_PROFILE = ("id", "label", "captured", "source")
_PROFILE_OPT = ("source_published", "reference_token_template", "format_prefix", "technical_suffix",
                "capability_status")


class Invalid(ValueError):
    """Raised with one message listing every problem, one per line."""


def load_project(path):
    data = _read(path)
    e = _Errors()
    _project(e, data)
    e.done(path)
    return data


def load_targets(path=None, ids=None):
    profiles = []
    if path is not None:
        e = _Errors()
        profiles = _profiles(e, _read(path))
        e.done(path)
    if ids is not None and type(ids) is not list:
        raise Invalid(f"targets: expected a list of target ids, found {_kind(ids)}")
    e = _Errors()
    by_id = {p["id"]: p for p in profiles}
    folded = {k.casefold(): k for k in by_id}
    asked, chosen = set(), []
    for t in ids or ["generic"]:
        if not _target_ok(t):
            e("target", f"{t!r} is not a valid target id")
        elif t.casefold() in asked:
            e("target", f"{t!r} is requested twice")
        elif t in by_id:
            chosen.append(by_id[t])
        elif t.casefold() in folded:
            e("target", f"{t!r} differs only in case from profile {folded[t.casefold()]!r}")
        elif t == "generic":
            chosen.append(dict(GENERIC))
        else:
            known = ", ".join(list(by_id) + ([] if "generic" in by_id else ["generic"]))
            e("target", f"{t!r} is not a known profile; available: {known}")
        if _target_ok(t):
            asked.add(t.casefold())
    e.done(path if path is not None else "targets")
    return chosen


class _Errors(list):
    headings = frozenset()  # casefolded layout headings, filled in by _formula

    def __call__(self, where, message):
        self.append(f"{where}: {message}")

    def done(self, source):
        if self:
            raise Invalid(f"{source}: {len(self)} problem(s)\n" + "\n".join(self))


def _read(path):
    try:
        text = Path(path).read_bytes().decode("utf-8")
        return json.loads(text, object_pairs_hook=_pairs,
                          parse_constant=_nonfinite, parse_float=_float)
    except (OSError, ValueError, RecursionError) as exc:
        raise Invalid(f"{path}: not readable JSON: {exc}") from None


def _pairs(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key {key!r}")
        obj[key] = value
    return obj


def _nonfinite(name):
    raise ValueError(f"nonfinite number {name}")


def _float(text):
    value = float(text)
    if not math.isfinite(value):
        raise ValueError(f"number {text} is out of range")
    return value


def _kind(v):
    names = {dict: "an object", list: "an array", str: "a string", bool: "a boolean",
             int: "a number", float: "a number"}
    return names.get(type(v), "null")


def _num(v):
    return type(v) is int or (type(v) is float and math.isfinite(v))


def _obj(e, value, where, required, optional=()):
    if type(value) is not dict:
        e(where, f"expected an object, found {_kind(value)}")
        return None
    for key in required:
        if key not in value:
            e(where, f"missing field {key!r}")
    for key in value:
        if key not in required and key not in optional:
            e(where, f"unknown field {key!r}")
    return value


def _str(e, obj, key, where, blank=False, multiline=False):
    if key not in obj:
        return None
    v = obj[key]
    if type(v) is not str or not (blank or v.strip()):
        e(f"{where}.{key}", "expected a string" if blank else "expected a non-blank string")
        return None
    if not multiline:
        _oneline(e, v, f"{where}.{key}")
    return v


def _oneline(e, v, where):
    """A prompt field stays on one line and never reads as a block heading."""
    if v and v.splitlines() != [v]:
        e(where, "must stay on one line; replace each line break, carriage return or other line separator with a space")
    elif _HEADING.fullmatch(v.strip()) or v.strip().casefold() in e.headings:
        e(where, f"{v.strip()!r} would read as a prompt heading; reword it as plain text")


def _ident(e, obj, where, seen, what):
    if "id" not in obj:
        return None
    v = obj["id"]
    if type(v) is not str or not _ID.fullmatch(v):
        e(where + ".id", f"{v!r} must start with an ASCII letter or digit, then use letters, digits, '_' or '-'")
        return None
    if v.casefold() in seen:
        e(where + ".id", f"{what} id {v!r} repeats {seen[v.casefold()]!r}; ids must differ by more than case")
        return None
    seen[v.casefold()] = v
    return v


def _sha(e, v, where):
    if type(v) is not str or not _SHA.fullmatch(v):
        e(where, f"{v!r} must be 64 lowercase hex digits")


def _unquoted(e, text, where):
    if any(q in text for q in _QUOTES):
        e(where, "quoted speech belongs in a dialogue line")


def _project(e, p):
    if _obj(e, p, "project", ("title", "brief", "formula", "assets", "scenes")) is None:
        return
    if "formula" in p:
        _formula(e, p["formula"])
    _str(e, p, "title", "project")
    _str(e, p, "brief", "project", multiline=True)
    assets = _assets(e, p["assets"]) if "assets" in p else {}
    if "scenes" in p:
        _scenes(e, p["scenes"], assets)


def _formula(e, f):
    w = "formula"
    if _obj(e, f, w, ("descriptor_policy", "style_constant"), ("silence_rule", "blocks", "layout")) is None:
        return
    _layout(e, f, w)
    for k in ("descriptor_policy", "style_constant", "silence_rule"):
        _str(e, f, k, w)
    v = f.get("descriptor_policy")
    if type(v) is str and v.strip() and v != DESCRIPTOR_POLICY:
        e(w + ".descriptor_policy",
          f"{v!r} must be exactly {DESCRIPTOR_POLICY!r}; active descriptors are always repeated word for word")


def _layout(e, f, w):
    if "layout" in f:
        # layout governs when both are present; blocks then only has to name real blocks
        if "blocks" in f:
            _names(e, f["blocks"], w + ".blocks")
        names, headings, lw = [], set(), w + ".layout"
        if type(f["layout"]) is not list or not f["layout"]:
            e(lw, "expected a non-empty array of heading and blocks groups")
            return
        for i, g in enumerate(f["layout"]):
            gw = f"{lw}[{i}]"
            if _obj(e, g, gw, ("heading", "blocks")) is None:
                continue
            h = _str(e, g, "heading", gw, multiline=True)
            if h is not None:
                if h.splitlines() != [h]:
                    e(gw + ".heading", "must be a single line; remove line breaks, carriage returns and other line separators")
                elif h in headings:
                    e(gw + ".heading", f"{h!r} is used twice")
                headings.add(h)
            if "blocks" in g:
                names += _names(e, g["blocks"], gw + ".blocks")
        # every later field is checked against these, so no value can pose as a heading
        e.headings = frozenset(h.strip().casefold() for h in headings)
    elif "blocks" in f:
        names = _names(e, f["blocks"], w + ".blocks")
    else:
        e(w, "add 'blocks', or 'layout' to group blocks under headings")
        return
    for n in BLOCKS:
        if names.count(n) != 1:
            e(w, f"block {n!r} appears {names.count(n)} times; every block appears exactly once")
    if names and names[-1] != "technical":
        e(w, f"'technical' must be the last block, not {names[-1]!r}")


def _names(e, value, w):
    if type(value) is not list or not value:
        e(w, "expected a non-empty array of block names")
        return []
    good = []
    for i, n in enumerate(value):
        if type(n) is str and n in BLOCKS:
            good.append(n)
        else:
            e(f"{w}[{i}]", f"{n!r} is not a block; use one of {', '.join(BLOCKS)}")
    return good


def _assets(e, value):
    if type(value) is not list:
        e("assets", f"expected an array, found {_kind(value)}")
        return {}
    found, where, ids, tags, idents = {}, {}, {}, {}, {}
    for i, a in enumerate(value):
        w = f"assets[{i}]"
        kind = a.get("kind") if type(a) is dict else None
        need = _ASSET + (("voice", "behavior") if kind == "character" else ())
        extra = ("reference_sha256",) + (("inheritance_clause",) if kind == "location" else ())
        if _obj(e, a, w, need, extra) is None:
            continue
        aid = _ident(e, a, w, ids, "asset")
        ok = aid is not None and type(kind) is str and kind in ROLES
        if "kind" in a and not (type(kind) is str and kind in ROLES):
            e(w + ".kind", f"{kind!r} must be 'character', 'prop' or 'location'")
        ident = a.get("identity")
        if type(ident) is not str or not _ID.fullmatch(ident):
            ok = False
            if "identity" in a:
                e(w + ".identity", f"{ident!r} must follow the id grammar")
        else:
            first = idents.setdefault(ident.casefold(), (ident, kind))
            if first[0] != ident:
                e(w + ".identity", f"{ident!r} differs only in case from identity {first[0]!r}")
                ok = False
            elif first[1] != kind:
                e(w + ".identity", f"identity {ident!r} is already a {first[1]}")
                ok = False
        tag = a.get("tag")
        if "tag" in a:
            if type(tag) is not str or not _TAG.fullmatch(tag):
                e(w + ".tag", f"{tag!r} must be '@' then ASCII letters, digits, '_' or '-'")
            elif tag.casefold() in tags:
                e(w + ".tag", f"{tag!r} duplicates tag {tags[tag.casefold()]!r}")
            else:
                tags[tag.casefold()] = tag
        v = a.get("version")
        if not (type(v) is int and v > 0):
            ok = False
            if "version" in a:
                e(w + ".version", f"{v!r} must be a positive integer")
        for k in ("state", "descriptor", "voice", "behavior", "inheritance_clause"):
            _str(e, a, k, w)
        if "reference_sha256" in a:
            _sha(e, a["reference_sha256"], w + ".reference_sha256")
        if ok:
            found[aid], where[aid] = a, w
    _parents(e, found, where)
    return found


def _parents(e, found, where):
    for aid, a in found.items():
        p = a.get("parent")
        if p is None:
            continue
        if type(p) is not str or p not in found:
            e(where[aid] + ".parent", f"{p!r} is not an asset id; use null for a root state")
        elif found[p]["identity"] != a["identity"]:
            e(where[aid] + ".parent", f"{p!r} is a state of {found[p]['identity']!r}, not {a['identity']!r}")
    for aid in found:
        chain, cur = [], aid
        while type(cur) is str and cur in found and cur not in chain:
            chain.append(cur)
            cur = found[cur].get("parent")
        if cur == aid and aid == min(chain):
            e(where[aid] + ".parent", "parent chain loops: " + " -> ".join(chain + [aid]))


def _scenes(e, value, assets):
    if type(value) is not list or not value:
        e("scenes", "expected a non-empty array of scenes")
        return
    current, earlier, seen = {}, set(), {}
    for i, s in enumerate(value):
        w = f"scenes[{i}]"
        if _obj(e, s, w, _SCENE) is None:
            continue
        sid = _ident(e, s, w, seen, "scene")
        for k in ("title", "dramatic_question"):
            _str(e, s, k, w)
        _str(e, s, "prose", w, multiline=True)
        marks = _geography(e, s["geography"], w + ".geography") if "geography" in s else None
        place = _place(e, s, w, assets)
        if "shots" in s:
            _shots(e, s["shots"], w + ".shots", sid, assets, marks, place, current, earlier)


def _geography(e, g, w):
    if _obj(e, g, w, ("text", "landmarks", "camera_side", "reverse_rule")) is None:
        return None
    text = _str(e, g, "text", w)
    _str(e, g, "camera_side", w)
    _str(e, g, "reverse_rule", w)
    if "landmarks" not in g:
        return None
    if type(g["landmarks"]) is not list or not g["landmarks"]:
        e(w + ".landmarks", "expected a non-empty array of landmark names")
        return None
    marks = set()
    for i, m in enumerate(g["landmarks"]):
        mw = f"{w}.landmarks[{i}]"
        if type(m) is not str or not m.strip():
            e(mw, "expected a non-blank string")
        elif any(m.casefold() == k.casefold() for k in marks):
            e(mw, f"landmark {m!r} is listed twice")
        else:
            marks.add(m)
            _oneline(e, m, mw)
            if text is not None and m not in text:
                e(mw, f"landmark {m!r} is not named in geography.text")
    return marks


def _place(e, s, w, assets):
    if "location" not in s:
        return None
    loc = s["location"]
    a = assets.get(loc) if type(loc) is str else None
    if a is None or a["kind"] != "location":
        e(w + ".location", f"{loc!r} is not a location asset id")
        return None
    return loc


def _shots(e, value, w, sid, assets, marks, place, current, earlier):
    if type(value) is not list or not value:
        e(w, "expected a non-empty array of shots")
        return
    seen = {}
    for j, shot in enumerate(value):
        hw = f"{w}[{j}]"
        if _obj(e, shot, hw, _SHOT, _SHOT_OPT) is None:
            continue
        hid = _ident(e, shot, hw, seen, "shot")
        for k in _SHOT_TEXT:
            _str(e, shot, k, hw)
        d = shot.get("duration")
        if "duration" in shot and not (_num(d) and d > 0):
            e(hw + ".duration", f"{d!r} must be a positive finite number of seconds")
            d = None
        changes = shot.get("state_changes")
        declared = changes if type(changes) is dict else {}
        bound = (_active(e, shot["active"], hw + ".active", assets, place, current, declared)
                 if "active" in shot else None)
        if "first_frame" in shot:
            _first_frame(e, shot["first_frame"], hw + ".first_frame", bound, marks)
        if "beats" in shot:
            _beats(e, shot["beats"], hw + ".beats", d, shot.get("dialogue"))
        if "light" in shot:
            _light(e, shot["light"], hw + ".light")
        if "dialogue" in shot:
            _dialogue(e, shot["dialogue"], hw + ".dialogue", bound)
        if "acting" in shot:
            _acting(e, shot["acting"], hw + ".acting", bound)
        if "constraints" in shot:
            _constraints(e, shot["constraints"], hw + ".constraints")
        _link(e, shot, hw, earlier)
        if "state_changes" in shot:
            _changes(e, shot["state_changes"], hw + ".state_changes", bound)
        if sid is not None and hid is not None:
            earlier.add(f"{sid}/{hid}")


def _active(e, value, w, assets, place, current, declared):
    if type(value) is not list:
        e(w, f"expected an array, found {_kind(value)}")
        return None
    bound, held_by, places = {}, {}, 0
    for i, entry in enumerate(value):
        ew = f"{w}[{i}]"
        if _obj(e, entry, ew, ("asset", "version", "role")) is None:
            continue
        aid = entry.get("asset")
        a = assets.get(aid) if type(aid) is str else None
        if a is None:
            e(ew + ".asset", f"{aid!r} is not an asset id")
            continue
        ident, kind = a["identity"], a["kind"]
        v = entry.get("version")
        if "version" in entry and (type(v) is not int or v != a["version"]):
            e(ew + ".version", f"{v!r} is stale or wrong; {aid!r} is version {a['version']}")
        if "role" in entry and entry["role"] != ROLES[kind]:
            e(ew + ".role", f"{entry['role']!r} does not fit a {kind}; use {ROLES[kind]!r}")
        if ident in held_by:
            e(ew + ".asset", f"{ident!r} is already active as {held_by[ident]!r}; one state per identity")
            continue
        held_by[ident] = aid
        # the first shot that binds a new state declares the switch; an identity's first state needs none
        was = current.get(ident)
        if was not in (None, aid) and declared.get(ident) != aid:
            e(ew + ".asset", f"{ident!r} was {was!r}; this shot switches it to {aid!r}, "
                             f"so add state_changes {ident!r}: {aid!r} to this shot")
        current[ident] = aid
        if kind == "location":
            places += 1
            if place is not None and aid != place:
                e(ew + ".asset", f"{aid!r} is not the scene location {place!r}")
        bound[aid] = a
    if places != 1:
        e(w, f"bind exactly one location, the scene's own; found {places}")
    return bound


def _first_frame(e, value, w, bound, marks):
    if type(value) is not list:
        e(w, f"expected an array, found {_kind(value)}")
        return
    placed = set()
    for i, spot in enumerate(value):
        fw = f"{w}[{i}]"
        if _obj(e, spot, fw, ("asset", "landmark", "distance_m", "frame_side"), ("gaze",)) is None:
            continue
        aid = spot.get("asset")
        if bound is not None and "asset" in spot:
            a = bound.get(aid) if type(aid) is str else None
            if a is None or a["kind"] == "location":
                e(fw + ".asset", f"{aid!r} is not an active character or prop in this shot")
            elif aid in placed:
                e(fw + ".asset", f"{aid!r} is placed twice")
            else:
                placed.add(aid)
                if a["kind"] == "character" and "gaze" not in spot:
                    e(fw, f"character {aid!r} needs a gaze")
        mark = spot.get("landmark")
        if "landmark" in spot and (type(mark) is not str or (marks is not None and mark not in marks)):
            e(fw + ".landmark", f"{mark!r} is not a landmark of this scene")
        dist = spot.get("distance_m")
        if "distance_m" in spot and not (_num(dist) and dist >= 0):
            e(fw + ".distance_m", f"{dist!r} must be a finite number of metres, zero or more")
        if "frame_side" in spot and spot["frame_side"] not in ("left", "right"):
            e(fw + ".frame_side", f"{spot['frame_side']!r} must be 'left' or 'right'")
        _str(e, spot, "gaze", fw)
    if bound is not None:
        missing = [aid for aid, a in bound.items() if a["kind"] != "location" and aid not in placed]
        if missing:
            e(w, "place every active character and prop once; missing " + ", ".join(missing))


def _positive(e, text, where):
    neg = _NEGATIVE.search(text)
    if neg:
        e(where, f"{neg.group(0)!r}: state what the camera sees or the actor does, not what is absent")


def _words(text):
    return [w.casefold() for w in _WORD.findall(text)]


def _echoes(line, act, parts):
    want, got = _words(line), _words(act)
    n = len(want)
    if n > 1:
        return any(got[k:k + n] == want for k in range(len(got) - n + 1))
    # shortcut: a one-word line matches only a whole sentence so ordinary words stay usable; widen if review finds a one-word echo.
    return any(_words(p) == want for p in parts)


def _beats(e, value, w, duration, dialogue):
    if type(value) is not list or not value:
        e(w, "expected a non-empty array of beats")
        return
    spoken = []
    if type(dialogue) is list:
        spoken = [d["line"] for d in dialogue
                  if type(d) is dict and type(d.get("line")) is str and _words(d["line"])]
    reach = 0
    for i, b in enumerate(value):
        bw = f"{w}[{i}]"
        if _obj(e, b, bw, ("start", "end", "action")) is None:
            reach = None
            continue
        s, t = b.get("start"), b.get("end")
        if _num(s) and _num(t):
            if reach is not None and s != reach:
                e(bw + ".start", f"{s} must equal {reach}, where the {'previous beat ends' if i else 'shot begins'}")
            if t <= s:
                e(bw + ".end", f"{t} must be after start {s}")
            reach = t if reach is not None else None
        else:
            if "start" in b and "end" in b:
                e(bw, "start and end must be finite numbers of seconds")
            reach = None
        act = _str(e, b, "action", bw)
        if act is None:
            continue
        aw = bw + ".action"
        _unquoted(e, act, aw)
        _positive(e, act, aw)
        parts = [p.strip() for p in _STOP.split(act) if p.strip()]
        if len(parts) > 3:
            e(aw, f"{len(parts)} sentences; a beat holds at most three")
        for line in spoken:
            if _echoes(line, act, parts):
                e(aw, f"repeats the dialogue line {line!r}; keep spoken words in dialogue only")
    if reach is not None and duration is not None and reach != duration:
        e(w, f"beats end at {reach}; they must end at the shot duration {duration}")


def _light(e, value, w):
    if _obj(e, value, w, ("source", "motivation")) is None:
        return
    _str(e, value, "motivation", w)
    src = _str(e, value, "source", w)
    if src is not None and (src.splitlines() != [src] or _COMPOUND.search(src)):
        e(w + ".source", f"{src!r} reads as more than one source; name the single motivated source")


def _dialogue(e, value, w, bound):
    if type(value) is not list:
        e(w, f"expected an array, empty when nobody speaks; found {_kind(value)}")
        return
    for i, d in enumerate(value):
        dw = f"{w}[{i}]"
        if _obj(e, d, dw, ("speaker", "line", "action", "reaction")) is None:
            continue
        line = _str(e, d, "line", dw)
        if line is not None and '"' in line:
            e(dw + ".line", "has a straight double quote, which ends the quoted speech early; "
                            "the words stay exactly as you write them, so change that mark to "
                            "\u201c or \u201d or reword the line. Apostrophes are fine")
        for k in ("action", "reaction"):
            text = _str(e, d, k, dw)
            if text is not None:
                _unquoted(e, text, f"{dw}.{k}")
                _positive(e, text, f"{dw}.{k}")
        sp = d.get("speaker")
        if bound is not None and "speaker" in d:
            a = bound.get(sp) if type(sp) is str else None
            if a is None or a["kind"] != "character":
                e(dw + ".speaker", f"{sp!r} is not an active character in this shot")


def _acting(e, value, w, bound):
    if type(value) is not dict:
        e(w, f"expected an object keyed by active character, found {_kind(value)}")
        return
    for key, text in value.items():
        if type(text) is not str or not text.strip():
            e(f"{w}.{key}", "expected a non-blank string")
        else:
            _oneline(e, text, f"{w}.{key}")
            _positive(e, text, f"{w}.{key}")
        if bound is not None and (key not in bound or bound[key]["kind"] != "character"):
            e(f"{w}.{key}", "is not an active character in this shot")
    for aid, a in (bound or {}).items():
        if a["kind"] == "character" and aid not in value:
            e(w, f"missing behaviour for active character {aid!r}")


def _constraints(e, value, w):
    if type(value) is not list:
        e(w, f"expected an array of strings, found {_kind(value)}")
        return
    if not value:
        e(w, "expected at least one constraint; state the rule this shot must keep")
        return
    seen = {}
    for i, c in enumerate(value):
        cw = f"{w}[{i}]"
        if type(c) is not str or not c.strip():
            e(cw, "expected a non-blank string")
            continue
        _oneline(e, c, cw)
        _positive(e, c, cw)
        if c.strip() in seen:
            e(cw, f"repeats constraints[{seen[c.strip()]}]")
        else:
            seen[c.strip()] = i


def _link(e, shot, w, earlier):
    if "from_shot" in shot:
        ref = shot["from_shot"]
        if type(ref) is not str or ref not in earlier:
            e(w + ".from_shot", f"{ref!r} must name an earlier shot as SCENE/SHOT")
        if "frame_sha256" in shot:
            _sha(e, shot["frame_sha256"], w + ".frame_sha256")
    elif "frame_sha256" in shot:
        e(w + ".frame_sha256", "only allowed together with from_shot")


def _changes(e, value, w, bound):
    if type(value) is not dict:
        e(w, f"expected an object keyed by identity, found {_kind(value)}")
        return
    if bound is None:
        return
    now = {a["identity"]: aid for aid, a in bound.items()}
    for ident, nxt in value.items():
        kw = f"{w}.{ident}"
        if ident not in now:
            e(kw, f"identity {ident!r} is not active in this shot; declare a change on the first shot that binds the new state")
        elif nxt != now[ident]:
            e(kw, f"{nxt!r} is not the state this shot binds for {ident!r}; name {now[ident]!r}")


def _target_ok(v):
    return type(v) is str and bool(_TARGET.fullmatch(v)) and ".." not in v


def _profiles(e, data):
    if _obj(e, data, "targets", ("profiles",)) is None or "profiles" not in data:
        return []
    ps = data["profiles"]
    if type(ps) is not list or not ps:
        e("targets.profiles", "expected a non-empty array of profiles")
        return []
    seen = {}
    for i, p in enumerate(ps):
        w = f"profiles[{i}]"
        if _obj(e, p, w, _PROFILE, _PROFILE_OPT) is None:
            continue
        pid = p.get("id")
        if "id" in p:
            if not _target_ok(pid):
                e(w + ".id", f"{pid!r} must start with an ASCII letter or digit, use letters, digits, '_', '-' or '.', never '..'")
            elif pid.casefold() in seen:
                e(w + ".id", f"{pid!r} duplicates profile {seen[pid.casefold()]!r}")
            else:
                seen[pid.casefold()] = pid
        for k in ("label", "captured", "source", "source_published", "capability_status"):
            _str(e, p, k, w, multiline=True)
        for k in ("format_prefix", "technical_suffix"):
            _str(e, p, k, w, blank=True)
        if "reference_token_template" in p:
            _template(e, p, w)
    return ps


def _template(e, p, w):
    t = p["reference_token_template"]
    if type(t) is not str or t not in TOKEN_TEMPLATES:
        e(w + ".reference_token_template", f"{t!r} must be exactly '{{tag}}' or '@Image {{index}}'")
