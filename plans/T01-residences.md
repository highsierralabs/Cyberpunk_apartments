---
id: T01-residences
title: Apartment block and stairs
status: done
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
- [x] 2026-12-15 Read the frozen interfaces, production limits and preview driver.
- [x] 2026-12-15 M1. Rendered the blockout from both kit views. Additional 1248 px scratch views with 1.725 m standing figures on a tread, return and gallery showed free headroom, room for the turn and a clear sightline to all three numbered doors from the top landing.
- [x] 2026-12-15 M2a. Added the cool strip of windows behind the koi, set-back amber screens, blinds, cooler units and a west gallery. The second isolated preview confirmed that contrast stayed concentrated at the stair and upper windows.
- [x] 2026-12-15 M2b. Built and inspected kitchen herbs, drying linen, shades, porch props, postal bay, switchback, pipes and roof plant in eight extra local views. Rechecked both clearances after the adjustments below.
- [x] 2026-12-15 Final views and acceptance. Inspected both 1056 × 594 previews and their 384 × 216 thumbnails, then re-rendered and inspected longer, rooftop, landing and garden views after the last changes. The route and façade study passed again. The registered task check exited 0.

## 9. Surprises and discoveries

2026-12-15 — The left balcony must stay behind y = −0.65 through z = 8.8. Recess its window wall so usable balcony depth comes from the building.

2026-12-15 — The stock wide preview cuts the very top of the building. Supplement with a longer view for roof checks. From street level the guard rail overlaps door numbers in some projections. The landing study at (1.70, −2.66, 5.99) clears all of them.

2026-12-15 — A scratch study sampled 282 points across a half-metre route from street to doors. Ten of the original upward probes met boots, plants or a parcel. Shrinking and moving the props cleared the route. The subsequent façade check found two hanging ferns below 8.8 m in the setback area. Shortening the fronds cleared that separate check. The final paired run returned 282 supported floor samples with 2 m overhead and no offending façade vertices. These are samples, not building-code certification.

## 10. Decision log

2026-12-15 — Keep stair and closed doors together to control the whole route.

2026-12-15 — Two 12-riser flights share a full-width return landing and feed the level-two access gallery. Steps run east then west. Place the apartment doors on the gallery and keep the west flank of the first landing open for access from the sidewalk.

2026-12-15 — Restrict the strongest light to the stair, porch plates and a few occupied bays. Use a second angle on the landing for unobstructed numbers. Keep the penthouse roof near 14 m and let a dish, masts and wires break its outline. The wide study fits both antennas.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

2026-12-15 — Built the stepped shell, west elevation, garden balconies, communications roof, water tanks, lower utility frontage and two-flight stair in 14 named collections. Every flight has 11 separate wet treads and a landing as its twelfth rise. The exterior route runs from z = 0.15 via 2.30 to the 4.45 m gallery serving 201–203.

`node scripts/build.mjs preview T01` produced the isolated street and stair views. Teal edges, the change of direction and the dark band behind the future koi remain legible at small size. The closer views show meter needles, notes, house numbers, plants, linen and the roof aerials. Both native previews contain visible tread edges, though the stock stair view crops the bottom of the lower flight. The supplementary street and landing angles cover both ends. The scratch route study caught actual obstructions in earlier standalone builds and passed on the final model.

`node scripts/gcg-evidence.mjs run task-T01` passed. Receipt `.gcg/runs/20261216T000842506Z-task-T01-096f96/receipt.json`. The process reported 1,273 objects in the isolated scene, which includes the kit lights. It checks construction and mesh presence. The visual findings above are separate.

T05 should check café glazing, koi separation, skyline and rain with all modules together. Suggested camera studies in task scratch are landing (1.70, −2.66, 5.99) → (4.37, −0.12, 5.74), 27 mm, and balcony (−8.12, −2.36, 9.49) → (−3.94, 0.13, 9.34), 28 mm. Leave the roof enough headroom. No changes to shared interfaces, no process left running. Display hardware and audience preferences remain unverified.
