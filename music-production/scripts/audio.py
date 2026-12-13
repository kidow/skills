"""Inspect audio, mix aligned stems or render a measured two-pass loudness target."""
import argparse
import json
import math
import re
import subprocess
from pathlib import Path


def execute(*args):
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr[-1000:] or "Audio tool failed")
    return result


def inspect(path):
    data = json.loads(execute("ffprobe", "-v", "error", "-select_streams", "a:0",
                              "-show_entries", "stream=sample_rate,channels,codec_name,duration",
                              "-of", "json", str(path)).stdout)
    if not data["streams"]:
        raise ValueError("Missing audio stream")
    return data["streams"][0]


def measure(path, target):
    logs = execute("ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-map", "0:a:0",
                   "-af", target + (":" if "=" in target else "=") + "print_format=json",
                   "-f", "null", "-").stderr
    matches = re.findall(r'\{\s*"input_i"[^{}]+\}', logs)
    if not matches:
        raise ValueError("No loudness report")
    return json.loads(matches[-1])


def process(mode, sources, output=None, lufs=None, peak=None, lra=None):
    paths = [Path(p).resolve(strict=True) for p in sources]
    if not paths or any(not p.is_file() for p in paths):
        raise ValueError("Use local files")
    if (mode == "mix" and len(paths) < 2) or (mode != "mix" and len(paths) != 1):
        raise ValueError("Mix needs multiple stems. Other modes take one file.")
    specs = [inspect(p) for p in paths]
    if mode == "inspect":
        return dict(specs[0], **measure(paths[0], "loudnorm"))
    if not output or Path(output).suffix.lower() != ".wav":
        raise ValueError("Provide a new WAV path")
    dest = Path(output)
    if dest.exists() or dest.is_symlink():
        raise ValueError("Output already exists")
    cmd = ["ffmpeg", "-nostdin", "-n", "-v", "error"]
    for path in paths:
        cmd.extend(["-i", str(path)])
    rate = specs[0]["sample_rate"]
    if mode == "mix":
        if len({(s["sample_rate"], s["channels"]) for s in specs}) != 1:
            raise ValueError("Align rates and channels first")
        inputs = "".join(f"[{i}:a:0]" for i in range(len(paths)))
        cmd.extend(["-filter_complex", inputs + f"amix=inputs={len(paths)}:normalize=1[out]",
                    "-map", "[out]"])
    elif mode == "master":
        if None in (lufs, peak, lra):
            raise ValueError("Supply target LUFS, true peak and loudness range")
        target = f"loudnorm=I={lufs}:TP={peak}:LRA={lra}"
        report = measure(paths[0], target)
        fields = {"I":"input_i", "TP":"input_tp", "LRA":"input_lra", "thresh":"input_thresh"}
        if not all(math.isfinite(float(report[key])) for key in [*fields.values(), "target_offset"]):
            raise ValueError("Unmeasurable signal")
        params = "".join(f":measured_{k}={report[v]}" for k, v in fields.items())
        cmd.extend(["-map", "0:a:0", "-af", target + params + ":linear=true:offset=" + report["target_offset"]])
    else:
        cmd.extend(["-map", "0:a:0"])
    execute(*cmd, "-ar", rate, "-c:a", "pcm_f32le", str(dest.absolute()))
    return dict(inspect(dest.absolute()), **measure(dest.absolute(), "loudnorm"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["inspect", "mix", "master", "convert"])
    parser.add_argument("sources", nargs="+")
    parser.add_argument("-o", "--output")
    for name in ("lufs", "peak", "lra"):
        parser.add_argument("--" + name, type=float)
    try:
        print(json.dumps(process(**vars(parser.parse_args())), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
