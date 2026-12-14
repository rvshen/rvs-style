"""Build root theme.css from src/minimal-base.css and src/rvs-delta.css."""

import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "src")

PANEL = re.compile(r"/\*\s*@settings[\s\S]*?\*/")
KEEP_ID = "id: rvs-style"


def strip_foreign_panels(css):
    def repl(match):
        return match.group(0) if KEEP_ID in match.group(0) else ""

    return PANEL.sub(repl, css)


def main():
    base = io.open(os.path.join(SRC, "minimal-base.css"), encoding="utf-8").read()
    delta = io.open(os.path.join(SRC, "rvs-delta.css"), encoding="utf-8").read()

    raw = base.rstrip() + "\n\n" + delta
    out = strip_foreign_panels(raw)

    out_path = os.path.join(ROOT, "theme.css")
    io.open(out_path, "w", encoding="utf-8", newline="\n").write(out)

    before = len(PANEL.findall(raw))
    after = len(PANEL.findall(out))
    print(
        "theme.css",
        len(out.encode("utf-8")),
        "bytes",
        out.count("\n") + 1,
        "lines",
        "U+FFFD",
        out.count("\ufffd"),
        "brace_diff",
        out.count("{") - out.count("}"),
    )
    print("settings panels: %d -> %d" % (before, after))


if __name__ == "__main__":
    main()
