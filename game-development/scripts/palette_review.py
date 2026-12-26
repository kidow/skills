"""Offline palette policy. All pages and release checks share this report."""
import hashlib
import json
import re

import check_pixels
from evidence import local_file, meaningful, read
from lospec_palette import colors


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def key(value):
    require(isinstance(value, str) and re.fullmatch("[a-z][a-z0-9-]{0,63}", value),
            "Use short lowercase identifiers with hyphens")
    return value


def luminance(color):
    rgb = (int(color[i:i+2], 16)/255 for i in (1, 3, 5))
    return sum(w * (v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4)
               for w,v in zip((.2126,.7152,.0722),rgb))


def contrast(a, b):
    dark, light = sorted((luminance(a), luminance(b)))
    return (light+.05)/(dark+.05)


def file(root, path, extensions):
    result = local_file(root, path) if meaningful(path) else None
    require(result and result.suffix.lower() in extensions, "Check local evidence · " + str(path))
    return result


def checksum(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(65536), b""):
            h.update(part)
    return h.hexdigest()


class Report:
    def __init__(self, stale):
        self.stale = stale
        self.checks = []
        self.choices = {}
        self.roles = {}
        self.groups = {}
        self.pairs = []
        self.assets = {}
        self.maps = {}
        self.effects = {}
        self.stamp = ""
        self.selected = ""
        self.data = {}

    def add(self, ident, label, status, note):
        if self.stale and status == "Verified":
            status, note = "Needs verification", "Refresh project evidence"
        self.checks.append(("Palettes", "palette." + ident, label, status, note))
        return status

    def baseline(self, root):
        data = self.data
        choices = data.get("choices")
        require(isinstance(choices, list) and choices, "Register the art directions and their palettes")
        scenes = set()
        for choice in choices:
            ident = key(choice["id"])
            require(ident not in self.choices, "Duplicate palette choice")
            path = file(root, choice["file"], {".json"})
            require(path.stat().st_size <= 262144, "Use compact palette snapshots")
            source = json.loads(path.read_bytes())
            require(all(meaningful(source.get(k)) for k in ("name", "author")), "Record name and author")
            scene = file(root, choice["scene"], {".png", ".jpg", ".jpeg", ".webp"})
            scene_hash = checksum(scene)
            scenes.add(scene_hash)
            self.choices[ident] = dict(name=source["name"], author=source["author"],
                url=str(source.get("url","")), colors=colors(source["colors"]),
                scene=choice["scene"], scene_hash=scene_hash, note=str(choice.get("note","")))
        require(meaningful(data.get("selected")), "Choose the palette with its representative art direction")
        self.selected = key(data["selected"])
        require(self.selected in self.choices, "Choose a registered art direction")
        if data.get("existing") is True:
            require(meaningful(data.get("prior_approval")), "Reference the existing art approval")
        else:
            require(len(self.choices) == len(scenes) == 4, "Show four distinct art scenes with palettes")
            require(meaningful(data.get("research")), "Record Lospec and original alternatives")
        selected = self.choices[self.selected]
        allowed = set(selected["colors"])
        for name, ramp in data["roles"].items():
            values = colors(ramp)
            require(set(values) <= allowed, "Role outside the selected palette · " + name)
            self.roles[key(name)] = values
        require(self.roles, "Define ordered color roles")
        for family, spec in data["families"].items():
            roles = spec["roles"]
            require(isinstance(roles, list) and roles and all(r in self.roles for r in roles),
                    "Link each family to known roles · " + family)
            alpha = spec.get("alpha", [0,255])
            require(isinstance(alpha, list) and alpha and all(type(a) is int and 0 <= a <= 255 for a in alpha),
                    "Invalid alpha policy · " + family)
            self.groups[key(family)] = dict(roles=roles, alpha=alpha,
                colors=list(dict.fromkeys(c for r in roles for c in self.roles[r])))
        require(self.groups, "Define at least one source family")
        for name, spec in data["families"].items():
            if "variant_of" in spec:
                parent = spec["variant_of"]
                require(parent in self.groups and "variant_of" not in data["families"][parent]
                        and meaningful(spec.get("review")), "Check parent and variant playback · " + name)
                require([len(self.roles[r]) for r in spec["roles"]] ==
                        [len(self.roles[r]) for r in self.groups[parent]["roles"]],
                        "Match the parent ramp lengths · " + name)
        require(meaningful(data.get("rights")) and meaningful(data.get("approval")),
                "Record usage rights and joint owner approval")
        self.stamp = digest([self.selected, selected, data["roles"], data["families"],
                             data["rights"], data["approval"], data.get("prior_approval")])
        ok = self.stamp == data.get("reviewed")
        self.add("baseline", "Art direction and palette", "Verified" if ok else "Needs verification",
                 data["approval"] if ok else "Confirm the approved baseline fingerprint in Design System")

    def access(self):
        pairs = self.data.get("contrast")
        if not isinstance(pairs, list) or not pairs:
            self.add("contrast", "Critical color pairs", "Missing", "Record contrast and non-color cues")
            return
        for index, pair in enumerate(pairs, 1):
            label = pair["use"]
            a,b = colors([pair["foreground"],pair["background"]])
            minimum = pair["minimum"]
            require(meaningful(label) and type(minimum) in (int,float) and 1 <= minimum <= 21,
                    "Set a use and contrast target from 1 to 21")
            require(all(any(c in ramp for ramp in self.roles.values()) for c in (a,b)),
                    "Choose both contrast colors from active roles")
            ratio = contrast(a,b)
            ok = ratio >= minimum and meaningful(pair.get("cue")) and meaningful(pair.get("observed"))
            note = f"{ratio:.2f}:1 / target {minimum}:1 · " + (
                pair["observed"] if ok else "Check contrast, non-color cue and play evidence")
            status = self.add("contrast." + str(index), label, "Verified" if ok else "Missing", note)
            self.pairs.append((label,a,b,status,note,str(pair.get("cue",""))))

    def source(self, root, entry):
        name = entry["source"]
        family = entry.get("palette")
        ident = "source." + digest(name)[:16]
        info = self.assets[name] = {"family": str(family or "")}
        status = "Missing"
        try:
            if not family and meaningful(entry.get("palette_excluded")):
                status, note = "N/A", entry["palette_excluded"]
            else:
                require(isinstance(family, str) and family in self.groups,
                        "Assign a palette family or explain exclusion")
                spec = self.groups[family]
                path = file(root, entry.get("palette_png", name), {".png"})
                allowed = set(spec["colors"])
                exception = entry.get("palette_exception")
                if exception is not None:
                    require(isinstance(exception, dict) and meaningful(exception.get("approval"))
                            and meaningful(exception.get("reason")) and exception.get("sha256") == checksum(path)
                            and exception.get("baseline") == self.stamp, "Review the exact palette exception")
                    allowed.update(colors(exception.get("colors")))
                sample = check_pixels.scan(path, allowed, set(spec["alpha"]))
                info.update(sample)
                require(sample["counts"], "No visible source pixels")
                if sample["first"]:
                    note = (f'{sum(sample["rejected"].values())} off-palette pixels · '
                            f'{sample["alpha"]} alpha violations · first {sample["first"]}')
                else:
                    status, note = "Verified", f'{len(sample["counts"])} visible colors · {family}'
                    if exception:
                        note += " · Approved exception · " + exception["reason"]
        except ImportError:
            note = "Install Pillow in the checker environment to inspect PNGs"
        except (OSError, ValueError, SyntaxError, RuntimeError, OverflowError) as exc:
            note = str(exc)
        info["note"] = note
        info["status"] = self.add(ident, name, status, note)

    def region(self, row):
        item = row.get("item", {})
        names = list(item.get("assets", [])) + list(row.get("ldtk", {}).get("assets", {}))
        linked = {n:self.assets[n] for n in names if n in self.assets}
        group = item.get("palette")
        if not linked and group is None:
            return
        info = self.maps[row["key"]] = dict(linked=linked, family=str(group or ""))
        if group is not None:
            note = row["scene"].get("palette_observed")
            valid = isinstance(group, str) and group in self.groups and meaningful(note)
            info["note"] = note if valid else "Check biome family and palette_observed in map export"
            info["status"] = self.add("map." + row["key"], "Biome · " + row["key"],
                                      "Verified" if valid else "Missing", info["note"])

    def effect(self, root, entry):
        shader = entry["shader"]
        info = self.effects[entry["source"]] = {}
        for side in ("before","after"):
            path = shader.get(side)
            if not isinstance(path, str) or not path.lower().endswith(".png"):
                continue
            try:
                info[side] = check_pixels.scan(file(root,path,{".png"}))["counts"]
            except (ImportError, OSError, ValueError, SyntaxError, RuntimeError, OverflowError):
                continue
        note = shader.get("palette_observed")
        ok = meaningful(note) and shader.get("passed") is True
        info["note"] = note if ok else "Compare visibility before and after shading in play"
        info["status"] = self.add("effect." + entry["shader_id"], entry["name"] + " · rendered colors",
                                  "Verified" if ok else "Missing", info["note"])


