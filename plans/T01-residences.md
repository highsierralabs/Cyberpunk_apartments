---
id: T01-residences
title: Apartment block and stairs
status: draft
depends_on: [T00]
owns: [scene/residences/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-15
---

# T01 — Apartment block and stairs

## 1. Purpose

Give the block a readable silhouette, with the inhabited stacked façade and a continuous, walkable-looking route up the right side.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the stair, shell and roof zones. Wait for T00 before starting.

## 3. Scope

Write only scene/residences/**, this plan and task scratch. Work in `.scratch/T01/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Consume the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Request changes through T00. Do not duplicate shared definitions.

## 5. Plan of work

**M1.** Block out the corner shell against the café opening. Preview flights, landings, rails and closed doors from street and landing height with a scale witness.

**M2.** Differentiate each home with blinds, planters, meters, drying laundry, numbers, wind screens, drainpipes and roof kit. Apply the shared pixel materials and pool teal light down the stair.

## 6. Validation and acceptance

Run `node scripts/gcg-evidence.mjs run task-T01` and require a passing receipt. Trace every tread to a closed door. Check headroom, glazing clearance, varied windows, parapet silhouettes and visible tread edges in both views.

Inspect `node scripts/build.mjs preview T01` output on its own, at native detail and at thumbnail size. Flag anything dependent on another module for T05.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Defined scope for approval.
- [ ] M1
- [ ] M2 and acceptance

## 9. Surprises and discoveries

No execution yet.

## 10. Decision log

2026-12-15 — Keep stair and closed doors together to control the whole route.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending acceptance.
