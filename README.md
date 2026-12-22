# Check vertical video safe zones with Crop Safe Zone

Check whether text, logos or subjects fit inside a custom export safe rectangle.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Provide width, height and top/right/bottom/left margins for the delivered frame. Each named box has x, y, w and h in pixels from the top left. Touching a margin is allowed. Supply your own safe rectangle for each platform and test in its actual preview.

## Fix a flagged caption

The bundled 1080 × 1920 example puts the caption box at `x=40`, `y=1560`. With the supplied margins it extends 60 px past the safe area's left edge and 40 px below its bottom edge. Without changing the box size, move it right 60 px and up 40 px to `x=100`, `y=1520`. Rerun the check to confirm zero overflow.

For your own edit, measure the full bounding box in exported-frame pixels, including outlines or shadows you want to keep visible. Check several frames if text or subjects move, and use the platform preview to choose what to measure. The sample margins demonstrate the tool and are illustrative.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "safe": [
    100,
    200,
    980,
    1620
  ],
  "boxes": [
    {
      "name": "headline",
      "passes": true,
      "overflow": {
        "left": 0,
        "top": 0,
        "right": 0,
        "bottom": 0
      }
    },
    {
      "name": "caption",
      "passes": false,
      "overflow": {
        "left": 60,
        "top": 0,
        "right": 0,
        "bottom": 40
      }
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
