---
id: T02-cafe
title: Coffee shop and people
status: done
depends_on: [T00]
owns: [scene/cafe/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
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
- [x] 2026-12-16 M1 built and inspected both isolated previews. The left pane shows the red machine, timber bar and pendant shades. The angled preview shows the right wall print and menu through the glass.
- [x] 2026-12-16 M2 posed Emi, two seated regulars and a commuter. Reviewed ten additional isolated camera angles in task scratch.
- [x] 2026-12-16 Acceptance complete. Inspected `preview0.png` and `preview1.png` at 1056 × 594 and 352 × 198, plus five final 1280 × 720 street, profile and service views. `node scripts/gcg-evidence.mjs run task-T02` passed.

## 9. Surprises and discoveries

2026-12-15 — The second preview looks obliquely through the left pane. Reserve the corner table for two profiles with the working bar in depth.

2026-12-16 — The central mullion projects close to the planned work station in the wide view. Check against the actual pose before locking the shot. The Grade plane is a preview proxy only.

2026-12-16 — A disposable camera driver stopped on missing key `back2` after PowerShell unwrapped a singleton edit list. Retained `.scratch/T02/angles.log`, used `ConvertFrom-Json -NoEnumerate` for the edit and verified seven new angles. No registered check was involved.

## 10. Decision log

2026-12-15 — Keep glazing and figures together so window views drive posing.

2026-12-16 — Preserve the framing contract. Shift the central window post 357 mm left and the passing figure 436 mm left. The first wide view put a post over Emi and a separate hero crop put the umbrella over Ren. The rear camera showed an incomplete cross-strap, so contour it over the shirt.

2026-12-16 — A Blender bounds study showed the return lettering extended 0.5 mm outside the corner. Inset it by 4 mm, separated coplanar bar inlays, and softened the three task pendants to retain warm skin highlights. Confirm with final previews and a second bounds study.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

2026-12-16 — Built the original shop in twelve named collections. The final isolated scene contained 622 objects including shared lights. Receipt `.gcg/runs/20261216T001334240Z-task-T02-69426e/receipt.json` records exit 0. A no-op copy of the module under `.scratch/T02/planted/` tripped the same mesh assertion in a separate factory-startup run, exit 1 (`fault.log`).

The brass threshold rises from 0.15 to 0.19 m. Blender bounds in `.scratch/T02/bounds.log` show the sign reaches y = −1.094 m, indoor figures reach the finished floor, and the umbrella figure stays at x < −7.23 m clear of both entrance zones. The rear view now shows crossed apron straps and the street view keeps both profiles and the milk pour visible. The fixed wide preview crops part of the commuter at the left edge. `low.png` shows the full stride. `close.png`, `work.png`, `through.png` and `back2.png` preserve camera studies for T05. Check street glare, traffic placement, rain and building joins again in the full set. Physical display and individual taste remain unverified. All task processes exited.
