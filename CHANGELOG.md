# Changelog

## 1.0.1

- Restored default Minimal readable line width (`40rem`) and centering behavior by removing custom `--line-width` / `--file-line-width` overrides.
- Removed the redundant wide-line toggle from Style Settings.
- Stripped upstream `@settings` blocks during build so Style Settings displays a single `rvs-style` panel.

## 1.0.0

- Initial release built on Minimal `9.1.4` (`src/minimal-base.css` + `src/rvs-delta.css`).
- Added two dark color schemes: **Graphite** (`铅灰 · 工作日`) and **Sage** (`松烟 · 休息日`).
- Added CJK-friendly typography stack (`Noto Sans SC` UI, `Noto Serif SC` reading body, `JetBrains Mono` / `Cascadia Mono` / `Consolas` monospace), modular heading scale, and 8pt spacing tokens.
- Added 4-layer surface hierarchy with hairline borders and top highlights, unified `180ms` transitions, and `prefers-reduced-motion` support.
