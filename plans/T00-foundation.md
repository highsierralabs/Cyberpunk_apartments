---
id: T00-foundation
title: Scene kit and verification
status: done
depends_on: []
owns: [package.json, package-lock.json, toolchain.lock.json, scripts/**, contracts/**, kit/**]
reads: [architecture.md, AGENTS.md]
updated: 2026-12-16
---

# T00 — Scene kit and verification

## 1. Purpose

Set the physical scale, palette and interfaces that let separate artists compose a single corner. Provide independent previews and checks.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the common scene and file interfaces. Start only after design approval.

## 3. Scope

Write only package.json, package-lock.json, toolchain.lock.json, scripts/**, contracts/**, kit/**, this plan and task scratch. Work in `.scratch/T00/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Define and freeze the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Expose isolated checks for every task and keep production checks independent of work in progress.

## 5. Plan of work

**M1.** Build a fixture with glass, a pixel swatch, a rain-slick curb and a scale figure. Demonstrate a local render and a second open of the saved fixture.

**M2.** Freeze geometry, zone and media contracts. Exercise the per-plan runner, gate and production verifier on known good and broken fixtures. Give the orchestrator stable case IDs.

## 6. Validation and acceptance

Start with `node scripts/plans-check.mjs --unowned` and exercise `node scripts/task.mjs T00` before registration. Fixture opens and renders. The bad copy fails for a documented reason. The two gates resolve only owned inputs.

Record visual evidence and any uncertainty in what was inspected. Do not infer artistic quality from successful execution.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Pinned the installed stack and copied the supplied runners.
- [x] 2026-12-15 Reconciled scene zones, handoffs, shot cadence and shared file paths.
- [x] 2026-12-15 23:51 UTC M1. node scripts/build.mjs fixture saved the 640 × 360 preview. Reopened Fixture with 11 objects and inspected distinct snapped pigment cells, scale figure and wet amber reflection through glazing.
- [x] 2026-12-15 M2. Isolated T00 and gate passed in 2.3 s. A scratch copy with a 12-frame hold failed the timing assertion. Scene and gallery verification on production copies belongs at T05.

- [x] 2026-12-16 Review batch. Bind frozen file contents, reject partial release commands and apply the size target to all twelve files.

- [x] 2026-12-16 Isolated copies with an edited layout and 96 MiB dummy PNG passed the old tests. The revised tests rejected each by name. Both partial commands exited before saving. The clean production T00, T05, T06 and release checks then passed. SHA-256 covers the six original files as LF bytes in fixed order. It cannot verify artistic interpretation of scene coordinates.

- [x] 2026-12-16 Follow-up animation. Routed T08 to motion/verify.mjs in the task dispatcher. No existing case or baseline file changed. The original still film failed the new motion comparison at shot one, as intended.

## 9. Surprises and discoveries

The Blender scratch probe needed script-relative absolute paths. See I-01.

## 10. Decision log

2026-12-15 — Use bundled Python and Node built-ins to minimize installation.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Foundation preview, build tools and check interfaces ready. The short feasibility encode is not a production release fixture. At 23:58 UTC an isolated 10-card fixture exercise passed all five scripts/release.mjs cases including a real 2160-frame decode. Checked a transition and zoom on the cards. These cards verify tooling only. Use the actual integrated files as the known-good set before planted faults.
