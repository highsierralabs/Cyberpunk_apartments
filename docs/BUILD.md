# Night Shift at Koi House — build and verification

The [showcase](../README.md) links straight to the film, stills and editable model. See the [design](../architecture.md), [working guide](../AGENTS.md), [plans](../plans/README.md) and [production log](RUN_LOG.md) for the scope and history.

## How it was built

The corner uses metres, with the storefront facing negative Y. The café, apartment block and district share [layout dimensions](../contracts/layout.json). A single scene holds 2,533 objects in 46 top-level collections, with 53 lights, 224 materials and ten named cameras. Faceted geometry and nearest-filtered pixel patterns carry the small detail. A mist pass separates the skyline. Two widths of glow soften the lights while preserving the thin koi fins.

The local Windows build used Blender 5.2.2 LTS with Python 3.13.13, Cycles and OptiX on a GeForce RTX 4070 SUPER. Node 24.14.1 coordinates the jobs. FFmpeg and ffprobe 9.0.2 handle editing and readback. These are build tools. A video player alone is sufficient to watch the MP4.

Run from the repository root in PowerShell. FFmpeg and ffprobe must be on PATH. Set `BLENDER` to the executable if it differs from the [launcher default](../scripts/build.mjs). Rebuild in a separate checkout to preserve edits. The full command replaces the delivered scene, stills, movie and hash index.

```powershell
git config core.hooksPath .githooks
npm install --ignore-scripts --offline --no-fund --no-audit
node sound/mix.mjs
node scripts/build.mjs production --preview 3 10
node scripts/build.mjs production
node scripts/gcg-evidence.mjs run gate
node scripts/gcg-evidence.mjs run release
node scripts/gcg-evidence.mjs status
```

npm 11.11.0 has no dependencies to fetch. Mixing takes seconds using [the prepared recordings](../THIRD_PARTY.md). Previews at 1280 × 720 take around ten seconds for two views after startup. The final ten Cycles renders at up to 48 samples per pixel took 215 seconds here, plus about half a minute for the edit. To recut existing stills and master, run `node production/edit.mjs`. The `delivery/` folder includes a [SHA-256 inventory](../delivery/index.json) for the twelve media files. The hashes describe this export. Rebuilding on a different device can produce different bytes.

The [shot list](../contracts/shots.json) sets the order and sound cues. Nine one-second dissolves use half a second of extra still on either side of each eight-second cut. The last shot zooms from a crop across the café and stair foot spanning 52.8% of the image width to the whole hero between 72 and 80 seconds. The next 240 frames hold that composition. The 48 kHz stereo mix follows the camera with 2.8-second changes in gain and filtering. The ambient recordings continue across cuts.

## What was checked, and what was not

**Source gate.** `node scripts/gcg-evidence.mjs run gate` takes about 12 seconds. It checks ownership and dependencies of eight plans, checks the frozen files, runs the fixture and timing assertions, builds the three 3D modules in isolation and decodes the four FLACs. Then it checks all twelve delivery paths and sizes against the 95 MiB target and resolves local links in the showcase and build notes. Process success alone cannot establish visual quality.

**Delivery.** The separate release command takes about 14 seconds. Its five cases read the actual files.

| Case | Evidence and scope |
|---|---|
| Inventory | Compared each of the twelve files to the exported hashes. |
| Scene | Opened the saved blend in factory Blender and checked cameras, collections, meshes, active hero and resources. Separate inspection returned ten named cameras, a 3840 × 2160 render and an empty external file list. |
| Gallery | Decoded ten 3840 × 2160 PNGs. Compared 96 × 54 samples pairwise for potential duplicates, then inspected the compositions side by side. |
| Edit | ffprobe reported 2,160 H.264 frames, 1920 × 1080, 24 fps and 90 seconds. Compared decoded half-second samples at shot centres, early in the last move and throughout the hold. Separately examined frames on both sides and at the midpoint of each dissolve, plus the widening crop and final frame. |
| Sound | Decoded 90 seconds of 48 kHz stereo AAC and checked sample energy and peak. FFmpeg ebur128 reported −22.7 LUFS integrated and −2.3 dBFS true peak. [The sound plan](../plans/T04-sound.md) records the comparison with the café muted. |

**Deliberate faults.** Four isolated changes to a first-cut copy were caught. Switching the active camera failed scene validation. Duplicating the stair image over the landing failed the gallery comparison. Freezing the zoom early failed the hold comparison. Replacing the audio with silence failed the energy check. Inventory also caught altered bytes. The gallery count, every possible broken link and every kind of misplaced cut were not individually fault-tested.

**Visual inspection.** The production checks included thumbnail sheets at 320–480 pixels per view, 1280-pixel camera proofs and native-resolution crops. Compared the signs, finger positions, window seats, door numbers, terrain and roof in context. The dark figure in the opening and the cut-off tail in the stair view are deliberate. The opposite camera looks out past the same umbrella.

