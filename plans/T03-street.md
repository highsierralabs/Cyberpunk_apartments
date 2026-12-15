---
id: T03-street
title: Koi, signs and rain district
status: draft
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
- [ ] M1
- [ ] M2 and acceptance

## 9. Surprises and discoveries

No execution yet.

## 10. Decision log

2026-12-15 — Design the skyline and luminous ads together for separation.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending acceptance.
