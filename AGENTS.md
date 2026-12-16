# Working on Koi House

This is an original Blender set and stills-based film. Read architecture.md §§1, 3–8 and your plan before work. [O] means observed here, [W] linked source, [I] proposed. Use the operator’s current instructions first, then the design and frozen contracts (report any conflict), installed source, this guide, then your plan. Only the orchestrator writes this file and docs/RUN_LOG.md.

## Start here

Run from the project root in PowerShell. Use only this project, the explicitly authorized workflow tools and the approved public audio. No neighboring project files, directory searches, examples, code or assets. Never touch live Blender sessions or other work. Keep all temporary outputs in `.scratch/<task>/` using absolute paths based on the project root. Stop your own processes.

[O] `npm install --ignore-scripts --offline --no-audit --no-fund` installs the empty dependency set. `node scripts/plans-check.mjs --unowned` checks plan structure, ownership and dependencies. `git status -sb` shows the working set.

### Build commands [O for fixture, preview, isolated checks and gate, I for production until exercised]

- `node scripts/build.mjs fixture` for a standalone smoke render and `node scripts/build.mjs preview T01` for one module when available.
- `node scripts/build.mjs production` to build completed modules into the scene and film at integration.
- `node scripts/task.mjs T00` for one plan. After contract creation run registered checks through `node scripts/gcg-evidence.mjs run task-T00`, substituting the plan ID.
- `node scripts/gate.mjs` via `node scripts/gcg-evidence.mjs run gate`. Final products use `node scripts/gcg-evidence.mjs run release` separately. Check applicability via `node scripts/gcg-evidence.mjs status`. Reserve assess for RUN at release.

## Run governance

Full mode. The orchestrator manages independent workers, decisions, deadlines and commits. Changes to architecture.md §7 require operator approval. Record the evidence and block the plan if an agreement change is needed. Never substitute your own requirement. Record lesser changes and incidents promptly. The evidence harness observes checks. It cannot grant approval. Reviews go to the approved reviewer with the agreed packet only. One discovery and one confirmation if changed, plus a blocker-only reserve.

## Stack

- [O] Blender 5.2.2 LTS, embedded Python 3.13.13. Launch `& "$env:ProgramFiles\Blender Foundation\Blender 5.2\blender.exe" -b --factory-startup --python-exit-code 1 -P <script>`. Local OptiX test used the RTX 4070 SUPER. Do not rewrite preferences. An unsaved blend resolved a relative output at the drive root. Resolve paths from the script before rendering. Blender reported use_nodes deprecations. Inspect RNA and identify nodes by type.
- [O] FFmpeg and ffprobe 9.0.2 on PATH. A scratch test decoded the three recordings and encoded H.264/AAC stereo. Explicitly map audio streams as the traffic Ogg also lists an unknown stream.
- [O] Node 24.14.1, npm 11.11.0 and gcg-evidence 0.4.0. Use built-ins and the lockfiles. [I] Give reports distinct case IDs, subject paths and actual outcomes. Fixed measurement margins belong in method descriptions. Report skipped cases, missing resources and retries explicitly.

[O] A half-metre stair route cleared 282 sampled locations in the isolated model. The standard preview clips the roof and the tight fish view crops bubbles. Use the production set for framing. Blender 5.2 exposes glare settings through node inputs. Link the mist pass before building a compositing group.

## Plan files

Every task needs a permanent plans/T##-slug.md before code. Keep frontmatter current, update the date with changes and record dated progress, surprises, decisions, failed repairs, evidence and outcomes. Draft is pending review. Ready means reconciled. In-progress means active. Blocked names the dependency or decision. Done means accepted with outcomes. Abandoned requires a reason. Reopen a plan when its work needs repair. At two failed repairs for a behavior, stop and report for reconsideration.

One executor per disjoint plan. Only T00 edits shared tooling, contracts, configs and locks. Contracts freeze after T00. Request additive changes in your plan with the proposed diff and rationale. Report cross-plan defects to the owner through the orchestrator. No parallel edits to another plan. T06 works exclusively under its narrow polish mandate. Use your isolated check during a wave. The orchestrator runs the gate after each wave and verifies the product personally. Do not weaken checks to pass.

## Definition of done

Run your acceptance steps and per-task check. Demonstrate each new case can fail on a disposable copy. Inspect actual renders and decoded media. State what could be seen or heard and what could not be verified. Record concise evidence, decision rationale, remaining gaps and outcomes before marking done. Report processes, incidents and anything the next agent should know. Claim only checks you ran and what they actually tested.

## Git

Run `git config core.hooksPath .githooks` in a fresh clone. Main branch, LF text, explicit paths, immutable pushed history, printable ASCII imperative subjects up to 72 characters starting with a plan ID such as `T01: ` or `RUN: `. No AI attribution. Only the orchestrator runs git writes, including staging, commits, annotated tags and owner-requested gated public pushes. No force adds or blanket staging. Keep scratch, backups, raw runs and assessment working files ignored. See docs/GOVERNANCE.md.

## Sources

Read 2026-12-15 for this project. [O] Installed Blender RNA, local FFmpeg filters, repository tool pins, governance baseline and go-codex-go references. [W] [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) and the three recording pages linked in [the feasibility trials](architecture.md#feasibility-trials-before-implementation). No neighboring project sources.
