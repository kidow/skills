"""Offline lookup and provenance checks for official Godot examples."""
import argparse
from functools import lru_cache
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from evidence import meaningful

INDEX = Path(__file__).resolve().parents[1] / "references/engines/godot-demo-index.json"
REPO = "https://github.com/godotengine/godot-demo-projects"
WEB = "https://godotengine.github.io/godot-demo-projects/"
MODES = {"interaction": "Engine interaction", "web": "Web interaction",
         "observation": "Observation only", "partial": "Partial trial",
         "blocked": "Blocked"}
PLAY_MODES = {"input": "Visible response", "limited": "Partial check",
              "observed": "Observation only", "blocked": "Unavailable"}
PROJECT_CHECKS = {"behavior": "In-game action and result",
                  "play_check": "Project play check and visible feedback",
                  "edge_case": "In-game failure or boundary test"}


@lru_cache(maxsize=1)
def index():
    return json.loads(INDEX.read_text(encoding="utf8"))


@lru_cache(maxsize=1)
def trials():
    book = json.loads(INDEX.with_name("godot-demo-trials.json").read_text(encoding="utf8"))
    if book["revision"] != index()["revision"] or book["projects"].keys() != index()["demos"].keys():
        raise ValueError("Godot trial records and demo index must cover the same revision and paths")
    return book["projects"]


@lru_cache(maxsize=1)
def playtests():
    book = json.loads(INDEX.with_name("godot-demo-play.json").read_text(encoding="utf8"))
    if book["revision"] != index()["revision"] or book["projects"].keys() != index()["demos"].keys():
        raise ValueError("Godot play records and demo index must cover the same revision and paths")
    records = {}
    for key, item in book["projects"].items():
        method = book["methods"].get(item.get("method"))
        if item.get("mode") not in PLAY_MODES or not all(meaningful(item.get(k)) for k in (
                "input", "result", "apply")) or not meaningful(method):
            raise ValueError(f"Incomplete Godot play record for {key}")
        records[key] = dict(item, environment=method)
    return records


def official(data):
    obj = data.get("godot")
    if isinstance(obj, dict) and "demo" in obj:
        return True
    try:
        url = urlsplit(data.get("url") or "")
        path = url.path.rstrip("/") + "/"
        return ((url.hostname == "github.com" and path.startswith("/godotengine/godot-demo-projects/"))
                or (url.hostname == "godotengine.github.io" and path.startswith("/godot-demo-projects/")))
    except (ValueError, AttributeError, TypeError):
        return False


def demo_id(data):
    obj = data.get("godot")
    value = obj.get("demo") if isinstance(obj, dict) else None
    return value if isinstance(value, str) and value in index()["demos"] else ""


def topic(data):
    if not official(data):
        return ""
    key = demo_id(data)
    return index()["demos"][key]["topic"] if key else "unclassified"


def mode(data):
    key = demo_id(data)
    return trials()[key]["mode"] if key else ""


def play_mode(data):
    key = demo_id(data)
    return playtests()[key]["mode"] if key else ""


def normalized(text):
    return " ".join(text.casefold().split()).strip(" .!?")


def checks(data):
    if not official(data):
        return []
    key = demo_id(data)
    if not key:
        return ["official Godot demo path"]
    info = data["godot"]
    revision = info.get("revision")
    missing = []
    if not isinstance(revision, str) or not re.fullmatch("[0-9a-f]{40}", revision):
        missing.append("full Godot demo commit")
    elif data.get("url") != f"{REPO}/tree/{revision}/{key}":
        missing.append("matching pinned demo URL")
    for field, label in (("components", "reused demo files"), ("rights_review", "demo file licenses")):
        if not meaningful(info.get(field)):
            missing.append(label)
    trial, play = trials()[key], playtests()[key]
    reference = {normalized(v) for v in (trial["action"], trial["result"], trial["test"],
                                         trial["adapt"], play["input"], play["result"], play["apply"])}
    reference.update(normalized(s) for s in (*MODES.values(), *PLAY_MODES.values(), "pass", "passed", "ok"))
    for field, label in PROJECT_CHECKS.items():
        value = info.get(field)
        if not meaningful(value) or normalized(value) in reference:
            missing.append(label)
        else:
            reference.add(normalized(value))
    return missing


