"""Commissioner corrections to stored bets (data/corrections.json), applied in memory wherever bets are read.

A bet placed under the wrong name, or with the wrong token, is fixed here rather than by editing Firestore (the
rules do not allow those fields to change). apply(wagers) rewrites player and boost on the matching ids and returns
the same object; wagers may be a dict keyed by id or a list of documents with an "id" field.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "data" / "corrections.json"


def load() -> dict:
    try:
        return json.loads(PATH.read_text()).get("corrections") or {}
    except Exception:  # noqa: BLE001
        return {}


def apply(wagers):
    fixes = load()
    if not fixes:
        return wagers
    if isinstance(wagers, dict):
        for wid, w in wagers.items():
            f = fixes.get(wid)
            if f:
                _fix(w, f)
    else:
        for w in wagers:
            f = fixes.get(w.get("id"))
            if f:
                _fix(w, f)
    return wagers


def _fix(w: dict, f: dict):
    if "player" in f:
        w["player"] = f["player"]
    if "boost" in f:
        w["boost"] = f["boost"]
    w["corrected"] = f.get("note", "corrected")
