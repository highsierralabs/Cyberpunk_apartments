# Night Shift at Koi House

**[Download Night Shift.mp4](delivery/Night%20Shift.mp4) and open it in your video player.** 90 seconds · 1080p · 24 fps · stereo

At the corner of a rain-soaked block, a pink koi hangs over a coffee shop that never closes. Follow the umbrella past the window, watch Emi pour a flat white, then climb the teal stairs to the laundry lines and water tanks above the café.

[![The whole corner in the rain, with the pink koi above an amber café and a teal staircase to the right](docs/screenshots/hero.jpg)](delivery/stills/10-Hero.png)

| | |
|---|---|
| [![A lone umbrella crossing the reflected café lights](docs/screenshots/gutter.jpg)](delivery/stills/01-Gutter.png) | [![Emi pouring from a steel jug beside a red espresso machine](docs/screenshots/barista.jpg)](delivery/stills/03-Barista.png) |
| [![A window table, headphones and the view across the road](docs/screenshots/inside.jpg)](delivery/stills/04-Inside.png) | [![Layered pink scales, long whiskers and rings of light](docs/screenshots/koi.jpg)](delivery/stills/05-Koi.png) |
| [![Two flights of lit treads beside a floating citrus soda bottle](docs/screenshots/stair.jpg)](delivery/stills/06-Stair.png) | [![A wet roof with two cisterns, a dish and a service lamp](docs/screenshots/rooftop.jpg)](delivery/stills/09-Rooftop.png) |

## What to look for

- **The same umbrella twice.** Watch it pass on the pavement, then find it again from the other side of the glass.
- **A night shift in miniature.** Look for the menu, a name badge, the stacked cups and the fern in the foam.
- **Two projections.** The koi breaks into scales and scan lines. Across the stairs a little citrus bottle floats over its own emitter.
- **The homes above.** Numbered doors, utility meters, lanterns and planters lead up to the roof.
- **Sound through glass.** The voices come forward inside. Back on the stairs, the rain and traffic take over.
- **Ten full-size photographs.** Select any picture above for the 4K PNG. The other three views are [the window](delivery/stills/02-Window.png), [the landing](delivery/stills/07-Landing.png) and [the balcony](delivery/stills/08-Balcony.png).
- **One editable set.** [Open Koi House.blend](delivery/Koi%20House.blend) to explore the lights, materials and ten camera positions.

## The last shot

![The film pulls back from the koi to show the wet intersection](docs/screenshots/pullback.gif)

A silent excerpt of the final pullback. In the film the view rests on the full corner for another ten seconds.

## Good to know

- The film plays offline in a player that supports H.264 and AAC. The rain and characters are posed in the photographs. The movement comes from the dissolves and final zoom.
- Open the scene in Blender 5.2. The camera view starts in solid shading for editing. Press **F12** for the finished lighting and glow. The apartments have closed doors and façades.
- Checked locally on Windows. Listening on speakers or headphones and playback on other devices remain unverified. See [known limits](docs/BUILD.md#known-limits).

## Under the hood

Blender Cycles renders the same model from ten cameras. FFmpeg combines those images and the [stereo field-recording mix](sound/mix.flac). See the [build and checks](docs/BUILD.md), [design](architecture.md) and [run log](docs/RUN_LOG.md).

## Build cost

Built 15–16 December 2026 with go-codex-go. Figures through 00:49:41 UTC, before final verification and tagging.

| | |
|---|---|
| Time | 79 minutes elapsed, 68 active |
| Operator | Four questions answered and one design approval. No later intervention. |
| Agents | gpt-6.3-astra coordinated four workers on the same model. Claude Code reported claude-opus-5-5 for both review rounds. |
| Output | 177,237 output tokens across 444 recorded Codex API responses |
| Metered cost | Not metered |

See the [breakdown by stage and agent](docs/BUILD.md#build-cost).

## License

No licence has been chosen for this repository yet. The recordings have their own [credits and reuse terms](THIRD_PARTY.md).
