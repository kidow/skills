"""Select a project test tier without discovering or executing project code."""
import os
import re
import subprocess
from pathlib import Path


LIGHT = {".md", ".rst", ".png", ".jpg", ".jpeg", ".webp", ".svg"}
COMBAT = re.compile(r"combat|battle|boss|attack|damage|weapon|projectile|hitbox|hurtbox|enemy|enemies")


def changed():
    def git(*args):
        result = subprocess.run(["git", *args], capture_output=True)
        if result.returncode:
            raise ValueError("Cannot infer changes. Supply project-relative paths or use --all.")
        return result.stdout

    if git("rev-parse", "--show-prefix").strip():
        raise ValueError("Run from the repository root or supply game-relative paths.")
    paths = set()
    for args in (("diff", "--no-renames", "--name-only", "-z"),
                 ("diff", "--cached", "--no-renames", "--name-only", "-z"),
                 ("ls-files", "--others", "--exclude-standard", "-z")):
        paths.update(os.fsdecode(name) for name in git(*args).split(b"\0") if name)
    return sorted(paths)


def select(paths, full=False, combat=False):
    if not paths and not full:
        raise ValueError("No changes found. Supply paths or use --all. No tests ran.")
    paths = [Path(name) for name in paths]
    if any(p.is_absolute() or ".." in p.parts for p in paths):
        raise ValueError("Use project-relative change paths.")
    gameplay = [p for p in paths if p.suffix.lower() not in LIGHT]
    combat = combat or any(COMBAT.search(str(p).lower()) for p in gameplay)
    tier = "all" if full else "p1" if gameplay or combat else "p0"
    return [tier] + (["--combat"] if combat and not full else [])


def plan(args):
    paths = args.paths or ([] if args.all else changed())
    selection = select(paths, args.all, args.combat)
    print(" ".join(selection), flush=True)
    if args.runner:
        runner = Path(args.runner)
        if runner.is_absolute() or ".." in runner.parts or not runner.is_file():
            raise ValueError("Specify a reviewed executable in the game directory.")
        if runner.resolve() != runner.absolute():
            raise ValueError("Use the local runner directly without symlinks.")
        result = subprocess.run([str(runner.resolve()), *selection])
        if result.returncode:
            raise SystemExit(result.returncode if result.returncode > 0 else 1)
