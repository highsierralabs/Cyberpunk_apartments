---
id: T02-cafe
title: Coffee shop and people
status: draft
depends_on: [T00]
owns: [scene/cafe/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-15
---

# T02 — Coffee shop and people

## 1. Purpose

Make the amber café the emotional center. Show a working barista, a small group of customers and an umbrella passerby.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the interior, glazing and pedestrian zones. Wait for T00 before starting.

## 3. Scope

Write only scene/cafe/**, this plan and task scratch. Work in `.scratch/T02/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Consume the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Request changes through T00. Do not duplicate shared definitions.

## 5. Plan of work

**M1.** Preview the interior through the corner glazing. Design a stepped timber bar, tiled backsplash, espresso machine, pastry case, pendant lights and tables with space for occupants.

**M2.** Pose low-poly people around actions. Separate hands, cups and profiles. Give the pedestrian an articulated umbrella, a wet rim and a stride. Add an original wordmark, menus and small signs of use.

## 6. Validation and acceptance

Run `node scripts/gcg-evidence.mjs run task-T02` and require a passing receipt. Check from street and counter height. Glazing must reveal faces and equipment. Keep the window mullions off focal faces and the walking figure clear of both entrances.

Inspect `node scripts/build.mjs preview T02` output on its own, at native detail and at thumbnail size. Flag anything dependent on another module for T05.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Defined scope for approval.
- [ ] M1
- [ ] M2 and acceptance

## 9. Surprises and discoveries

No execution yet.

## 10. Decision log

2026-12-15 — Keep glazing and figures together so window views drive posing.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending acceptance.
