"""Save one Lospec palette locally. Only the explicit slug command uses the network."""
import argparse
import json
from pathlib import Path
import re
from urllib.request import build_opener, HTTPRedirectHandler

BASE = "https://lospec.com/palette-list/"
LIMIT = 128 * 1024


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def colors(values):
    if not isinstance(values, list) or not 1 <= len(values) <= 4096:
        raise ValueError("Expected 1–4096 palette entries")
    if not all(isinstance(v, str) and re.fullmatch(r"#?[0-9a-fA-F]{6}", v) for v in values):
        raise ValueError("Expected six-digit RGB colors")
    return ["#" + v.lstrip("#").upper() for v in values]


def url(slug):
    if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,119}", slug):
        raise ValueError("Use a single Lospec palette slug")
    return BASE + slug


def palette(data, slug):
    if not isinstance(data, dict) or not all(isinstance(data.get(k), str) and data[k].strip()
                                             for k in ("name", "author")):
        raise ValueError("Confirm the palette name and author")
    return dict(name=data["name"], author=data["author"], url=url(slug), colors=colors(data.get("colors")))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("output", type=Path)
    parser.add_argument("--input", type=Path, help="Use a previously downloaded JSON file offline")
    args = parser.parse_args(argv)
    try:
        endpoint = url(args.slug) + ".json"
        if args.output.suffix.lower() != ".json" or args.output.exists() or args.output.is_symlink():
            raise ValueError("Choose a new .json path")
        stream = (args.input.open("rb") if args.input else
                  build_opener(NoRedirect()).open(endpoint, timeout=10))
        with stream:
            raw = stream.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise ValueError("Oversized response")
        result = palette(json.loads(raw), args.slug)
        with args.output.open("x", encoding="utf8") as target:
            json.dump(result, target, indent=2)
            target.write("\n")
        print("Saved candidate", args.output, "· check rights before adoption")
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
