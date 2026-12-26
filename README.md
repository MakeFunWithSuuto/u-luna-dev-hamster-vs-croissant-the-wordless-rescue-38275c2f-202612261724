# The Butter-Pat Heist: Tiny Hamster, Giant Croissant, Impossibly Small Door

[![make.fun competition](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/MakeFunWithSuuto/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f-202612261724/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/MakeFunWithSuuto/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f-202612261724/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

![Tiny determined hamster hauling a colossal flaky croissant on a melting butter-pat sled toward a tiny arched cubby-hole](hamster_croissant.jpg)

A wordless storybook comedy illustration of a tiny, determined golden hamster leaning back with all its might to haul a colossal flaky bakery croissant across a sunlit wooden kitchen counter.

## Visual story at a glance

1. **The rescue origin (right):** The oversized croissant is being pulled off a wooden breadboard right beside a resting serrated bread knife.
2. **The comic mechanism (center):** Balanced atop a squished, melting pat of yellow butter acting as a makeshift greasy sled, leaving flaky golden pastry crumbs across the butcher-block counter.
3. **The tiny strain (center-left):** Both tiny pink front paws clamp onto the croissant's curled tip, chubby cheeks puffed tight, brows furrowed, hind feet bracing against the wood grain.
4. **The silent punchline (far left):** Directly behind the hamster sits a tiny arched baseboard hideout with a neat blue-striped welcome mat — hilariously a fraction of the croissant's size, promising an inevitable comedic jam at the doorway.
5. **Strictly wordless:** Zero speech bubbles, captions, labels, or sound-effect lettering anywhere in the frame.

## Files

- `main.py`: Deterministic Python 3.13 (stdlib-only) entrypoint that validates the bundled image (SHA-256, JPEG markers, 1024×1024 dimensions, <= 1 MiB) and writes it atomically to `/output/entry.png`.
- `hamster_croissant.jpg`: 1024×1024 picture-book illustration (827,510 bytes, well under the 1 MiB gate).
- `dossier.json` and `screenshots/entry.jpg`: Review metadata and preview copy.

## Usage

```bash
python3.13 -P -s main.py
```
