---
name: fibonacci-color-palette
description: Generate harmonious, mathematically balanced UI color palettes from a single brand Hue using Fibonacci numbers in HSB color space (5, 55, 89, 100) and a +144° golden-angle accent rotation. Use when designing new UI themes, branding, CSS/Tailwind token systems, or fixing harsh black-and-white contrast in web and mobile apps.
license: MIT
metadata:
  author: meaydino
  version: "1.0.0"
  category: frontend-design
---

# Fibonacci HSB Color Palette System

Build a cohesive, designer-grade UI color system from **one base Hue (`H°`, 0–360)** using Fibonacci numbers (`5, 55, 89, 100`) for Saturation (`S`) and Brightness (`B`) in the **HSB/HSV** color model, plus a **`+144°` hue rotation** for a single high-impact accent color.

---

## 1. Core Formula (Light Mode)

Start with any brand base Hue `H` (`0°`–`359°`):

| Role | Hue (`H`) | Saturation (`S`) | Brightness (`B`) | Purpose |
| --- | --- | :---: | :---: | --- |
| **Background (`surface`)** | `H` | `5%` | `100%` | Airy, brand-tinted canvas instead of flat `#FFFFFF` or cold gray |
| **Elevated Surface (`card`)** | `H` | `0%`–`2%` | `100%` | Pure `#FFFFFF` cards resting cleanly on the `5%` tinted background |
| **Subtle Border (`border`)** | `H` | `13%` | `94%` | Harmonious hairline borders and dividers |
| **Primary (`primary`)** | `H` | `55%` | `89%` | Brand highlights, graphics, charts, active icons |
| **Text / Ink (`on-surface`)** | `H` | `89%` | `55%` *(or `29%–42%` for WCAG AAA)* | Swapped `(S, B)` Fibonacci pair — rich tinted ink instead of harsh `#000000` |
| **Muted Text (`on-surface-variant`)** | `H` | `34%` | `48%` | Secondary copy, captions, metadata |
| **Accent (`accent`)** | `(H + 144°) mod 360°` | `55%` | `89%` | **Use sparingly** — primary CTA button, active indicator, single focal point |

> **Why `+144°`?** `144` is a Fibonacci number and sits close to the golden angle (`137.5°`), producing a warm/cool high-contrast complement that naturally draws the user's eye to the primary CTA without clashing with the monochrome base.

---

## 2. Dark / Studio Mode Adaptation

When a section or app uses a dark studio canvas, keep the exact same Hue `H` and Accent `(H + 144°)`:

| Role | Hue (`H`) | Saturation (`S`) | Brightness (`B`) | Purpose |
| --- | --- | :---: | :---: | --- |
| **Dark Canvas (`primary-dark`)** | `H` | `89%` | `13%` | Deep brand-tinted studio background (replaces flat `#000000`) |
| **Dark Elevated Surface** | `H` | `89%` | `21%` | Cards, panels, modals on dark sections |
| **Dark Border** | `H` | `55%` | `34%` | Crisp, subtle structural outlines |
| **Dark Body Text** | `H` | `8%` | `96%` | Soft off-white tinted with `H` |
| **Accent CTA** | `(H + 144°) mod 360°` | `55%` | `89%` | Same golden-angle accent pops effortlessly on dark surfaces |

---

## 3. Worked Examples

### Example A — Indigo (`H = 250°`, Classic Fibonacci Reference)
- Background (`250°, 5%, 100%`): `#F4F2FF`
- Primary (`250°, 55%, 89%`): `#7B66E3`
- Text (`250°, 89%, 55%`): `#240F8C`
- Accent (`34°, 55%, 89%`): `#E3AD66` (Warm Golden Amber)

### Example B — Industrial Petrol-Teal (`H = 193°`, B2B SaaS / Hardware)
- Background (`193°, 5%, 100%`): `#F2FCFF`
- Border (`193°, 13%, 94%`): `#D4EAF0`
- Primary (`193°, 84%, 36%` / brand lock): `#0F4C5C`
- Text (`193°, 87%, 25%` — WCAG AAA): `#083440`
- Dark Studio (`193°, 86%, 11%`): `#04171D`
- Accent (`34°` warm golden-amber): `#E3AD66`

---

## 4. Implementation Rules (Mandatory)

1. **Accent Restraint (90 / 8 / 2 Rule):** Reserve `--color-accent` exclusively for the primary CTA pill/button, active progress indicator, and at most one focal badge per viewport. Overusing the accent destroys visual hierarchy.
2. **Contrast Check (WCAG AA/AAA):** Yellow/cyan/green hues at `B = 55%` can fail contrast on light backgrounds. When `H` is between `45°` and `200°`, darken the **Text (`on-surface`)** brightness to `21%–34%` (the next Fibonacci steps down from `55%`) so body text always exceeds `7:1` contrast.
3. **Never Mix Raw Grays:** Avoid un-tinted `gray-900` or pure `#000000` next to Fibonacci surfaces; derive borders and muted copy from the same Hue `H`.
4. **Emit Clean CSS / Tailwind v4 Tokens:**

```css
@theme {
  --color-surface: #f2fcff;
  --color-surface-container-low: #ffffff;
  --color-surface-border: #d4eaf0;

  --color-on-surface: #083440;
  --color-on-surface-variant: #466b75;

  --color-primary: #0f4c5c;
  --color-primary-container: #186478;
  --color-primary-dark: #04171d;

  --color-accent: #e3ad66;
  --color-accent-hover: #d69a4c;
  --color-accent-ink: #071f26;
}
```
