---
id: T06-polish
title: Final art direction
status: done
depends_on: [T05]
owns: []
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T06 — Final art direction

## 1. Purpose

Resolve the weakest images and distracting transitions before product review.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the frozen production interfaces. Wait for T05 before starting.

## 3. Scope

Own only this plan. During exclusive polish adjust composition, lights, material settings, motion and presentation under the orchestrator’s control. Record each affected owner and rebuild derived files. Work in `.scratch/T06/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Consume the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Request changes through T00. Do not duplicate shared definitions.

## 5. Plan of work

**M1.** Maintain a list from the first previews, adding the tester’s findings. Compare the weakest shot first, then the opening minute, then the ending. Keep before and after images at large and thumbnail sizes.

**M2.** Work alone for the skill’s 45–90 minute polish window. Revisit remaining actionable items until the floor or documented visual exhaustion. Rebuild affected outputs and rerun checks.

## 6. Validation and acceptance

Run `node scripts/gcg-evidence.mjs run task-T06` and require a passing receipt. Log each decision with its visual evidence. Explain anything left by constraint, two failed repairs or taste. No other task runs concurrently and no thresholds change.

Record visual evidence and any uncertainty in what was inspected. Do not infer artistic quality from successful execution.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Defined scope for approval.
- [x] 2026-12-15 Opened list from isolated preview renders. T01 preview0 clips roof at its top, preview1 crosses lower door numbers with a handrail. Preserve the rooftop silhouette and move the landing lens upstairs. T03 signs1 cuts leftmost bubbles. Keep all whiskers and emitter rings in the full koi view. Check the pale fin lines for lost detail after bloom. T00 fixture shows strong pixel noise on large surfaces. Check legibility at viewing distance.
- [x] 2026-12-16 Review the dark rooftop and lack of depth lighting on the roof tanks, clipped pink sliver below. Watch the balcony right edge and lamp crop, the stair near the projection and the café fascia near the opening boundary. The distant towers could use sparse decorative light and shape variation at street and roof height. Retain calm negative space behind the koi.
- [x] 2026-12-16 M1. Independent tester also noted the rear tank and pink sliver, repetitive opposite platform, blocky patron hands and subtle terrain. Check these in priority order. Preserve the intended umbrella silhouette. Baseline images and film are preserved as the separate audience copy and in ff50844.
- [x] 2026-12-16 T05, 09. Raised and tightened the rooftop view to clear the pink streak. Lit the service deck, added segmented level indicators, valve wheels and warm and cool strips. The dark rear tank now reads separately from the pilings.
- [x] 2026-12-16 T05, 01. Raised the aim for the cup steam and sign corners, keeping the walker dark against the glass and enough road for the reflected lettering.
- [x] 2026-12-16 T02, 03–04. Built a tapered knuckle line and bent individual fingers around the small props. T05, gave the two intimate views a shallow focus plane to separate the eyes and hands from stock jars and city lights.
- [x] 2026-12-16 T03, 04. Interleaved lit route maps and shuttered service bays among the repeating gates across the street. The umbrella and table are still the high contrast shapes.
- [x] 2026-12-16 T05, 06. Stepped the camera back and lowered its aim to show the full stair entrance and the lit tips of the bollards. The tail links to 05 while the bottle stands clear of the stairs.
- [x] 2026-12-16 T05, 08. Moved the balcony lens up the gallery and tilted up until the spill of two cropped ads disappeared and the foreground lantern fit under the frame.
- [x] 2026-12-16 T03, 10. Mounted slim PORT and INN signs on outlying façades, added a district stencil and low lights across the raised banks. Both cut slopes now read at street level. The warm café and fish retain the strongest lights.
- [x] 2026-12-16 Second pass, native crops in .scratch/T06. The palm change exposed an overlap between the jug handle and two knuckles at 03. In T02, align the grip to the tilted metal and curl fingertips back under the handle. Verify in another full-size render.
- [x] Solo polish from 00:25 to 00:39 UTC. Ended by visual exhaustion after the follow-up grip pass. Checked the new 4K render against .scratch/T06/grip.png. The fingers sit in front of the handle and no metal protrudes. Rebuilt the scene, every still and the entire edit again.
- [x] M2, 2026-12-16. Kept the unreduced source frames before and after in git, the separate tester copy and comparison sheets and detail crops in scratch. Checked the new ten-up sheet at 416 px per image, transition sheet at 320 px per image, larger views and native crops. The sign is clear, projected rings are intact, the fin struts still separate, post and door labels and pixels read cleanly. Static hold follows a widening view. Kept the lantern partly behind its pillar for depth. No remaining actionable item found.

## 9. Surprises and discoveries

The reverse shot put a repeating band exactly at eye height. Varying the shapes preserved the station while a modest amount of defocus kept the outside story readable.

## 10. Decision log

2026-12-15 — Start the polish list at the first picture. Use the weakest shot to set priorities.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

The new 09 is legible against the dark skyline. All ten angles earn their place. Isolated T02 and T03 builds, task-T05 and task-T06 passed. Release 003845513Z passed five cases including a 2,533-object reopen. No change to timing, sound, check thresholds or contracts. Artistic and sound preferences remain subjective.
