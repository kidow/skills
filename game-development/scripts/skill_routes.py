"""Local-only game engine detection and optional upstream reference routing."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

PIN = "88cd631ecabee53d1a5d0bdb3e05bfab095249a8"
ROOT = Path(__file__).resolve().parents[1]
CATALOG = {}
GROUPS = {}


def group(engine, folder, entries):
    routes = {}
    for line in entries.strip().splitlines():
        name, *topics = line.split()
        CATALOG[name] = f"skills/{folder}/{name}/SKILL.md"
        for topic in topics + [name]:
            routes[topic] = name
    GROUPS[engine] = routes


group("godot", "godot", """
godot-gdscript scripting
godot-nodes-scenes scenes
godot-signals-groups events
godot-2d-movement movement
godot-tilemap tiles
godot-physics physics
godot-ui-control ui
godot-animation animation
godot-shaders shaders
godot-3d-essentials 3d
godot-resources resources inventory
godot-audio audio
godot-multiplayer network
godot-export build
godot-csharp csharp
godot-gdscript-headless-testing test
""")
group("unity", "unity", """
unity-csharp-scripting scripting csharp
unity-input-system input
unity-physics physics
unity-animation animation
unity-scriptableobjects resources inventory
unity-tilemap-2d tiles
unity-navmesh navigation
unity-build-pipeline build
unity-build-size size
""")
group("unreal", "unreal", """
unreal-blueprints blueprints
unreal-cpp-gameplay scripting cpp
unreal-enhanced-input input
unreal-behavior-trees ai
unreal-niagara effects
unreal-packaging build
""")
group("ebitengine", "ebitengine", "ebitengine-game core")
group("phaser", "web-engines", "phaser-core core\nphaser-arcade-physics physics")
group("pixi", "web-engines", "pixijs-rendering core rendering")
group("three", "web-engines", """
threejs-scene-setup core scenes
threejs-gltf-loading gltf
threejs-materials-lighting materials lighting
""")
for key, name in {"pygame":"pygame-core","love2d":"love2d-core","bevy":"bevy-ecs","defold":"defold-core"}.items():
    group(key, "other-engines", name + " core")
group("roblox", "other-engines", """
roblox-luau scripting
roblox-datastores saves
roblox-ui ui
roblox-networking network
roblox-characters characters
roblox-physics physics
roblox-studio-workflow studio
roblox-simulator-economy economy
""")
ENGINES = tuple(GROUPS)
group("shared", "disciplines", """
ai-behavior-trees-utility-ai utility
audio-design audio
camera-systems camera
create-game-assets art
dialogue-systems dialogue
game-ai ai
game-feel feel
game-ui-ux ui
input-systems input
level-design levels
performance-optimization performance
physics-tuning physics
procedural-gen procedural
save-systems saves
shader-programming shaders
""")
group("genre", "genres", """
card-game cards
fps-shooter fps
platformer
puzzle
roguelike
rpg
survival-crafting survival
tower-defense
visual-novel
""")
group("workflow", "workflows", """
game-docs docs
game-jam jam
itch-publish itch
prototype-fast prototype
steam-publish steam
""")


PROVIDERS = {
    "base": (PIN, "GAMEDEV_SKILLS_ROOT"),
    "studio": ("31d70cc1dabdeb08f4e12e9b2209de4d262e7f96", "GAMEDEV_STUDIO_ROOT"),
    "unity": ("47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3", "GAMEDEV_UNITY_ROOT"),
    "aba": ("23cc9763a2538f66eb0af1b727dcf877b44f07c6", "GAMEDEV_ABA_ROOT"),
    "phaser": ("f23171b8caf432b53c2600fe4bfdb40a608ea08e", "GAMEDEV_PHASER_ROOT"),
}
SOURCE = dict.fromkeys(CATALOG, "base")
for provider, scope, topic, path in (
    ("studio", "workflow", "web-playtest", "plugins/game-studio/skills/game-playtest/SKILL.md"),
    ("studio", "shared", "sprites", "plugins/game-studio/skills/sprite-pipeline/SKILL.md"),
    ("studio", "shared", "web-3d", "plugins/game-studio/skills/web-3d-asset-pipeline/SKILL.md"),
    ("unity", "unity", "atlas", "skills/manage-sprite-atlas/SKILL.md"),
    ("aba", "genre", "alternating-turns", "plugins/gameplay-debugging-toolkit/skills/verifying-turn-based-games/SKILL.md"),
    ("aba", "godot", "synth", "plugins/godot-mini-game-builder/skills/creating-godot-procedural-audio/SKILL.md"),
    ("aba", "shared", "readability", "plugins/one-button-game-builder/skills/auditing-game-screen-readability/SKILL.md"),
    ("aba", "shared", "balance", "plugins/one-button-game-builder/skills/evaluating-gameplay-balance/SKILL.md"),
    ("phaser", "phaser", "matter", "skills/physics-matter/SKILL.md"),
    ("phaser", "phaser", "migration-v4", "skills/v3-to-v4-migration/SKILL.md"),
):
    name = Path(path).parent.name
    SOURCE[name] = provider
    CATALOG[name] = path
    GROUPS[scope].update({topic: name, name: name})


def detect(root):
    found = {}
    def mark(engine, evidence):
        found.setdefault(engine, []).append(evidence)
    for pat, engine in [('project.godot','godot'), ('*.uproject','unreal'),
                        ('ProjectSettings/ProjectVersion.txt','unity'), ('game.project','defold')]:
        if any(p.is_file() for p in root.glob(pat)):
            mark(engine, pat)
    for path in root.glob('*.project.json'):
        if '"$className"' in path.read_text(errors='replace') and '"tree"' in path.read_text(errors='replace'):
            mark('roblox', path.name)
    package = root / 'package.json'
    if package.is_file():
        try:
            data = json.loads(package.read_text())
            for dep, engine in [('phaser','phaser'), ('pixi.js','pixi'), ('three','three')]:
                if any(dep in data.get(k, {}) for k in ('dependencies','devDependencies')):
                    mark(engine, dep)
        except (ValueError, AttributeError, TypeError):
            found.setdefault('unknown', []).append('invalid package.json')
    for file, pattern, engine in [
        ('go.mod',r'github\.com/hajimehoshi/ebiten','ebitengine'),
        ('Cargo.toml',r'(?m)^\s*bevy\s*[.=]','bevy'),
        ('main.lua',r'\blove\.(load|update|draw)','love2d'),
        ('requirements.txt',r'(?mi)^pygame\b','pygame'),
        ('main.py',r'(?m)^\s*(import pygame|from pygame\b)','pygame')]:
        path = root / file
        if path.is_file() and re.search(pattern, path.read_text(errors='replace')):
            mark(engine, file)
    return found


def verified(root, names, provider="base"):
    pin = PROVIDERS[provider][0]
    names = [n for n in names if SOURCE[n] == provider]
    if not names or not root or not root.is_dir():
        return {}
    root = root.resolve()
    def git(*args):
        return subprocess.check_output(['git','-C',str(root),*args], stderr=subprocess.DEVNULL, timeout=8).decode().strip()
    try:
        if Path(git('rev-parse','--show-toplevel')).resolve() != root or git('rev-parse','HEAD') != pin:
            return {}
        entries = {p: meta.split()[-1] for meta,p in
                   (line.split('\t',1) for line in git('--no-replace-objects','ls-tree','-r',pin,'--',
                                                    *(CATALOG[n] for n in names)).splitlines())}
    except (OSError, subprocess.SubprocessError, ValueError):
        return {}
    out = {}
    for name in names:
        rel = CATALOG[name]
        path = root / rel
        try:
            if not path.is_file() or path.resolve() != path or path.stat().st_size > 102400:
                continue
            data = path.read_bytes()
            if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == entries.get(rel):
                out[name] = str(path)
        except (OSError, RuntimeError):
            continue
    return out


def candidates(engine, topics):
    order = ([engine] if engine in ENGINES else []) + ['shared','genre','workflow']
    hits = [GROUPS[g][t] for g in order for t in topics if t in GROUPS[g]]
    if engine in ENGINES and 'core' in GROUPS[engine] and not any(n in GROUPS[engine].values() for n in hits):
        if set(topics) & {'movement','scripting','physics','rendering','input','scenes'}:
            hits.insert(0, GROUPS[engine]['core'])
    return list(dict.fromkeys(hits))[:3]


def resolve_docs(base, names):
    docs = {}
    for provider, (_, key) in PROVIDERS.items():
        value = base if provider == "base" else os.getenv(key)
        if value:
            docs.update(verified(Path(value), names, provider))
    return docs


def main(mode):
    ap = argparse.ArgumentParser()
    ap.add_argument('project', type=Path, nargs='?', default=Path.cwd())
    ap.add_argument('--external', type=Path, default=os.getenv('GAMEDEV_SKILLS_ROOT'))
    ap.add_argument('--engine', choices=ENGINES)
    ap.add_argument('--task', nargs='+', choices=sorted(set().union(*GROUPS.values())))
    args = ap.parse_args()
    if mode == 'check':
        docs = resolve_docs(args.external, CATALOG)
        print(json.dumps(dict(pin=PIN, pins={k:v[0] for k,v in PROVIDERS.items()},
                              verified=len(docs), total=len(CATALOG),
                              unavailable=sorted(set(CATALOG)-set(docs)))))
        return
    if not args.project.is_dir():
        ap.error('Choose an existing game root.')
    evidence = detect(args.project)
    engine = args.engine or (next(iter(evidence)) if len(evidence)==1 else None)
    result = dict(engine=engine, evidence=evidence)
    if mode == 'resolve':
        if not args.task:
            ap.error('Supply --task with one or more topic IDs.')
        names = candidates(engine,args.task)
        docs = resolve_docs(args.external,names)
        result.update(local=str(ROOT/'references/routing/task-routing.md'), candidates=names,
                      verified=docs, unavailable=[n for n in names if n not in docs])
    print(json.dumps(result,indent=2))
