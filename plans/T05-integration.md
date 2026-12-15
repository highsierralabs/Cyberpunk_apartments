---
id: T05-integration
title: Photography and edit
status: draft
depends_on: [T01, T02, T03, T04]
owns: [production/**, delivery/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-15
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
- [ ] M1
- [ ] M2 and acceptance

## 9. Surprises and discoveries

No execution yet.

## 10. Decision log

2026-12-15 — Choose camera positions after assembly so sightlines decide which shots survive.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending acceptance.
