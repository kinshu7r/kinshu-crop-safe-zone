# Crop Safe Zone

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
