---
id: T08-motion
title: Night Shift animated edition
status: done
depends_on: [T07]
owns: [motion/**, animated/**]
reads: [architecture.md, AGENTS.md, contracts/**, kit/**]
updated: 2026-12-16
---

# T08 — Animated edition

## 1. Purpose

Follow the operator's request after release for a separate moving scene and film. Preserve the first release, its approved stills and its evidence.

## 2. Context and orientation

Use only Koi House assets, its Blender tools and its existing licensed stereo mix. Build without touching open Blender sessions or neighboring repositories.

## 3. Scope

Animate rain, impacts, the pour, two eaters, a stationary commuter with phone, koi, spinning YUZU and cameras. Keep the cadence, dissolves, audio and hero hold. The follow-up request authorizes adding the animated edition to private GitHub without changing the original release tag.

## 4. Interfaces

Read delivery/Koi House.blend and sound/mix.flac. Create an independent animated scene and H.264 film. Use .scratch/T08 for transient frames. Leave all T00 contracts untouched.

## 5. Plan of work

Benchmark rendering, build the loops and shot rigs, inspect poses and motion, render, edit, then decode.

## 6. Validation and acceptance

Check the reopened animation, time-varying geometry, camera positions and selected frame pairs. Inspect a contact sheet and compare the last framing with the hero. Check sound, frame count and duration. Run the original gate separately.

## 7. Idempotence and recovery

Build from the original static file. Keep render frames independently resumable.

## 8. Progress

- [x] 2026-12-16 Inspected the released set, material batches and layout.
- [x] 2026-12-16 Rebuilt four characters into sampled pose loops. Added lattice and turntable rigs, 148 rain layers, 36 impact groups and ten slow physical camera moves.
- [x] 2026-12-16 Compared six actor studies and thirty timeline frames. Improved landing and balcony framing. Reopened 2,644 objects in Blender. Checked moving vertices and the end camera against the original pose. The initial 16-frame test showed rings spreading across the reflected café.
- [x] 2026-12-16 Rendered 2,376 frames in Cycles on the local GPU, including 216 transition handles. The 90-second MP4 uses 2,160 frames. Inspected all ten shots, nine dissolves, paired poses, widening crop and full hero after the pullback.
- [x] T08 passed in a clean Blender process and via full FFmpeg decode. Rejected the original still film as a negative control. Verified camera positions, nontrivial changes through every scene and animated subjects in the stationary ending. The decoded audio and stereo master correlated at 0.9998 after downmixing and resampling to 8 kHz.

## 9. Surprises and discoveries

The original characters are batched by material, requiring articulation before animation.

## 10. Decision log

Keep the existing release immutable. Include the finished files, source and checks in the private repository. Leave intermediate frames in ignored scratch.

## 11. Contract change requests

None.

## 12. Outcomes and retrospective

The separate animated/Night Rain.blend and animated/Night Rain.mp4 are ready. Native animation and ten camera cuts are self-contained. FFmpeg adds the dissolves and sound. Physical playback and subjective listening remain unverified. No changes to the original release media.
