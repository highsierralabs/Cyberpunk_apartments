---
id: T05-integration
title: Photography and edit
status: done
depends_on: [T01, T02, T03, T04]
owns: [production/**, delivery/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T05 — Photography and edit

## 1. Purpose

Deliver one editable scene, a curated 4K series and the finished film from the same photography.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the assembled scene and media outputs. Wait for T01, T02, T03, T04 before starting.

## 3. Scope

Write only production/**, delivery/**, this plan and task scratch. Work in `.scratch/T05/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Consume the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Request changes through T00. Do not duplicate shared definitions.

## 5. Plan of work

**M1.** Assemble the scene. Inspect scale, intersections, light balance and depth across ten candidate cameras. Keep the strongest distinct views. Set the hero as the opening camera of the saved file.

**M2.** Render the selection, build the timed edit with sound and inspect final decoded frames. Check a separate copy and record planted faults before review. Supply a clean production copy for the stranger test.

## 6. Validation and acceptance

Run `node scripts/gcg-evidence.mjs run task-T05` and require a passing receipt. Open the blend in a factory session, inspect the contact sheet and full-size details. Check the actual media through the release command and compare the final frame with the hero.

Record visual evidence and any uncertainty in what was inspected. Do not infer artistic quality from successful execution.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Defined scope for approval.
- [x] 2026-12-16 Reconciled isolated views with the combined seam test. Use quadratic mist and two glow radii. A temporary card sequence exercised the complete dissolve and hold cadence before final photography.
- [x] 2026-12-16 M1. Ten 1280 px proofs in 28.8 s. A second pass recentered the shop and stair, protected the barista’s hair and cup, moved the balcony camera past the leaf cluster and raised the hero view to clear the YUZU lettering. Selected all ten. Full-size validation follows.
- [x] 2026-12-16 M2. Blender rendered ten 4K frames in 202.25 s. FFmpeg produced a 90-second 2160-frame film and matching 48 kHz stereo track. Task receipt 002022929Z and release 002023377Z passed. Reviewed the stills together and at detail level, nine sets of dissolve samples, zoom and hold. Separate intact copy passed, then checked the faults below.

- [x] 2026-12-16 Review batch. Reframe the start of the closing crop below the koi and guard scene writes. Recut and verify timing and sound.

- [x] 2026-12-16 Recut with the original 4K source. The initial crop now shows the umbrella, counter, KOI COFFEE and bottom of the stair. Verified the transitions and crop visually, plus delivery receipt 004530210Z. The partial command was rejected by both entry points. Selected --preview 3 still wrote to scratch. Review did not change camera poses or the 3D set.

## 9. Surprises and discoveries

The low left view saw the smaller ad through a rail. A longer, more frontal view separated the two. Use the 3D camera and true wet-surface reflections.

## 10. Decision log

2026-12-15 — Choose camera positions after assembly so sightlines decide which shots survive.

2026-12-16 — The closing crop uses subpixel cubic perspective sampling before downscaling to avoid single-pixel judder. Horizontal and vertical handles keep eight-second cut spacing.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

The editable file reopened with 2403 objects, 44 top-level collections, ten cameras and no external paths. The active view is 10-Hero. No listening or hardware playback claim. The rooftop is the darkest shot. A separate tester received a copy with no code.

| Output | Planted fault on an isolated copy | Result | Limit |
|---|---|---|---|
| R1 | Switch the saved active camera to Barista | Scene and hash inventory rejected | Inspection carries geometry and visual integrity |
| R4 | Duplicate the stair over the landing | Gallery rejected, edit rejected wrong shot | Near-duplicates require looking |
| R5 | Freeze the movie after frame 1759, preserving duration | After restoring gallery the edit rejected hold sample 160 | Transition quality inspected manually |
| R6 | Silence the soundtrack while retaining stereo | Audio rejected zero RMS and peak | Sound identity requires source inspection |
