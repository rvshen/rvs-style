# rvs-style

A calm, low-fatigue dark theme for Obsidian focused on long-form reading and CJK/Latin typography, built on top of [Minimal](https://github.com/kepano/obsidian-minimal) `9.1.4` (MIT).

![rvs-style preview](./screenshot.png)

## Features

- **Two Dark Skins** (switchable via the **Style Settings** plugin):
  - **Graphite (`铅灰 · 工作日`)**: Neutral slate-gray surfaces (`#1B1B1E` canvas, `#161618` sidebar, `#232326` cards) with muted cool-blue accent (`#7C95BB`).
  - **Sage (`松烟 · 休息日`)**: Warm forest-charcoal surfaces (`#151817` canvas, `#121514` sidebar, `#1E2321` cards) with sage green accent (`#91AC9E`).
- **Four-Layer Elevation**: Distinct depth between sidebar/ribbon (`L1`), canvas (`L0`), cards/callouts/code blocks (`L2`), and menus/modals (`L3`), separated by subtle hairlines and 1px top highlights.
- **Typography & Spacing**: UI sans-serif (`Noto Sans SC` / system sans), serif reading body (`Noto Serif SC` / `Songti SC` at `17px` / `1.9` line-height), tabular monospace figures, and an 8pt spacing scale.
- **Clean Editor Details**: Borderless tables with horizontal hairlines, subtle quote bars, top-accented callouts, list indentation guides, and custom checkboxes.
- **Focused Style Settings**: Consolidates theme controls into a single `rvs-style` panel (Skin, Top-level Folder Tint, Focus Mode, Motion).

> **Note:** Light mode is not customized and falls back to Minimal's default styling.

## Screenshots

### Graphite (`铅灰 · 工作日`)
![Graphite preview](./screenshots/graphite.png)

### Sage (`松烟 · 休息日`)
![Sage preview](./screenshots/sage.png)

## Build from Source

`theme.css` is generated from `src/minimal-base.css` and `src/rvs-delta.css`:

```bash
python scripts/build.py
python scripts/check.py
```

## Attribution & License

- Built on [Minimal Theme for Obsidian](https://github.com/kepano/obsidian-minimal) `9.1.4` by Steph Ango ([@kepano](https://github.com/kepano)), licensed under the [MIT License](https://github.com/kepano/obsidian-minimal/blob/master/LICENSE).
- `rvs-style` additions are licensed under the [MIT License](./LICENSE).
