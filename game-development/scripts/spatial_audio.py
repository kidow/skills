"""Compare local game captures and derive spatial audio checks independently of the store."""
from dataclasses import dataclass, field
import hashlib
from html import escape
import json
import math
from pathlib import Path

from evidence import local_file, meaningful, read
import readiness


SOURCES = {"engine": "A · Engine audio", "steam_audio": "B · Steam Audio"}
METRICS = {"mix_ms": "Mixer p95 (ms)", "frame_ms": "Frame p95 (ms)", "underruns": "Buffer underruns"}
CONTEXT = {"scene": "Scene and cue", "build": "Comparison build", "device": "Device and output",
           "route": "Listener and emitter route", "conditions": "Matched test conditions"}
FORMATS = {".wav", ".mp3", ".ogg", ".m4a", ".flac", ".opus"}


@dataclass
class Report:
    data: dict = field(default_factory=dict)
    clips: dict = field(default_factory=dict)
    rows: list = field(default_factory=list)
    pair: str = ""
    stamps: dict = field(default_factory=dict)

    def add(self, key, task, status, note):
        self.rows.append(("Spatial audio", "spatial." + key, task, status, note))


def metric(key, value):
    if key == "underruns":
        return type(value) is int and 0 <= value < 10**12
    return type(value) in (int, float) and 0 <= value < 10**9 and math.isfinite(value)


def clip_hash(root, name):
    if not isinstance(name, str) or Path(name).suffix.lower() not in FORMATS:
        return ""
    path = local_file(root, name)
    if not path:
        return ""
    sha = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            sha.update(block)
    return sha.hexdigest()


def compare(root, report):
    data = report.data
    missing = [label for k, label in CONTEXT.items() if not meaningful(data.get(k))]
    hashes = {}
    for key, label in SOURCES.items():
        item = data.get(key, {})
        if not isinstance(item, dict):
            raise ValueError("Expected an audio capture object for " + key)
        digest = clip_hash(root, item.get("clip"))
        if digest:
            report.clips[key] = item["clip"]
            hashes[key] = digest
        else:
            missing.append(label + " capture")
        if not all(metric(k, item.get(k)) for k in METRICS):
            missing.append(label + " performance")
        if not meaningful(item.get("observed")):
            missing.append(label + " listening notes")
    if len(hashes) == 2 and local_file(root, report.clips["engine"]) == local_file(root, report.clips["steam_audio"]):
        missing.append("separate captures")
    if missing:
        report.add("compare", "Matched A/B captures", "Missing", "Check " + ", ".join(missing))
    else:
        report.pair = readiness.fingerprint([{k: data[k] for k in (*CONTEXT, *SOURCES)}, hashes])
        report.add("compare", "Matched A/B captures", "Verified", data["scene"])
    choice = data.get("choice")
    if choice not in ("engine", "steam_audio") or not all(meaningful(data.get(k)) for k in ("approval", "reason")):
        report.add("decision", "Owner listening decision", "Missing", "Present both captures and costs together.")
    elif not report.pair or data.get("approved_pair") != report.pair:
        report.add("decision", "Owner listening decision", "Needs verification", "Review the current A/B pair.")
    else:
        report.add("decision", "Owner listening decision", "Verified",
                   f'{SOURCES[choice]} · {data["reason"]} · {data["approval"]}')
        return choice
    return ""


def inspect(root, scope, shared, answers, evaluate):
    path = root / "spatial-audio.json"
    if not path.exists() and not path.is_symlink():
        return Report()
    try:
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 100000:
            raise ValueError("Use a small local spatial-audio.json file")
        data = json.loads(read(path))
        if not isinstance(data, dict):
            raise ValueError("Expected a spatial audio object")
        report = Report(data)
        mode = data.get("mode")
        if mode == "excluded":
            if not meaningful(data.get("reason")) or set(data) != {"mode", "reason"}:
                raise ValueError("Record only excluded mode and why spatial cues do not affect play")
            report.add("scope", "Spatial audio relevance", "N/A", data["reason"])
            return report
        if mode not in ("compare", "unsupported"):
            raise ValueError("Choose compare, unsupported or excluded based on the gameplay cue")
        for key in ("competitive", "spatial_voice"):
            if key in data and type(data[key]) is not bool:
                raise ValueError(f"Use a boolean for {key}")
        if mode == "compare":
            choice = compare(root, report)
        else:
            if "approved_pair" in data or data.get("choice") == "steam_audio":
                raise ValueError("Keep a viable approved pair and record individual fallbacks under targets")
            if not meaningful(data.get("reason")) or not meaningful(data.get("compatibility")):
                raise ValueError("Document the engine/platform limitation and compatibility evidence")
            report.add("compatibility", "Engine-only fallback", "Verified",
                       data["reason"] + " · " + data["compatibility"])
            choice = "engine"

        def check(key, title, context, issue=""):
            stamp = readiness.fingerprint([report.pair, choice, context])
            if not choice:
                issue = "Resolve the listening decision first."
            if not issue:
                report.stamps["spatial." + key] = stamp
            answer = answers.get("spatial." + key, ("Missing", ""))
            report.add(key, title, *readiness.checked(root, answer, evaluate, stamp, issue))

        check("cues", "Locate cues in play, including obstruction and room transitions",
              [data.get("reason"), data.get("compatibility"), data.get("scene")])
        check("access", "Test headphones, speakers, mono, mute and equivalent cues", data.get("device"))
        if choice == "steam_audio":
            check("integration", "Verify plugin, geometry, bake freshness and packaged fallback",
                  data.get("integration"), "" if meaningful(data.get("integration")) else "Record version and bake configuration.")
        if shared.scope.get("voice") in ("proximity", "radio", "custom") or data.get("spatial_voice") is True:
            check("voice", "Test spatial voice, receiver limits, silence and pings with synthetic audio",
                  [shared.scope.get("voice"), shared.scope.get("communication")])
        if "pvp" in shared.scope.get("modes", []) or data.get("competitive") is True:
            check("fairness", "Compare detection across quality settings, devices and fallbacks",
                  [shared.scope.get("modes"), shared.scope.get("rules"), data.get("targets")])
        targets = data.get("targets", {})
        if not isinstance(targets, dict):
            raise ValueError("Expected per-target audio settings")
        if not scope.get("targets"):
            report.add("targets", "Verify target audio budgets", "Missing", "Confirm targets in delivery.json.")
        for name in scope.get("targets", []):
            target = targets.get(name, {})
            if not isinstance(target, dict):
                raise ValueError("Expected a target audio object")
            route = target.get("renderer")
            issue = ""
            if (route not in ("engine", "steam_audio") or (choice == "engine" and route != "engine")
                    or not all(meaningful(target.get(k)) for k in ("budget", "observed", "fallback"))):
                issue = "Record renderer, budget, observed load and fallback."
            elif target.get("passed") is not True:
                issue = "Meet the target budget and preserve the core cues."
            check("target." + name, "Target playback and load · " + name, [name, target, data.get("integration")], issue)
        return report
    except (OSError, ValueError, RecursionError, RuntimeError, OverflowError) as exc:
        report = Report()
        report.add("scope", "Check spatial-audio.json", "Missing", str(exc))
        return report


