# Repository governance

This repository follows [Git governance baseline 1.1](https://github.com/highsierralabs/Git_Governance/blob/main/BASELINE.md), including its thirteen rules and shared-tree rules.

| Setting | Value |
|---|---|
| Branch cycle | Direct commits on `main` |
| Who commits, and when | The operator's standing request authorizes only the orchestrator to commit each finished unit through cyberpunk-apartments-v1.0.0. After release, commit only on request. |
| Commit unit | One finished milestone or task |
| Id scheme | The commit-msg hook requires a plan prefix like `T05: ` or `T05 M2: `, or `RUN: ` for files listed under RUN in plans/README.md. |
| Attribution | Off |
| Tag scheme | Annotated, immutable `cyberpunk-apartments-design-<n>` and `cyberpunk-apartments-vX.Y.Z` |
| Line endings | LF-normalized (`* text=auto eol=lf`) with explicit binary assets |
| Gate command | `node scripts/gcg-evidence.mjs run gate` including ownership. Until T00 supplies the gate, use `node scripts/plans-check.mjs --unowned`. |
| Who pushes, and when | Orchestrator alone, after approval at green milestones and release, to the verified private origin with --follow-tags. |
| A push publishes | Treated as yes for safety scanning. Nothing is public. |
| Gate-then-amend | Off |
| Parallel work | Shared tree with disjoint plan ownership. The orchestrator holds RUN. |

## Hooks

Run `git config core.hooksPath .githooks` once per clone. Hooks validate only.

## Additions

Change paths through their owning plan. Amend architecture.md under its §7 agreement. Only the orchestrator may stage named paths, commit, tag or push. Never rewrite shared history.
