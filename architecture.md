# Night Shift at Koi House

A short architectural film follows a rainlit street up to the homes above an all-night café. One editable 3D set supplies every image.

Status: approved by the operator, 2026-12-15, tag cyberpunk-apartments-design-1

[O] observed here or specified by the operator. [W] linked source. [I] proposed or inferred. Design choices below are proposals unless marked otherwise.

## 1. Overview

### What the user gets

- **Koi House** in an editable Blender file with named collections, packed textures, cameras and lighting.
- **A gallery** of individual widescreen 4K PNGs, including the full corner hero.
- **A film** with synchronized stereo location sound, ready to play offline.

| Id | Requirement |
|---|---|
| R1 | Open and edit one original Blender apartment building. From the hero view, large panes on the left reveal a cozy café. Teal stairs on the right lead to closed apartment doors. |
| R2 | Show a dense, brooding rainy night with visible pixel textures, low-poly terrain, wet reflections, neon and multiple holographic advertisements including the giant pink koi above the sign. |
| R3 | Include a few stylized patrons, a working barista and a passing umbrella silhouette. The building stays the subject. |
| R4 | Deliver at least seven distinct 3840 × 2160 stills including a hero. Aim for ten while every view adds something. |
| R5 | Build the 1920 × 1080, 24 fps MP4 from those stills with eight seconds per shot, dissolves, and a closing eight-second zoom out to the full hero followed by ten seconds held still. |
| R6 | Mix publicly available light rain, café conversation and street traffic into the film, with traceable credits. |

### Proposed shot order

Start low across the gutter with the umbrella reflected in it. Come up to the window seats, move behind the espresso bar, then look back out through the rain. Cut to the koi from below, follow the stair rail up to the door numbers, look across a lived-in balcony, and see the roof against the surrounding towers. End on a detail beneath the koi and pull out to the entire corner. Each angle has a separate subject or spatial relationship. Drop redundant frames before committing the cut.

### Boundaries

No walk-through, interactive game, accessible apartment interiors, simulated character animation, score, added dialogue, paid rendering, third-party visual packs, operator data or public distribution. Create the visual work from scratch. Do not open, search or borrow from neighboring projects. The requested governance kit and workflow tools are the only workspace inputs. Test locally on Windows. Other players, displays, devices and individual judgments of mood and sound balance remain unverified.

## 2. Stack and feasibility

| Piece | Observed version [O] | Reason |
|---|---|---|
| Blender with bundled Python | 5.2.2 LTS d13f752e3b9c, Python 3.13.13 | Editable modeling, local Cycles lighting and GPU rendering |
| FFmpeg and ffprobe | 9.0.2 full build | Still-image transitions, sound mixing, H.264/AAC, independent media readback |
| Node and npm | 24.14.1 and 11.11.0 | Local orchestration and supplied checkers, zero npm dependencies |
| Evidence runner | gcg-evidence 0.4.0 | Observe-mode receipts separate from artistic inspection |

[O] Installed tool pins are in toolchain.lock.json. `npm install --ignore-scripts --offline --no-fund --no-audit` reported up to date. No new software installed.

### Feasibility trials, before implementation

[O] `blender -b --factory-startup --python-exit-code 1 -P .scratch/optics.py` on an unsaved test scene printed `DEVICE NVIDIA GeForce RTX 4070 SUPER True`, CPU False and `SWATCH OK 640 360`. A 12-sample test of three emissive blocks over roughness 0.18 showed separate amber, cyan and pink reflections. The corrected run saved in project scratch at 00:03.031. This tests the lighting path, not final render time. Use absolute paths derived from the script. The first trial resolved an unsaved relative path at drive root, corrected and cleaned up as I-01.

[O] The media trial used two copies of that swatch plus three decoded field recordings. Reproduction from project root with the scratch files present (PowerShell, FFmpeg on PATH) follows.

```powershell
ffmpeg -hide_banner -loglevel error -y -loop 1 -framerate 24 -i .scratch/optics.png -loop 1 -framerate 24 -i .scratch/optics.png -i .scratch/Cafe_ambiance.ogg -i .scratch/Light_Rain_Distant_Thunder_July_5th_2016.wav -i .scratch/traffic.ogg -filter_complex "[0:v]scale=1920:1080,format=yuv444p[a];[1:v]zoompan=z='max(1,1.4-on/60)':d=24:s=1920x1080:fps=24,format=yuv444p[b];[a][b]xfade=transition=fade:offset=0.5:duration=0.5,format=yuv420p[v];[2:a][3:a][4:a]amix=inputs=3[m]" -map "[v]" -map "[m]" -t 1.5 -c:v libx264 -preset veryfast -c:a aac -ar 48000 -ac 2 .scratch/proof.mp4
ffprobe -v error -show_entries stream=codec_name,channels,sample_rate,width,height,nb_frames,duration,r_frame_rate -of csv=p=0 .scratch/proof.mp4
```

