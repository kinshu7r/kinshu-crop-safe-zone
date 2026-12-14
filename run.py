"""Check whether text, logos or subjects fit inside a custom export safe rectangle."""
import argparse
import json
from pathlib import Path

def pixels(value):
    if type(value) is not int or value < 0:
        raise ValueError("dimensions and coordinates must be nonnegative whole pixels")
    return value


def run(data):
    width, height = pixels(data["width"]), pixels(data["height"])
    top, right, bottom, left = (pixels(data["margins"][side]) for side in ("top", "right", "bottom", "left"))
    if width <= left + right or height <= top + bottom:
        raise ValueError("margins leave no usable frame")
    results = []
    for box in data["boxes"]:
        x, y, w, h = (pixels(box[key]) for key in ("x", "y", "w", "h"))
        if w == 0 or h == 0:
            raise ValueError("boxes need positive width and height")
        excess = {"left": max(0, left - x), "top": max(0, top - y),
                  "right": max(0, x + w - width + right),
                  "bottom": max(0, y + h - height + bottom)}
        results.append({"name": box["name"], "passes": not any(excess.values()), "overflow": excess})
    return {"safe": [left, top, width - right, height - bottom], "boxes": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