def panel(root, report, badge, preview):
    if not report.rows or report.rows[0][3] == "N/A":
        return ""
    data = report.data
    parts = ['<section id="spatial-audio"><h2>Spatial Audio</h2>']
    if data.get("mode") == "compare":
        for key, title in CONTEXT.items():
            if meaningful(data.get(key)):
                parts.append(f'<div><b>{title}</b> · {escape(data[key])}</div>')
        parts.append('<div class="compare">')
        for key, title in SOURCES.items():
            item = data.get(key, {})
            parts.append(f'<div><h3>{title}</h3>')
            parts.append(preview(root, report.clips[key]) if key in report.clips else '<p class="flag">Capture missing</p>')
            if meaningful(item.get("observed")):
                parts.append(f'<p>{escape(item["observed"])}</p>')
            parts.append("</div>")
        parts.append('</div>')
        if len(report.clips) == 2:
            parts.append('<button type="button" id="swap-audio" hidden>Switch A/B at current time</button> '
                         '<span role="status" id="audio-status"></span>')
        parts.append('<table><caption>Same scene · B minus A</caption>'
                     '<thead><tr><th>Measurement</th><th>A</th><th>B</th><th>Change</th></tr></thead><tbody>')
        for key, title in METRICS.items():
            values = [data.get(k, {}).get(key) for k in SOURCES]
            delta = f"{values[1] - values[0]:+.3g}" if all(metric(key, v) for v in values) else "—"
            cells = "".join(f"<td>{v if metric(key, v) else '—'}</td>" for v in values)
            parts.append(f'<tr><th scope="row">{title}</th>{cells}<td>{delta}</td></tr>')
        parts.append("</tbody></table>")
        if report.pair:
            parts.append(f'<details><summary>Comparison ID for the owner decision</summary><code>{report.pair}</code></details>')
    if meaningful(data.get("integration")):
        parts.append(f'<p>Integration · {escape(data["integration"])}</p>')
    for _, key, title, status, note in report.rows:
        parts.append(f'<div class="row">{badge(status)} <b>{escape(title)}</b><div>{escape(note)}</div>')
        if key.startswith("spatial.target."):
            target = data["targets"].get(key[len("spatial.target."):], {}) if "targets" in data else {}
            for k in ("renderer", "budget", "observed", "fallback"):
                if meaningful(target.get(k)):
                    parts.append(f'<div>{k.title()} · {escape(target[k])}</div>')
        if key in report.stamps and status != "Verified":
            parts.append(f'<details><summary>{escape(key)} · After runtime review</summary>'
                         f'<code>@input:{report.stamps[key]}</code></details>')
        parts.append("</div>")
    if len(report.clips) == 2:
        parts.append("""<script>
(() => {
  const players = document.querySelectorAll('#spatial-audio audio');
  const swap = document.getElementById('swap-audio');
  const status = document.getElementById('audio-status');
  if (players.length !== 2) return;
  let active = 0;
  players.forEach((player, index) => {
    player.addEventListener('play', () => {
      players[1 - index].pause();
      active = index;
      swap.hidden = false;
      status.textContent = index ? 'B · Steam Audio' : 'A · Engine audio';
    });
  });
  swap.addEventListener('click', async () => {
    const from = players[active], to = players[1 - active];
    from.pause();
    to.currentTime = from.ended ? 0 : from.currentTime;
    to.volume = from.volume;
    to.muted = from.muted;
    try { await to.play(); }
    catch { status.textContent = 'Playback unavailable. Check the local capture and codec.'; }
  });
})();
</script>""")
    return "".join(parts) + "</section>"