[O] Output was `h264,1920,1080,24/1,1.500000,36` and `aac,48000,2,0/0,1.500000,72`. This establishes the encode path only. The final motion, sound and photography require separate inspection.

[W] Candidate recordings checked on Wikimedia Commons on 2026-12-15 are [Marble Toast’s café](https://commons.wikimedia.org/wiki/File:Cafe_ambiance.ogg) and [kvgarlic’s rain](https://commons.wikimedia.org/wiki/File:Light_Rain_Distant_Thunder_July_5th_2016.wav), both CC0, and [cori’s traffic](https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise1.ogg), public domain. [O] Originals decoded at 1200, 110 and 267 seconds respectively. Select portions without prominent thunder, birds or intelligible foreground speech. [W] See the [FFmpeg filters manual](https://ffmpeg.org/ffmpeg-filters.html) for zoompan and xfade.

## 3. System design

[I] Build one corner in real units. From the road, positive X runs right, Z up and positive Y into the building. The façade frames a double-height amber opening and an asymmetrical external stair. Recessed apartments stack above. Use a clear roof silhouette, dark negative space behind the koi and a secondary cool skyline. Emissive accents need nearby surfaces to catch light. Keep shadow texture visible. Avoid a uniform grid of luminous squares.

T00 supplies a geometry and material kit, shared dimensions and shot data. Separate scene modules import only the kit and contracts. The sound module reads the same cut list. Production assembles these into named collections, lights, sets cameras, packs resources, saves a portable scene and exports stills. FFmpeg reads the stills and mixed stems, with no network dependency at playback. Final checks consume actual deliverables. The release page points to those files directly.

## 4. Contracts

[I] Freeze at T00. `contracts/layout.json` defines axes, units, café shell opening, stair landings, terrain contacts, sign anchor, clearances and light zones. `kit/` supplies construction helpers, seeded palette, pixel maps with nearest sampling, material and collection conventions. Each scene module exports a build function for the supplied context. `contracts/shots.json` carries ordered IDs, subject, hero flag, frame rate, frames, transitions and sound cues. Selection can be shortened without changing the format. `contracts/delivery.json` names the scene, PNGs, MP4 and stream specs. Request shared changes through T00.

## 5. Quality and budgets

[I] Keep crisp polygon silhouettes, localized pixel wear and small pools of warmth. Favor perspective and light separation over bloom. Inspect at thumbnail and native size. Keep the hero readable even with the sound muted. Try a one-second dissolve straddling each boundary using extra still handles. At 24 fps, shot centers are spaced 192 frames apart. End the smooth optical crop at full hero with 240 additional static frames. For N shots use 192N + 240 frames. Aim for a restrained stereo mix with peak headroom. Keep individual git objects below 95 MiB with packed procedural materials and efficient still-frame compression.

Full-mode budgets per skill. At most three cases per requirement plus specific repairs, ten minutes per gate, one planted fault per output path up to twelve, checks-only work at most half the product work. Give long checks deadlines. Budget 45–90 minutes of solo polish under the skill’s exhaustion rule. No overall time ceiling.

## 6. Verification

All commands here are planned [I] except the ownership check. The Windows release candidate is the subject. Evidence mode observes only. Review and manual inspection remain separate.

| Id | Procedure and rejection criterion | Evidence |
|---|---|---|
| R1 | Reopen the shipped blend with factory defaults and inspect editable collections, linked resources and active hero. Reject broken assets, blocked stairs or opaque café panes. | Blender file case via release runner plus direct image inspection |
| R2 | Inspect the hero, street, stair and sign in a contact sheet, then in native crops. Reject unreadable lighting, missing secondary ad, smooth generic surfaces or a koi lost against the skyline. | Manual inspection by orchestrator and fresh tester, no receipt |
| R3 | Inspect occupants at window and counter scale, umbrella silhouette across the street and their sightlines. Reject floating bodies, intersections and absent roles. | Manual inspection, no receipt |
| R4 | Decode every shipped still, verify count, size and hero presence. Compare compositions side by side and reject near duplicates. | File cases on gallery plus manual selection |
| R5 | Check decoded MP4 stream, frame count and cut cadence. Inspect transition samples and closing crop progression. Compare start, middle and end of the hold to the hero allowing for compression. | Media cases on MP4 and stills plus visual inspection |
| R6 | Check original credits, stems, mix and decoded audio presence, duration and peaks. Cross-check indoor and outdoor cues. | Media cases on track and source excerpts, manual provenance check |

A decoder cannot establish pleasing sound or speech intelligibility. Report whether actual listening was possible. No claim of calibrated reproduction, human listening or independent artistic endorsement. The fresh tester uses a separate production copy. Before review demonstrate failures on isolated copies for scene portability, gallery, edit and audio, recording residual manual gaps.

Gate via `node scripts/gcg-evidence.mjs run gate` wraps `node scripts/gate.mjs`, including `node scripts/plans-check.mjs --unowned`, frozen interface checks and built task checks. Each plan uses a registered task check. Outside the gate, `node scripts/gcg-evidence.mjs run release` checks the final files through Blender and FFmpeg. Keep the assessment and cited receipts. Finish with gate and release on committed bytes.

## 7. What is agreed

**Publication amendment.** On 2026-12-16 the operator authorized public GitHub distribution under the MIT License. This supersedes the private release and licensing limits of the original build. Source recordings retain their existing terms.

Approved by the operator on 2026-12-15 (tag `cyberpunk-apartments-design-1`). Only the operator can change these rows. Log other decisions in §9.

| Id | Agreed | Where |
|---|---|---|
| A1 | One editable Blender corner with a warm glass-front café on the left, teal stairs to closed apartments on the right, and a giant pink holographic koi. | §1 |
| A2 | R1–R6 cover the pixel textures, low-poly terrain, neon ads, people, stills, edit and public audio. | §1 |
| A3 | Deliver 7–10 distinct 4K stills and a 1080p24 MP4. Use eight-second shots with dissolves, ending in an eight-second zoom out to a ten-second hero hold. | §1 |
| A4 | Use Blender Python for one 3D scene and FFmpeg for the stills-based film. No game, apartment interiors, paid services or neighboring project material. | §1–3 |
| A5 | Use local commits, annotated tags and private GitHub milestone pushes only. | Kickoff |
| A6 | Full mode with parallel Codex workers, fresh testing, observe-mode evidence and no time ceiling. | §5–8 |
| A7 | Anthropic Claude Code `claude-opus-5-5` receives selected design, source, contracts, checks and previews. Count one review, one confirmation if changed and one blocker-only reserve. | Kickoff |

## 8. Task decomposition

| Task | Plan | Owned paths plus plan | Needs |
|---|---|---|---|
| T00 | [Scene kit and verification](plans/T00-foundation.md) | package.json, package-lock.json, toolchain.lock.json, scripts/**, contracts/**, kit/** | None |
| T01 | [Apartment block and stairs](plans/T01-residences.md) | scene/residences/** | T00 |
| T02 | [Coffee shop and people](plans/T02-cafe.md) | scene/cafe/** | T00 |
| T03 | [Koi, signs and rain district](plans/T03-street.md) | scene/street/** | T00 |
| T04 | [Field recording mix](plans/T04-sound.md) | sound/** | T00 |
| T05 | [Photography and edit](plans/T05-integration.md) | production/**, delivery/** | T01, T02, T03, T04 |
| T06 | [Final art direction](plans/T06-polish.md) | Plan only, exclusive polish window | T05 |
| T07 | [Showcase and release](plans/T07-release.md) | README.md, docs/BUILD.md, docs/screenshots/**, THIRD_PARTY.md | T06 |

T00 alone, then T01–T04 in bounded waves with disjoint paths, then T05, fresh testing, T06 alone, product review and any required confirmation, then T07 and RUN closeout. Only the orchestrator commits. The index gives RUN ownership.

## 9. Decision log

| Id | Decision | Reason |
|---|---|---|
| D-01 | Cycles on local OptiX over a raster-only approach | The swatch produced colored reflections directly on the paving. |
| D-02 | Render one larger still per view, then edit offline | The requested closing zoom can use the native 4K detail at 1080p. No frame-by-frame 3D simulation is needed. |
| D-03 | Dissolve across shot boundaries with still handles | Overlapping trimmed eight-second inputs would silently shorten the cadence. |
| D-04 | Original hand-built signs and pixel materials | Gives control over legibility and keeps other projects out of the asset chain. |
| D-05 | Local headless Blender with factory startup | Avoid opening the operator’s current work or relying on installed scene libraries. |

## 10. Open risks

| Risk | Mitigation |
|---|---|
| Dense signs overpower the building | Reserve strongest contrast for café, stair and koi. Inspect thumbnail first. |
| Hologram transparency or reflection noise | Test scaled frames early. Use sparse luminous geometry and controlled bounce light. |
| Glare covers café faces | Change grazing angle, mullions and interior contrast before adding samples. |
| Stair geometry and sidewalk slope disagree | Freeze landing and contact coordinates, check in profile and at eye height. |
| Recordings include distracting transients | Choose different excerpts from the long recordings, document edits and check the mix. |
| File size or local paths block delivery | Inspect packed resources, use project-relative output paths and check sizes before committing. |
