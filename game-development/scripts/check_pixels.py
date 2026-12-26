"""Read-only checks for regular PNG sheets with a shared pixel profile."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re


def profile(data):
    def integers(values, length, low, high):
        return (isinstance(values, list) and len(values) == length and
                all(type(v) is int and low <= v <= high for v in values))

    keys = {"cell", "layout", "block", "palette", "alpha"}
    if not isinstance(data, dict) or set(data) != keys:
        raise ValueError("Expected cell, layout, block, palette and alpha")
    for key in ("cell", "layout"):
        if not integers(data[key], 2, 1, 2**31 - 1):
            raise ValueError(f"Expected two positive integers for {key}")
    block = data["block"]
    if type(block) is not int or block < 1:
        raise ValueError("Expected a positive integer block size")
    colors, alpha = data["palette"], data["alpha"]
    if not isinstance(colors, list) or not colors or not all(
            isinstance(c, str) and re.fullmatch("#[0-9a-fA-F]{6}", c) for c in colors):
        raise ValueError("Expected a nonempty list of #RRGGBB colors")
    if not isinstance(alpha, list) or not alpha or not integers(alpha, len(alpha), 0, 255):
        raise ValueError("Expected a nonempty list of alpha bytes")
    size = tuple(c * n * block for c, n in zip(data["cell"], data["layout"]))
    return size, block, {tuple(bytes.fromhex(c[1:])) for c in colors}, set(alpha)


def inspect(image, rules):
    size, block, palette, alpha = rules
    if image.size != size:
        return {"size": {"expected": size, "actual": image.size}}
    pixels = image.convert("RGBA").load()
    issues = {}

    def flag(kind, x, y, value):
        if kind not in issues:
            issues[kind] = {"count": 0, "first": [x, y], "value": value}
        issues[kind]["count"] += 1

    for y in range(size[1]):
        for x in range(size[0]):
            p = pixels[x, y]
            if p[3] not in alpha:
                flag("alpha", x, y, p[3])
            if p[3] and p[:3] not in palette:
                flag("palette", x, y, "#%02X%02X%02X" % p[:3])
            if block > 1:
                origin = pixels[x - x % block, y - y % block]
                if p != origin and (p[3] or origin[3]):
                    flag("block", x, y, p)
    return issues


def scan(path, allowed=None, alpha=None):
    """Measure a static PNG at source resolution. Sample no pixels under zero alpha."""
    from PIL import Image
    try:
        source = Image.open(path, formats=["PNG"])
    except Image.DecompressionBombError as exc:
        raise ValueError("PNG exceeds safe decoding limits") from exc
    with source as image:
        if getattr(image, "is_animated", False) or image.width * image.height > 16777216:
            raise ValueError("Use static PNG frames up to 16 megapixels each")
        size = image.size
        rgba = image.convert("RGBA")
    counts = Counter()
    rejected = Counter()
    first = None
    bad_alpha = 0
    for i, (r, g, b, a) in enumerate(rgba.getdata()):
        if alpha is not None and a not in alpha:
            bad_alpha += 1
            if first is None:
                first = [i % size[0], i // size[0], "alpha " + str(a)]
        if a == 0:
            continue
        color = "#%02X%02X%02X" % (r, g, b)
        counts[color] += 1
        if len(counts) > 65536:
            raise ValueError("Too many colors for a source palette. Inspect a representative crop")
        if allowed is not None and color not in allowed:
            rejected[color] += 1
            if first is None:
                first = [i % size[0], i // size[0], color]
    return dict(counts=counts, rejected=rejected, alpha=bad_alpha, first=first)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("images", nargs="+", type=Path)
    args = parser.parse_args(argv)
    try:
        from PIL import Image
    except ImportError:
        parser.error("Pillow unavailable. Use the manual pixel checks.")
    try:
        rules = profile(json.loads(args.profile.read_text(encoding="utf-8")))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    status = 0
    for path in args.images:
        try:
            with Image.open(path, formats=["PNG"]) as image:
                if image.n_frames != 1:
                    raise ValueError("Export static PNG frames first")
                issues = inspect(image, rules)
            if issues:
                status = max(status, 1)
        except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
            issues = {"input": str(error)}
            status = 2
        print(json.dumps({"file": str(path), "issues": issues}))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
