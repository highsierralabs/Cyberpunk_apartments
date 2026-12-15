---
id: T04-sound
title: Field recording mix
status: ready
depends_on: [T00]
owns: [sound/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-15
---

# T04 — Field recording mix

## 1. Purpose

Carry rain, conversation and traffic through the edit, changing perspective between café and street.

## 2. Context and orientation

Read AGENTS.md and architecture.md §§1–6 before work. Focus on the ordered camera cues and audio specs. Wait for T00 before starting.

## 3. Scope

Write only sound/**, this plan and task scratch. Work in `.scratch/T04/`. No unrelated assets, global settings or git writes.

## 4. Interfaces

Consume the relevant layout, scene, shot and delivery interfaces in architecture.md §4. Request changes through T00. Do not duplicate shared definitions.

## 5. Plan of work

**M1.** Verify recording provenance, hashes and useful excerpts. Use the approved public recordings. Remove distractions through selection and filtering. Prepare portable source excerpts and a cue map.

**M2.** Mix in stereo to the cut list. Pull back traffic inside and bring voices forward behind glass. Keep rain continuous, preserve headroom and fade the tail without shortening picture.

## 6. Validation and acceptance

Run `node scripts/gcg-evidence.mjs run task-T04` and require a passing receipt. Inspect source and master loudness, signal presence per stem and duration. Compare a muted-stem copy and the intact mix. Report limits to perceptual listening.

Distinguish measured levels from actual listening. Check the sound against each credited source.

## 7. Idempotence and recovery

Rebuild in task scratch with fixed inputs. Preserve known-good results until replacements have been checked. Keep failed evidence. Report blocked contracts or two failed repairs to the same behavior.

## 8. Progress

- [x] 2026-12-15 Defined scope for approval.
- [ ] M1
- [ ] M2 and acceptance

## 9. Surprises and discoveries

No execution yet.

## 10. Decision log

2026-12-15 — Use ordinary field recordings with reusable terms and no music.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

Pending acceptance.
