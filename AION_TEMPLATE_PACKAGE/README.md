# AION Design System — PowerPoint Template v2

A reusable, fully editable **16:9 PowerPoint design system** for AION Data Centers
investor / infrastructure decks. This is **not** a finished presentation — it is a
**template kit**: master-style layouts, reusable components, vector assets and design
rules you duplicate and re-fill to generate new, on-brand AION presentations.

> **v2.1** adds elements adapted from the *AION 21 – 300 MW Hyperscale* deck:
> a gradient "AION" wordmark, an **isometric data-center render**, **tech corner
> brackets**, a **hub-and-spoke advisory network**, a **donut chart**, a **risk-matrix
> quadrant**, and an **icon-chip CapEx grid** — plus 4 new layout slides
> (Unit Economics, CapEx Architecture, Risk Diagnostics, Ecosystem).

```
AION_TEMPLATE_PACKAGE/
├── AION_Design_System_Template_v2.pptx   ← the editable template (17 slides)
├── assets/                                ← standalone SVG vector assets
│   ├── network_polygon_top_right.svg
│   ├── network_polygon_bottom_left.svg
│   ├── plus_pattern_cyan_purple.svg
│   ├── floor_grid.svg
│   ├── wave_background.svg
│   ├── glow_ring_logo_placeholder.svg
│   ├── neon_divider.svg
│   └── isometric_datacenter.svg
├── documentation/
│   └── AION_Template_Guide.pdf            ← printable style guide
├── build_deck.py / aion_components.py / aion_helpers.py / make_svgs.py
└── README.md
```

> **Regenerating:** `python3 make_svgs.py && python3 build_deck.py`
> (requires `python-pptx`; SVG previews use `cairosvg`).

---

## 1. Color Palette

| Role | Hex | Notes |
|------|-----|-------|
| **Dark Navy** | `#03153E` `#041B4D` `#071C4D` `#0B234F` | slide backgrounds, gradients |
| **Cyan Neon** | `#00D9FF` `#28D8FF` `#4CCBFF` | primary accent, borders, KPIs |
| **Purple Neon** | `#A35BFF` `#C34CFF` `#D14EFF` | secondary accent, "hold/premium" routes |
| **Green Accent** | `#18F4D2` | margins / positive metrics only |
| **Card Fill** | `#081A48` `#071C4D` | dark card backgrounds |
| **Light BG** | `#F5F7FB` `#FFFFFF` | light slides (macro / investment) |
| **Text Dark** | `#0B1220` | text on light slides |
| **Text Light** | `#FFFFFF` `#B8C5E0` | headings / muted body on dark |
| **Table** | header `#255D92`, rows `#7E91BA` / `#9A83C1` | data tables |

**Rule:** never use more than **two** accent colors on a single card. Pair cyan + purple
for neon glow; reserve green for positive financial metrics.

## 2. Typography

| Level | Font (fallback) | Size | Use |
|-------|-----------------|------|-----|
| Display | **Bebas Neue** (Oswald / Arial Narrow) | 48–80 pt | cover, closing, section titles |
| H1 Section | Bebas Neue | 26–30 pt | slide headings |
| H2 Card | **Inter** Bold (Montserrat / Arial) | 15–18 pt | card titles |
| Body | Inter | 10–11 pt | paragraphs |
| Caption | Inter | 8–9 pt | labels |
| Eyebrow | Inter Bold, +200 tracking | 10 pt | section kickers |

Install **Bebas Neue** and **Inter** before editing so display text renders correctly.
If a machine lacks them, PowerPoint falls back to Oswald/Arial Narrow and Montserrat/Arial.

## 3. Using the Master Layouts

The deck ships 17 layout archetypes + 4 design-system reference slides (21 total). Each
slide is self-contained and built from reusable shapes, so **duplicate the slide closest
to your need** (right-click → *Duplicate Slide*) and replace placeholder text.