def panel(data):
    if not official(data):
        return ""
    key = demo_id(data)
    if not key:
        return "<p>Identify the official demo by its indexed project path.</p>"
    demo = index()["demos"][key]
    group = index()["topics"][demo["topic"]]
    trial = trials()[key]
    play = playtests()[key]
    rev = index()["revision"]
    body = [f'<h4>Official demo · {escape(demo["title"])}</h4>',
            f'<p>{escape(key)} · {escape(group["name"])} · {escape(demo["keywords"])}</p>',
            f'<p>Catalog snapshot · {escape(demo["language"])} · {escape(demo["renderer"])}</p>',
            f'<p>{escape(group["check"])}</p>']
    body.append(f'<details><summary>Screen check · {PLAY_MODES[play["mode"]]}</summary>'
                f'<p>{escape(play["environment"])}</p>'
                f'<p><b>Attempt</b> · {escape(play["input"])}</p>'
                f'<p><b>On screen</b> · {escape(play["result"])}</p>'
                f'<p><b>Design takeaway</b> · {escape(play["apply"])}</p>'
                '<p>Reference only. Desktop inputs were relayed to a live viewport. '
                'No listening, physical device or project sign-off.</p></details>')
    files = [trial["scene"], *trial["scripts"]]
    links = " · ".join(f'<a href="{REPO}/blob/{rev}/{escape(key)}/{escape(path)}" '
                       f'target="_blank" rel="noopener noreferrer">{escape(path)}</a>' for path in files)
    body.append(f'<details><summary>Reference trial · {MODES[trial["mode"]]}</summary>'
                f'<p>Catalog {rev[:10]} · {escape(trial["environment"])} · {trial["frames"]} frame samples</p>'
                f'<p>{links}</p><p><b>Action</b> · {escape(trial["action"])}</p>'
                f'<p><b>Local steps</b> · <code>{escape(trial["probe"]).replace("+", " → ")}</code></p>'
                f'<p><b>Observed</b> · {escape(trial["result"])}</p>'
                f'<p><b>Adaptation idea</b> · {escape(trial["adapt"])}</p>'
                f'<p><b>Test in your game</b> · {escape(trial["test"])}</p>'
                '<p>Reference only. No project verification or visual quality rating.</p></details>')
    if data["godot"].get("revision") not in (None, rev) or data.get("url") not in (
            None, f"{REPO}/tree/{rev}/{key}", f"{WEB}{key}/"):
        body.append("<p>Different source revision. Repeat the trial on the selected version.</p>")
    for field, label in PROJECT_CHECKS.items():
        value = data["godot"].get(field)
        if isinstance(value, str) and meaningful(value):
            body.append(f"<div><b>{label}</b> · {escape(value)}</div>")
    if demo["web"]:
        body.append(f'<a href="{WEB}{escape(key)}/" target="_blank" rel="noopener noreferrer">Live web demo ↗</a>')
    else:
        body.append("<p>Local trial required. No web listing at review.</p>")
    for field, label in (("components", "Reused files"), ("rights_review", "License review")):
        value = data["godot"].get(field)
        if meaningful(value):
            body.append(f"<div>{label} · {escape(value)}</div>")
    return "".join(body)


def find(query="", group=None, mode=None, trial_mode=None, play_mode=None):
    db = index()
    phrase = " ".join(query.lower().replace("_", " ").split())
    other_matches = []
    for key, row in db["demos"].items():
        if group and row["topic"] != group:
            continue
        if mode and row["web"] != (mode == "web"):
            continue
        trial = trials()[key]
        if trial_mode and trial["mode"] != trial_mode:
            continue
        play = playtests()[key]
        if play_mode and play["mode"] != play_mode:
            continue
        words = " ".join([key, row["topic"], row["title"], row["keywords"],
                          row["language"], row["renderer"], trial["scene"], *trial["scripts"],
                          trial["action"], trial["result"], trial["adapt"], trial["test"],
                          play["input"], play["result"], play["apply"]]).lower().replace("_", " ")
        if not all(term in words for term in phrase.split()):
            continue
        match = dict(row, demo=key, revision=db["revision"], trial=trial, play=play,
                     url=f'{REPO}/tree/{db["revision"]}/{key}',
                     live=WEB + key + "/" if row["web"] else None,
                     check=db["topics"][row["topic"]]["check"])
        if phrase in words:
            yield match
        else:
            other_matches.append(match)
    yield from other_matches


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--topic", choices=sorted(index()["topics"]))
    parser.add_argument("--mode", choices=("web", "local"))
    parser.add_argument("--trial", choices=MODES, help="Reference evidence, independent of web availability")
    parser.add_argument("--play", choices=PLAY_MODES, help="Separate on-screen interaction evidence")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("Choose a positive limit")
    results = list(find(args.query, args.topic, args.mode, args.trial, args.play))
    print(json.dumps({"count": len(results), "results": results[:args.limit]}, indent=2))
