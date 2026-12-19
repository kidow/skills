"""Shared checks for local development and release evidence."""
import re
import hashlib
from pathlib import Path


def read(path):
    if path.is_symlink():
        raise ValueError(f"Expected local checklist file: {path}")
    return path.read_text(encoding="utf8") if path.exists() else ""


def meaningful(value):
    if not isinstance(value, str):
        return False
    text = " ".join(value.lower().split()).strip(" .?!-")
    if text.startswith(("@sha256:", "@input:")):
        return False
    if re.match(r"^(?:not (?:yet )?(?:tested|approved|verified|implemented|run)|untested|"
                r"pending approval|no evidence|failed|todo|tbd)\b", text):
        return False
    return bool(any(c.isalnum() for c in text) and text not in {
        "todo", "tbd", "pending", "none", "n/a", "na", "skip", "skipped", "unknown",
        "excluded", "not applicable", "no evidence", "untested", "not tested", "not run",
        "not verified", "failed", "unverified", "missing", "not checked", "not implemented",
        "placeholder", "not yet", "later", "false", "not approved", "denied", "rejected",
        "awaiting approval", "no approval", "pending approval", "not passed"})


def version(root):
    values = re.findall(r"^- Version:[ \t]*(.*)$", read(root / "progress.md"), re.M)
    return values[0].strip() if len(values) == 1 else ""


def local_file(root, name):
    base = root.parent.parent.resolve()
    path = base / name
    if (not name or "\0" in name or Path(name).is_absolute() or ".." in Path(name).parts
            or path.resolve() != path or not path.is_file() or not path.stat().st_size):
        return None
    return path


def assess(root, answer):
    status, note = answer
    if status == "Verified" and " @sha256:" in note:
        note, *sources = note.split(" @sha256:")
        for source in sources:
            digest, _, name = source.partition(":")
            path = local_file(root, name)
            if not path:
                return "Needs verification", "Check source: " + name
            sha = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(65536), b""):
                    sha.update(chunk)
            if digest != sha.hexdigest():
                return "Needs verification", "Changed source: " + name
    if status in ("Verified", "N/A"):
        if not meaningful(note):
            return "Missing", "Supply evidence or an exclusion reason."
        if note.startswith("file:"):
            if status == "N/A":
                return "Missing", "Explain the exclusion."
            if not local_file(root, note[5:].strip()):
                return "Needs verification", "Missing evidence: " + note
    return status, note