| # | Slide | When to use |
|---|-------|-------------|
| 01 | Cover (gradient wordmark + corner brackets) | title slide |
| 02 | Section Divider (dark) | chapter breaks |
| 03 | KPI Dashboard | "at a glance" metrics |
| 04 | Macro Environment (light) | market context, 3 cards + CTA |
| 05 | Strategic Options (dark) | two comparison routes |
| 06 | Project Case Study (isometric render) | render + spec table + roadmap |
| 07 | Edge Modular (light) | numbered list + vertical timeline |
| 08 | Financial Dashboard | mini-card grids + note |
| 09 | Unit Economics (donut) | revenue engine + OPEX donut + yields |
| 10 | CapEx Architecture | icon-chip cost grid + total pill |
| 11 | Investment Structure (light) | two pathway cards |
| 12 | Risk Diagnostics | impact/mitigation quadrant matrix |
| 13 | Strategic Partners | logo container |
| 14 | Ecosystem / Advisory Network | hub-and-spoke diagram |
| 15 | Partner Cards | logo + description rows |
| 16 | Dark Table Layout | comparison table + side KPIs |
| 17 | Thank You / Closing | final slide |
| 18 | **Component Library** | reference of every component |
| 19 | **Color Palette** | reference |
| 20 | **Typography** | reference |
| 21 | **Usage Rules** | do / don't |

Keep the **0.55 in safe margin** on every edge (already used throughout).

## 4. Duplicating Cards & Components

Every card is a group of native shapes (rounded rectangle + neon outline + glow +
text boxes). To reuse one:

1. Click the card's container, **Ctrl/Cmd-drag** to copy, or copy from the
   *Component Library* slide (14).
2. Edit text in place — text never sits outside its box; keep it that way.
3. To recolor: change the shape **outline** and the value text to one accent
   (`#00D9FF`, `#A35BFF`, `#18F4D2`, …) and keep the fill `#081A48`/`#071C4D`.
4. The neon look = **outline color + Shape Effects ▸ Glow** (same color, ~8–14 pt,
   55% transparency). Do **not** add drop shadows on dark slides.

Components included: KPI Card V2, Glow Frame KPI Small, Glow Card Large, Data Table,
Technical Spec Table, Comparison Cards, Financial Mini Cards, Horizontal Roadmap,
Vertical Process Timeline, Partner Logo Container, Macro Cards (light + dark),
Investment Path Cards, Sidebar Light layout — **plus v2.1:** Gradient Wordmark,
Isometric Data-Center Render, Tech Corner Brackets, Hub-and-Spoke Network, Donut Chart,
Risk-Matrix Quadrant, Icon-Chip CapEx Grid.

All v2.1 components live in `aion_extra.py`; the originals in `aion_components.py`.
The donut uses native PowerPoint **PIE** shapes (drag a wedge to re-segment); the
isometric render and slabs are editable **freeform** vectors (recolor the outline to
re-theme). The gradient wordmark is real character-level gradient fill — edit the text
and the gradient follows.

## 5. Tables & Timelines

- **Data Table** — header `#255D92`, alternating rows `#7E91BA` / `#9A83C1`, thin
  white 18–25% borders, cyan glow container. Add rows by copying a row pair.
- **Technical Spec Table** — borderless dark list; label in muted `#B8C5E0`, value
  right-aligned cyan bold, 0.5 pt cyan separators at 18% opacity.
- **Horizontal Roadmap** — central neon line, numbered circle nodes; the **RTB
  milestone** node is enlarged and purple with stronger glow. Copy a node group to
  add steps and re-space evenly.
- **Vertical Timeline** — right-column execution path; vertical neon line, numbered
  nodes, title + body per step.

## 6. Vector Assets (SVG)

The `assets/` SVGs are standalone, editable backgrounds you can drop into PowerPoint
(*Insert ▸ Picture* — PowerPoint keeps SVG vector) or open in Illustrator/Figma. In the
template these patterns are also rebuilt as **native PowerPoint shapes** so they stay
crisp and editable without external files. Keep pattern opacity low (10–25%) so they
never compete with content.

## 7. Consistency Rules (summary)

**Do:** keep ≥0.55 in margins · navy for dark / `#F5F7FB` for light · cyan+purple glow ·
duplicate components · text inside boxes · Bebas display + Inter body.

**Don't:** overlap cards or glows · stretch logos / use raster screenshots · mix >2
accents per card · place text outside shapes · use drop shadows on dark slides · change
the core palette hex values.

See slide 17 (Usage Rules) and `documentation/AION_Template_Guide.pdf` for the full guide.
