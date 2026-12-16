# Night Rain at Koi House

**[Watch the animated film · Night Rain.mp4](animated/Night%20Rain.mp4)** · **[Open the animated Blender scene](animated/Night%20Rain.blend)**

90 seconds · 1080p · 24 fps · stereo · 91 MB. On GitHub, choose **Download raw file** to save the film.

Rain splashes into the gutter as Nao checks a phone under the umbrella. Inside Koi Coffee, Emi pours a flat white while two regulars share a pastry. Above the windows, a pink koi swims in place.

[![The whole corner in the rain, with the pink koi above an amber café and a teal staircase to the right](docs/screenshots/hero.jpg)](delivery/stills/10-Hero.png)

| | |
|---|---|
| [![A lone umbrella crossing the reflected café lights](docs/screenshots/gutter.jpg)](delivery/stills/01-Gutter.png) | [![Emi pouring from a steel jug beside a red espresso machine](docs/screenshots/barista.jpg)](delivery/stills/03-Barista.png) |
| [![A window table, headphones and the view across the road](docs/screenshots/inside.jpg)](delivery/stills/04-Inside.png) | [![Layered pink scales, long whiskers and rings of light](docs/screenshots/koi.jpg)](delivery/stills/05-Koi.png) |
| [![Two flights of lit treads beside a floating citrus soda bottle](docs/screenshots/stair.jpg)](delivery/stills/06-Stair.png) | [![A wet roof with two cisterns, a dish and a service lamp](docs/screenshots/rooftop.jpg)](delivery/stills/09-Rooftop.png) |

## What to look for

- **The same umbrella twice.** Find Nao on the corner, then look through the café window from the other side.
- **A night shift in miniature.** Look for the menu, a name badge, the stacked cups and the fern in the foam.
- **Two projections.** A wave travels down the koi’s body to its tail. Across the stairs a citrus bottle spins above the YUZU sign.
- **The homes above.** Numbered doors, utility meters, lanterns and planters lead up to the roof.
- **Sound through glass.** The voices come forward inside. Back on the stairs, the rain and traffic take over.
- **Ten full-size photographs.** Select a picture above for the original 4K PNG. The other three views are [the window](delivery/stills/02-Window.png), [the landing](delivery/stills/07-Landing.png) and [the balcony](delivery/stills/08-Balcony.png).

## The last shot

[![The camera pulls back from the café to reveal the koi, stairs and wet intersection](docs/screenshots/night-rain.gif)](animated/Night%20Rain.mp4)

A silent excerpt from the animated film. After the pullback, the camera holds for ten seconds while the rain falls and the holograms keep moving.

## Good to know

- The film plays offline in a player that supports H.264 and AAC.
- Open the scene in Blender 5.2. Press **Space** to preview the animation or **F12** to render the current frame with lighting and glow. The film adds dissolves and stereo sound to the ten camera moves.
- See the [animated edition guide](animated/README.md) for the shot list, animation controls and rebuild instructions.

## Original stills edition

The gallery above comes from [Night Shift.mp4](delivery/Night%20Shift.mp4), the original stills-based film. Its [Blender scene](delivery/Koi%20House.blend) is also available.

## Under the hood

Both editions use Blender Cycles and the same [stereo field-recording mix](sound/mix.flac). The [build and checks](docs/BUILD.md), [design](architecture.md) and [run log](docs/RUN_LOG.md) document the original release.

## Original release build cost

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

The original code, documentation, artwork and film are available under the [MIT License](LICENSE). Source recordings retain their [individual terms](THIRD_PARTY.md).