def inspect(root, library, maps, stale=False):
    report = Report(stale)
    try:
        raw = read(root / "palettes.json")
        if not raw and not (root / "palettes.json").exists():
            marked = re.search(r"(?im)^- Art style:[ \t]*(?:pixel[ -]?art|limited palette)\b",
                               read(root / "progress.md"))
            if not marked and not any("palette" in e for e,_,_ in library) and not any(
                    "palette" in row.get("item", {}) for row in maps):
                return report
            raise ValueError("Record the pixel art direction in palettes.json")
        data = json.loads(raw)
        require(isinstance(data, dict), "Expected palettes.json object")
        report.data = data
        report.baseline(root)
    except (ValueError, TypeError, AttributeError, KeyError, OSError, RecursionError, RuntimeError) as exc:
        report.add("record", "Palette record", "Missing", "Check palettes.json · " + str(exc))
        return report
    try:
        report.access()
    except (ValueError, TypeError, AttributeError, KeyError) as exc:
        report.add("contrast", "Color pairs", "Missing", "Check contrast pairs · " + str(exc))
    for entry, _, _ in library:
        if "shader_snapshot" in entry:
            report.effect(root, entry)
        elif (not entry.get("planned") or local_file(root, entry["source"])) and (entry["source"].lower().endswith(".png")
                or "palette" in entry or "palette_png" in entry):
            report.source(root, entry)
    if not any("counts" in info for info in report.assets.values()):
        report.add("sources", "Source palette checks", "Missing", "Register a representative PNG in Asset Library")
    for row in maps:
        report.region(row)
    return report
