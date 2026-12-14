"""Verify encoding, CSS structure, contrast ratios, and Style Settings IDs."""

import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "src")


def luminance(hex_color):
    h = hex_color.lstrip("#")
    channels = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    channels = [
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels
    ]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(fg, bg):
    a, b = luminance(fg), luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def read_text(path):
    return io.open(path, encoding="utf-8").read()


def main():
    problems = []

    files = [
        ("theme.css", os.path.join(ROOT, "theme.css")),
        ("src/rvs-delta.css", os.path.join(SRC, "rvs-delta.css")),
        ("src/minimal-base.css", os.path.join(SRC, "minimal-base.css")),
    ]
    for label, path in files:
        text = read_text(path)
        fffd = text.count("\ufffd")
        braces = text.count("{") - text.count("}")
        comments = text.count("/*") - text.count("*/")
        print(
            "%-20s U+FFFD %d  brace_diff %d  comment_diff %d"
            % (label, fffd, braces, comments)
        )
        if fffd or braces or comments:
            problems.append(label)

    delta = read_text(os.path.join(SRC, "rvs-delta.css"))
    skins = {
        "graphite": dict(
            bg="#1B1B1E",
            card="#232326",
            text="#E6E6E8",
            dim="#97979E",
            faint="#818186",
            accent="#7C95BB",
        ),
        "sage": dict(
            bg="#151817",
            card="#1E2321",
            text="#E4E8E5",
            dim="#9AA39D",
            faint="#72867C",
            accent="#91AC9E",
        ),
    }
    for name, v in skins.items():
        parts = []
        for key in ("text", "dim", "faint", "accent"):
            parts.append(
                "%s %.2f/%.2f"
                % (key, contrast(v[key], v["bg"]), contrast(v[key], v["card"]))
            )
        print("%-9s %s" % (name, "  ".join(parts)))
        if contrast(v["text"], v["bg"]) < 7:
            problems.append("text-contrast-" + name)
        if contrast(v["dim"], v["bg"]) < 4.5:
            problems.append("dim-contrast-" + name)

    settings = re.findall(r"^\s*id:\s*([a-z0-9-]+)", delta, re.M)
    dup = sorted({i for i in settings if settings.count(i) > 1})
    print("settings:", len(settings), "duplicates:", dup or "none")
    if dup:
        problems.append("dup-settings")

    print("status:", "PASS" if not problems else "FAIL: %s" % problems)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
