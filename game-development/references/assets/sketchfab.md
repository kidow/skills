# Sketchfab models for games

## Search and compare

Automatically search the [public downloadable catalog](https://sketchfab.com/3d-models?features=downloadable) alongside the [direct production route](../3d-art/index.md) whenever a new 3D asset is needed. Start from the approved silhouette, camera distance, platform budget and intended interaction. Try descriptive variants such as low-poly timber inn modular, then narrow by license, animation and geometry. Use generic terms for confidential projects. Record the date, query and findings. If access fails, report the gap and continue independent modeling work.

Compare credible options with direct creation in the same camera and lighting where possible. Separate listing claims from measured results. Compare style, topology, detail at gameplay size, materials, rig suitability, permissions and total hours including cleanup, animation, optimization, attribution and maintenance. Recommend a route and explain the tradeoff. A fast download can still cost more than modeling a simple prop.

Keep worthwhile candidates only in docs/game/asset-candidates.json. Use name, reason, provider (Sketchfab), canonical HTTPS model url, uid, author, license, checked, comparison and effort as available. Keep the full model-page URL without query parameters. Store the 32-character hexadecimal UID from its suffix. Candidate records are optional and do not enter release checks or credits.

## Decide before downloading

1. Open the exact listing and verify that the creator offers a download. Check the author, intended commercial use, modification, distribution and all bundled components against the [license review](license-review.md). A viewer, screenshot or free price does not prove permission. Do not extract a viewer mesh. Treat a [Fab listing](https://www.fab.com/) as a separate acquisition with its own terms.
2. Prefer original work and verified CC0. For new CC0 assets within the approved style and method, proceed if all rights are clear. Confirm before replacing existing work, changing the production method, paying, accepting new obligations or using non-CC0 content. Resolve questions individually. Do not proceed on unclear rights, ripped assets, unauthorized fan work, recognizable likenesses or brands without clearance. Check textures, scans, rigs and animation separately.
3. Review [Creative Commons conditions](https://creativecommons.org/share-your-work/cclicenses/). For commercial games reject NC. Do not distribute an adaptation under ND. Check SA obligations for distributed adaptations, store restrictions and the actual license version. Keep author, title, source, license link, changes and required notices together. Follow [private storage and credits](distribution.md).
4. Only after preflight passes, use an existing authenticated session and the official site download or an already authorized [Download API](https://sketchfab.com/developers/download-api) client. Ask before connecting a new account. If unavailable, retain the public candidate and continue independent work. Never request credentials in chat, write tokens into a project, or automate acceptance of terms.
5. For API use follow the [integration rules](https://sketchfab.com/developers/download-api/guidelines) and [download procedure](https://sketchfab.com/developers/download-api/downloading-models). Request GET /v3/models/{uid}/download with the authorized client. Select an available GLB, glTF archive or USDZ response. Use temporary links in memory only. Never forward account credentials to file hosts. Preserve creator and Sketchfab attribution and source links. Do not assume an original Blender or FBX file is available. No downloads occur during dashboard generation.

## Import and verify

Stage the original outside game runtime folders. Check archive paths, file types and size before extraction. Disable embedded scripts and external resource loads. Reconcile the actual archive and notices with the listing. Quarantine mismatches. Preserve the original, work on a separate Blender copy and separate editable files from engine exports.

Check scale, axes, pivot, silhouette, mesh density, UVs, normals, texture channels, missing files, draw calls, collisions and LOD transitions. For animated models inspect bind pose, weights, root motion and clip playback. Compare with an approved neighbor under gameplay lighting. Measure the target build and [verify in engine](../3d-art/validation.md). Use a lightweight local OBJ preview and permitted render clips in Asset Library. A viewer render cannot replace the engine run.

## Adopted record

Extend the [standard provenance object](sourcing.md) inside docs/game/asset-library.json with the following fields. Replace all illustrative values. Use the actual canonical model page ending in the matching UID. Keep original, notice, credit, approval when applicable, permissions and all other standard fields.

```json
{
  "provider": "Sketchfab",
  "url": "https://sketchfab.com/3d-models/example-prop-0123456789abcdef0123456789abcdef",
  "uid": "0123456789abcdef0123456789abcdef",
  "acquisition": "website",
  "format": "GLB",
  "comparison": "Roof silhouette matches the approved street. Direct modeling gives cleaner beams.",
  "effort": "Two hours for texture cleanup and collision vs six hours to build",
  "rights_review": "Creator confirmed original geometry and textures in the saved notice",
  "rights_cleared": true,
  "engine_review": "Village build 12, collision and LOD verified at gameplay distance",
  "engine_passed": true,
  "engine_evidence": "reviews/village/prop-12.png"
}
```

Use website or api for acquisition. Record CC0-1.0 or a verified commercial CC-BY version ID such as CC-BY-4.0 or CC-BY-SA-4.0. Resolve mixed grants before import. Remove the adopted shortlist entry, register the derivative with review-sync, refresh and verify the shipped credit against the local draft. One checklist row per output combines provenance and runtime findings. Changes to the record or linked evidence reopen review. Automated checks verify recorded fields and file changes. The reviewer must establish ownership, permissions and actual engine behavior.
