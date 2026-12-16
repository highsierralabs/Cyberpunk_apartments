---
id: T07-release
title: Showcase and release
status: done
depends_on: [T06]
owns: [README.md, docs/BUILD.md, docs/screenshots/**, THIRD_PARTY.md]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T07 — Showcase and release

## 1. Purpose

Give a visitor a direct route to the film, stills and scene, with accurate credits and reproducible build notes.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the reviewed delivery paths. Wait for T06 before starting.

## 3. Scope

Write only README.md, docs/BUILD.md, docs/screenshots/**, THIRD_PARTY.md, this plan and task scratch. Work in `.scratch/T07/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Consume the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Request changes through T00. Do not duplicate shared definitions.

## 5. Plan of work

**M1.** Follow the supplied release templates using this project only. Lead with the finished hero and film link. Show a range of JPEGs and a short motion excerpt, checking every link and preview.

**M2.** Document commands, source licences, measured outcomes, limits and build cost. Keep the approved product unchanged after review. Hand evidence preservation and tagging to RUN.

## 6. Validation and acceptance

Run `node scripts/gcg-evidence.mjs run task-T07` and require a passing receipt. All links resolve. Check the excerpt duration, size and decoded frames. Confirm each credit against the source. No licence chosen for the project. Gate and release checks pass.

Record visual evidence and any uncertainty in what was inspected. Do not infer artistic quality from successful execution.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Defined scope for approval.
- [x] 2026-12-16 M1. Inspected all seven generated JPEGs and GIF frames 0, 40 and 84. First GIF at 608 px exceeded 10 MB. Final version is 480 × 270, 85 frames, 8.5 seconds, 7,191,938 bytes. No in-scene controls to show.
- [x] 2026-12-16 M2. Matched the three credits and start times to sound/sources.json. Link check first failed on the directory, then passed with direct file targets, receipt 004922479Z. Cost cutoff 00:49:41 UTC.

- [x] 2026-12-16 Follow-up request. Lead with the animated film and scene, keep the original edition below and show the new pullback. Checked frames 0, 40 and 84 of the 480 × 270, 8.5-second excerpt.

## 9. Surprises and discoveries

On this checkout the link test treats a directory as zero bytes. The first T07 run rejected a gallery folder link. Linked all ten photos directly and made the build page link to the inventory file.

## 10. Decision log

2026-12-15 — Show real final frames and link the actual files so the page matches delivery.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

The showcase, release-derived JPEGs and motion excerpt, listening limits, build instructions, recorded cost and notices are in place. No product changes or project licence. Final integrated checks and assessment belong to RUN.
