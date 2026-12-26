"""Batch transparent monochrome masks into a new local output directory."""
import argparse
from pathlib import Path


def export(sources, output, color, badge=None, pixel=False):
    from PIL import Image, ImageColor
    if len({p.stem.casefold() for p in sources}) != len(sources):
        raise ValueError("Use distinct icon names")
    ink = ImageColor.getrgb(color)
    resample = Image.Resampling.NEAREST if pixel else Image.Resampling.LANCZOS

    def mask(path, size):
        with Image.open(path, formats=["PNG"]) as image:
            alpha = image.convert("RGBA").getchannel("A")
            if not alpha.getbbox() or alpha.getextrema()[0] != 0:
                raise ValueError("Expected a visible transparent mask")
            alpha = alpha.crop(alpha.getbbox())
            scale = size / max(alpha.size)
            dims = tuple(max(1, round(n * scale)) for n in alpha.size)
            layer = Image.new("RGBA", dims, ink)
            layer.putalpha(alpha.resize(dims, resample))
            return layer

    output.mkdir(exist_ok=False)
    for source in sources:
        for size in (16, 24, 32, 48, 64):
            tile = Image.new("RGBA", (size, size))
            base = mask(source, size * 3 // 4)
            tile.alpha_composite(base, ((size-base.width)//2, (size-base.height)//2))
            if badge:
                mark = mask(badge, size * 3 // 8)
                tile.alpha_composite(mark, (size-mark.width, size-mark.height))
            tile.save(output / f"{source.stem}-{size}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("sources", nargs="+", type=Path)
    parser.add_argument("--color", default="#ffffff")
    parser.add_argument("--badge", type=Path)
    parser.add_argument("--pixel", action="store_true")
    export(**vars(parser.parse_args()))