**Independent testing.** A fresh Codex tester saw an isolated delivery copy, reopened the scene and rendered all ten views at reduced resolution. The following art pass separated the tanks from the skyline, varied the opposite station, refined hand poses and lit the slopes. The final gallery and film were rebuilt and checked after those changes.

**Review.** Claude Code reported `claude-opus-5-5` on both invocations. The first read selected code, contracts, design, the ten JPEGs and cut samples, with no previous feedback. It reported seven points. The full camera had moved from the layout reference for framing, and the opening of the pullback could better distinguish itself from the fish portrait. Shifted that crop lower. Fixed the incomplete interface check, the risk of writing partial production results and the loose file size check. The focused second round confirmed all four changes with no adjacent regression reported. No reserve used. Claude did not run the project, read the binaries or hear the audio.

The other points concern the scope of the checks, manual recording credits and the absence of a distinct umbrella reflection. The gutter shows neon and ripples. The camera sees the walker directly. Human judgments about shot variety, motion quality and acoustic perspective cannot be inferred from the sampling checks. The sources and filters are documented separately and are not fetched by the gate.

**Repair trials.** A scratch layout edit and a 96 MiB substitute PNG passed the old tests and failed the revised ones. Both entry points rejected partial production writes. A single-view preview completed. The post-review recut passed all five delivery checks and the nine transitions were inspected again.

## Known limits

- The film uses stills. Its rain, holograms and people stay in pose. Movement is confined to the edit. The Blender file opens on the full hero in a material-coloured solid view. Render with F12 for the glow and reflections.
- The closed apartment doors, distant skyline and thin hillside strips are scenery for the selected views. There are no walkable apartment interiors.
- The soundtrack was examined through source records, spectra, level readings and decoded comparisons. Listening, whether individual words or distant sounds stand out, and personal preferences about balance remain open.
- Tested on the local Windows machine. Hardware playback, phones, other Blender versions, other GPUs and colour on other displays remain unverified.
- Only complete production builds write the delivery via the launcher. Selected shots require `--preview`. The gate checks a digest of the six LF files in fixed order. It has no markers between files and cannot distinguish a transfer of identical bytes across a file boundary. Changing checkout line endings can fail the check.
- The evidence runner operates in observe mode. Its receipts cover the registered file and process checks. Read [the run log](RUN_LOG.md) for what was judged visually.

## Build cost

Figures through **2026-12-16 00:49:41 UTC**. These exclude the remaining documentation, checks, evidence preservation, tagging and push completion.

| Measure | Recorded |
|---|---|
| Start | 2026-12-15 23:30:41 UTC |
| Elapsed | 79 minutes |
| Active | 68 minutes 20 seconds, no ceiling |
| Operator | Four opening answers during background research. Design approval after a 640-second idle interval. No change requests. |
| Models | gpt-6.3-astra coordinated, built and tested. Claude Code reported claude-opus-5-5 for discovery and confirmation. |
| Codex responses | 444 |
| Output | 177,237 tokens |
| Input | 716,778 uncached and 47,093,475 cached tokens |
| Metered cost | Not metered |
| Coverage | Main session and four linked Codex workers. The weekly account meter moved from 3% to 6% with the same reset. |

**By stage** from the run log. Times are approximate, with parallel work counted once.

| Stage | Active minutes | Work |
|---|---:|---|
| Opening and design | 8.0 | Probes, approval and governance |
| Foundation | 4.2 | Shared scene kit and isolated checks |
| Parallel work | 20.6 | Three scene modules, recordings and integration trials |
| Integration | 6.4 | Photography, editing and initial media checks |
| Separate tester | 4.4 | Production copy and overlapping fault trials |
| Polish | 14.9 | Two visual passes and full rerenders, ended on visual exhaustion |
| Review and repairs | 8.2 | Discovery, one repair batch and confirmation |
| Release | 1.5 | Showcase and checks through cutoff |

**By agent** from the go-codex-go build cost reader, with roles in dispatch order.

| Agent | Model | API responses | Uncached input | Cached input | Output | Of which reasoning | First to last response |
|---|---|---:|---:|---:|---:|---:|---:|
| Orchestrator | gpt-6.3-astra | 256 | 394,168 | 34,336,890 | 78,050 | 6,412 | 79 min |
| Residences | gpt-6.3-astra | 49 | 103,898 | 3,414,624 | 30,504 | 3,346 | 15 min |
| Café | gpt-6.3-astra | 57 | 103,092 | 4,432,524 | 36,656 | 5,940 | 19 min |
| Street | gpt-6.3-astra | 62 | 76,408 | 4,048,851 | 27,844 | 4,283 | 14 min |
| Tester | gpt-6.3-astra | 20 | 39,212 | 860,586 | 4,183 | 442 | 4 min |
| **All agents** | gpt-6.3-astra | 444 | 716,778 | 47,093,475 | 177,237 | 20,423 | |

Cached and uncached inputs together make up input. Output includes reasoning. First-to-last spans include tool time and overlap. The weekly meter covers the whole account and can reflect unrelated activity. Neither token counts nor the account meter measure dollars. Claude allowance, GPU and other machine work are outside these token figures.
