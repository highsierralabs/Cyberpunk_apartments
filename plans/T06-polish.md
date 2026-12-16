---
id: T06-polish
title: Final art direction
status: ready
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
- [ ] M1
- [ ] M2 and acceptance

## 9. Surprises and discoveries

No execution yet.

## 10. Decision log

2026-12-15 — Start the polish list at the first picture. Use the weakest shot to set priorities.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending acceptance.
