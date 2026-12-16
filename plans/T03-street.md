---
id: T03-street
title: Koi, signs and rain district
status: done
depends_on: [T00]
owns: [scene/street/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-15
---

# T03 — Koi, signs and rain district

## 1. Purpose

Give the building an unmistakable floating koi, an uneven wet street and a city that continues beyond the frame.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the ad, slope and skyline zones. Wait for T00 before starting.

## 3. Scope

Write only scene/street/**, this plan and task scratch. Work in `.scratch/T03/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Consume the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Request changes through T00. Do not duplicate shared definitions.

## 5. Plan of work

**M1.** Shape an asymmetric, arcing fish with fins, whiskers, scaled pattern, light gaps and a projector. Add a second original ad with its own product silhouette. Test against the shared façade envelope.

**M2.** Lay out a faceted slope, curb channels, puddles, rain rings, utilities, selective cables, restrained street furniture and progressively dimmer towers. Build depth around the principal silhouette.

## 6. Validation and acceptance

Run `node scripts/gcg-evidence.mjs run task-T03` and require a passing receipt. Read the fish and secondary ad at thumbnail size. Check ground contacts, rain scale, pixel detail, and the absence of obvious backdrop edges at both ends of the street.

Inspect `node scripts/build.mjs preview T03` output on its own, at native detail and at thumbnail size. Flag anything dependent on another module for T05.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Defined scope for approval.
- [x] 2026-12-15 Read the frozen layout and preview cameras, began M1.
- [x] 2026-12-15 M1. Built a tapered, bowed koi with gill plates, layered eyes, scale arcs, fins, whiskers and projected rings. Built a smaller lemon soda hologram. Both read on the massing block in preview0 and preview1.
- [x] 2026-12-15 First street pass. Checked curb, pavement, seal covers and reflections with a temporary café/stair light proxy in scratch. Rechecked the widened koi view after curving the fin hems.
- [x] 2026-12-15 Built sloping slate banks, raised tramway, staggered skyline, distribution poles and a tapered rain field. Inspected both standard previews plus left, right, roof, street and reverse angles.
- [x] 2026-12-15 M2. Reduced the window brightness, added inset sashes, blinds, cooling units, cisterns, gantries, a distant station and lens-distance rain attenuation. Rebuilt and inspected both T03 renders at native 1056 px and 440 px thumbnails. Reviewed the revised left, right, street, roof, fish, reverse and hero massing views.
- [x] 2026-12-15 Boundary check, disposable fault and passing task-T03 process receipt. All background processes exited.

## 9. Surprises and discoveries

2026-12-15 — The first sign preview shows good silhouette separation. Straight trailing edges look clipped close up, and the palest parts of the fins compete with the face. Curving the hems and reducing the palest wash made a wider low angle work better. First low-angle puddles read too much like chrome rings. Reduced their amplitude, width, density and metallic response.

2026-12-15 — Side and reverse massing renders showed too many plain lit rectangles. The revised recessed bays and receding road lights retained dark depth around the ads. The standard tight view crops the foremost bubble. A slightly wider, lower 33 mm view in scratch preserved it.

## 10. Decision log

2026-12-15 — Design the skyline and luminous ads together for separation. Use individual rib splines and scanline cutouts on a continuous 3D loft for a legible ornament even without compositor glow.

2026-12-15 — Kept the ground and principal light sources unchanged after the first integrated contact sheet. Added local near-lens opacity falloff to the rain material to avoid oversized foreground streaks. World, grading, depth haze and production framing stay with T05.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

2026-12-15 Pacific — Accepted T03 in isolation. `node scripts/build.mjs preview T03` produced both native images. The layered pink koi, eye, scales, fin rays, whiskers, bright projection rings, cyan bottle and citrus emblem read against the dark mass. In the 440 px wide thumbnail the koi and tilted YUZU bottle remain distinct. The alternate light proxy shows granular stone, golden and blue reflections and shallow rings at curb height. Gantries, lamps and roofs continue down the side views with no visible edge of the ground mesh. Front and back views include frozen rain streaks.

`.scratch/T03/audit.py` measured the street at z 0 and curb and paving tops at z 0.15. The sampled pole, post, hydrant and YUZU stand start at z 0.15. The loft starts at x −7.51 and the upper tail tip reaches +1.44 m. Scratch save with compression was 3,524,030 bytes. The isolated scene with kit lights held 502 objects.

`node scripts/task.mjs T03` against a disposable no-op street module in `.scratch/T03/empty-scene/` rejected the missing mesh with AssertionError and exit 1. `node scripts/gcg-evidence.mjs run task-T03` passed on the actual source. Receipt `.gcg/runs/20261216T000832083Z-task-T03-6d2ce5/receipt.json` covers process success only. No failed repairs or incidents.

For T05, `.scratch/T03/fish.png` uses position (−6.5, −12, 4.6), target (−3.4, −1.75, 6.37) at 33 mm. Verify the final façade, umbrella reflections and bloom together in production. No claim about physical displays, perceptual calibration or personal taste.
