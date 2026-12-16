---
owns: [LICENSE, architecture.md, AGENTS.md, CLAUDE.md, docs/GOVERNANCE.md, docs/RUN_LOG.md, .gitattributes, .gitignore, .githooks/**, .gcg/contract.json, .gcg/open-items.json, docs/verification/**]
---

# Koi House production plans

| Task | Plan | Owned paths plus plan | Needs |
|---|---|---|---|
| T00 | [Scene kit and verification](T00-foundation.md) | package.json, package-lock.json, toolchain.lock.json, scripts/**, contracts/**, kit/** | None |
| T01 | [Apartment block and stairs](T01-residences.md) | scene/residences/** | T00 |
| T02 | [Coffee shop and people](T02-cafe.md) | scene/cafe/** | T00 |
| T03 | [Koi, signs and rain district](T03-street.md) | scene/street/** | T00 |
| T04 | [Field recording mix](T04-sound.md) | sound/** | T00 |
| T05 | [Photography and edit](T05-integration.md) | production/**, delivery/** | T01, T02, T03, T04 |
| T06 | [Final art direction](T06-polish.md) | Plan only, exclusive polish window | T05 |
| T07 | [Showcase and release](T07-release.md) | README.md, docs/BUILD.md, docs/screenshots/**, THIRD_PARTY.md | T06 |
| T08 | [Animated edition](T08-motion.md) | motion/**, animated/** | T07 |

Start T00 alone after approval. Freeze interfaces, then schedule T01–T04 across available slots. T05 assembles and checks the production files. A fresh tester uses an isolated copy. T06 works alone before review. T07 packages the reviewed work. RUN closes evidence and releases.

For every scene task, build a local preview, inspect both large and small, run the isolated task check, and record anything that needs attention at integration. Use only your task scratch directory. Route cross-plan changes to the orchestrator.
