# Night Rain at Koi House

[Play the animated film](Night%20Rain.mp4) · [Open the Blender scene](Night%20Rain.blend) · [Recording credits](../THIRD_PARTY.md)

The camera starts just above a rain puddle. Above it, Nao checks a phone under the umbrella. Inside, Emi pours milk while Ren and Aya take bites of pastry. A travelling wave bends the pink koi from nose to tail. The YUZU bottle turns above its fixed wordmark. The last camera moves from the café window to the original wide view, then stays there as the rain continues.

## In Blender

Use Blender 5.2. The 2,160-frame timeline runs at 24 frames per second. Press Space to preview movement in the solid camera view. Use F12 for the light and reflections. The scene includes ten marked camera cuts. The final MP4 includes the one-second dissolves and stereo sound, added after rendering. It plays offline.

| Time in the film | Camera | Movement |
|---|---|---|
| 00:00 | Gutter | Rise from the pavement and drift towards the café |
| 00:08 | Window | Move around Nao and the light from the phone |
| 00:16 | Barista | Draw closer to the milk and pitcher |
| 00:24 | Inside | Slide across the window table |
| 00:32 | Koi | Arc along the projected fish |
| 00:40 | Stair | Pass the spinning soda ad and reveal the stair |
| 00:48 | Landing | Track across the numbered doors |
| 00:56 | Balcony | Glide along the lanterns and planters |
| 01:04 | Rooftop | Orbit the water tanks |
| 01:12 | Hero | Pull back for eight seconds, then hold the camera for ten |

The cast uses timed shape keys. Look in the **After hours / cast** collection and select a character to inspect poses. The rain layers, splashes and advertising rigs are in collections 51–53. Impact sprays and rings use staggered loops. They are stylized accents rather than a fluid simulation. The rendered movie uses five denoised Cycles samples per frame. The editable file defaults to 24 samples for individual renders.

## Rebuild

The animation reads only this project's released scene, original café construction helpers and existing stereo master. Start in a clean working copy at the project root with Blender 5.2, Node 24 and FFmpeg 9. The following PowerShell commands regenerate the local animated edition. Put the original aside first if you have edited it. The render skips existing JPEG frames for recovery. If you change the animation, use a fresh scratch directory before rendering again.

```powershell
$blender = "$env:ProgramFiles\Blender Foundation\Blender 5.2\blender.exe"
& $blender -b --factory-startup 'delivery/Koi House.blend' --python-exit-code 1 -P motion/build.py
if ($LASTEXITCODE) { throw 'Scene build failed' }
foreach ($shot in 1..10) {
    & $blender -b --factory-startup 'animated/Night Rain.blend' --python-exit-code 1 -P motion/render.py -- $shot
    if ($LASTEXITCODE) { throw "Render failed on $shot" }
}
node motion/edit.mjs
node scripts/gcg-evidence.mjs run task-T08
```

The 2,376 frames under `.scratch/T08` include transition overlaps. The final movie uses 2,160 of those time positions. The saved scene contains the motion without external animation caches or scripts. The [inventory](index.json) identifies the scene, film and audio master by SHA-256.
