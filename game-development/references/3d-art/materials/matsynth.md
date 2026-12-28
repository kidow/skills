# Matsynth production notes

[Upstream](https://github.com/xirtus/Matsynth) · [reviewed source tree](https://github.com/xirtus/Matsynth/tree/5a34614fb7f1a9ef6c55a04848bae5c9c2a77e18) · [license](https://github.com/xirtus/Matsynth/blob/5a34614fb7f1a9ef6c55a04848bae5c9c2a77e18/LICENSE)

Matsynth synthesizes surfaces from procedural models. Use it for a reproducible variation study. It does not author the building, unwrap the final mesh or guarantee an engine import.

## Setup and first patch

1. Locate an existing reviewed installation, project tool directory or pinned Rust checkout. Check the revision and Cargo manifest. The reviewed revision targets Rust 1.95. Basic generation uses the CPU. Leave optional GPU features disabled for the first experiment. Review build scripts and dependencies before execution. Preserve the project's lockfile. Apply the project's installation, network and cost policy.
2. Use a fresh, private output directory. With a compatible checkout, try `cargo run --locked --release -- list` and `cargo run --locked --release -- gen --out study-07 --size 1024 --seed 7 --mats mud_leaves`. For a preset use `cargo run --locked --release -- preset pine_bark --size 2048 --out study-pine`. For a prebuilt CLI replace the cargo prefix through the separator with `matsynth`. Check the pinned CLI help before assuming flags apply across subcommands.
3. Verify the four outputs. Map diff to base, nor_gl to tangent normal, rough to roughness and disp to normalized height. Upstream names may resemble scan filenames. Use distinct directories and identify generated outputs explicitly. Never overwrite a reference scan. Start small, then render at the resolution established by projected detail.
4. Keep the exact revision, module or preset, seed when supported, parameter overrides, footprint in metres, resolution, output paths and reproduction command. Save a local driver as the source for customized recipes. Retain generated images and record generation separately from compilation, shader startup and scene rendering.

## Selecting the interface

| Surface | Route at the reviewed revision | Check |
| --- | --- | --- |
| Weathered boards | Sample solid::look with Matter::Oak. Set half dimensions, face normal, grain along local X, seed and wear per board. | Keep wear below the point where it hides grain. Align cut ends. |
| Block wall or worn brick | Use masonry::grow with an ashlar template. Tune courses, bond, aspect, corner, joints and chip. | Verify both stone and mortar are visible. Check vertical joints on adjoining modules. |
| Mud with leaves | Use grow with mud_leaves or the CLI. | Place at believable size, view repeated ground while moving. |
| Windblown snow | Sample snow::look in its Y-up frame using powder, wind and broken parameters. | Keep the silhouette smooth. Use a separate coverage mask. |
| Leather | Use hide::hide with old leather and sample hide::skin. Apply tone to the linear dye color. | Compare roughness and grain at actual sign or prop size. |

The last table includes library recipes. Do not invent CLI preset names for them. For sampled surfaces construct a Material with linear color, roughness, height in metres and matching size_m, then write the maps. Verify seams for custom coordinates. For mesh-wide experimental baking check the supplied OBJ, UVs and normal space separately.

## Failure checks from a building study

At the reviewed revision, a zero masonry corner could yield almost uniform mortar. Compare the albedo range, height, lit surface and joint layout. In the distance calculation, a zero corner can cap interior edge distance at zero. As a starting experiment for the ashlar and staggered brick examples, try corner values 21 and 17 respectively with joint half-width 5 in the generator's 1K texel units. Reassess at the real scale. These values are not a global preset. Avoid new joints across individually modeled arch stones. Sample a single block for each. Reduce displacement and normal strength separately when snow looks sharp.

## Rights

Record the input scans and terms, generator revision, generated assets, project changes and intended distribution. Distinguish local tooling, exported maps and shipping Rust or shader code. Do not label outputs CC0 solely from a scan or infer permission to port shader code. Review [MPL terms](https://www.mozilla.org/en-US/MPL/2.0/FAQ/), any source availability and notice duties and [distribution rules](../../assets/distribution.md). Obtain the existing external code approval before adoption. If output rights remain unclear keep the study private and use a cleared alternative.
