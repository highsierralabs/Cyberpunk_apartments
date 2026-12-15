---
id: T07-release
title: Showcase and release
status: draft
depends_on: [T06]
owns: [README.md, docs/BUILD.md, docs/screenshots/**, THIRD_PARTY.md]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-15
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
- [ ] M1
- [ ] M2 and acceptance

## 9. Surprises and discoveries

No execution yet.

## 10. Decision log

2026-12-15 — Show real final frames and link the actual files so the page matches delivery.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending acceptance.
