"""AION Design System – reusable components built on aion_helpers."""
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from aion_helpers import (rect, line, oval, text, title, neon_divider, glow_ring,
                          add_glow, add_soft_shadow, set_corner_radius, gradient_fill,
                          rgb, C, SW, SH)


# ----------------------------------------------------------------- 1. KPI Card V2
def kpi_card(slide, x, y, w, h, value, label, accent="00D9FF"):
    card = rect(slide, x, y, w, h, fill="081A48", line=accent, lw=1.4,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10, line_alpha=0.85)
    add_glow(card, accent, 12, 0.40)
    text(slide, x + 0.18, y + h * 0.20, w - 0.36, h * 0.45,
         [{"t": value, "size": 30, "color": accent, "font": "Bebas Neue", "spacing": 0.5}],
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
    text(slide, x + 0.2, y + h * 0.62, w - 0.4, h * 0.32,
         [{"t": label, "size": 9.5, "color": "B8C5E0", "font": "Inter"}],
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
    return card


# ----------------------------------------------------------------- 2. Glow Frame KPI Small (cut corner)
def glow_frame_small(slide, x, y, w, h, value, label, accent="00D9FF"):
    card = rect(slide, x, y, w, h, fill="071C4D", line=accent, lw=1.3,
                shape=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    try:
        card.adjustments[0] = 0.0
        card.adjustments[1] = 0.22
    except Exception:
        pass
    add_glow(card, accent, 10, 0.35)
    text(slide, x + 0.16, y + 0.12, w - 0.32, h * 0.4,
         [{"t": label.upper(), "size": 8.5, "color": "B8C5E0", "font": "Inter", "spacing": 1.0}])
    text(slide, x + 0.16, y + h * 0.42, w - 0.32, h * 0.5,
         [{"t": value, "size": 22, "color": accent, "font": "Bebas Neue", "spacing": 0.5}])
    return card


# ----------------------------------------------------------------- 3. Glow Card Large
def glow_card_large(slide, x, y, w, h, number, heading, accent="A35BFF"):
    card = rect(slide, x, y, w, h, fill="081A48", line=accent, lw=1.4,
                shape=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    try:
        card.adjustments[0] = 0.14
        card.adjustments[1] = 0.0
    except Exception:
        pass
    add_glow(card, accent, 14, 0.4)
    text(slide, x + 0.22, y + 0.22, w - 0.44, 0.5,
         [{"t": number, "size": 30, "color": accent, "font": "Bebas Neue"}])
    text(slide, x + 0.22, y + h - 1.0, w - 0.44, 0.8,
         [{"t": heading, "size": 14, "color": "FFFFFF", "font": "Inter", "bold": True}],
         anchor=MSO_ANCHOR.BOTTOM)
    return card


# ----------------------------------------------------------------- 4. Data Table Component
def data_table(slide, x, y, w, headers, rows, col_w=None, row_h=0.42,
               header_color="255D92", rowA="7E91BA", rowB="9A83C1"):
    ncol = len(headers)
    if col_w is None:
        col_w = [w / ncol] * ncol
    container = rect(slide, x - 0.06, y - 0.06, w + 0.12, row_h * (len(rows) + 1) + 0.12,
                     fill="071C4D", line="00D9FF", lw=1.0, line_alpha=0.5,
                     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    add_glow(container, "00D9FF", 8, 0.25)
    # header
    cx = x
    for i, htxt in enumerate(headers):
        rect(slide, cx, y, col_w[i], row_h, fill=header_color, line="FFFFFF",
             lw=0.5, line_alpha=0.25)
        text(slide, cx + 0.1, y, col_w[i] - 0.2, row_h,
             [{"t": htxt, "size": 10.5, "color": "FFFFFF", "font": "Inter", "bold": True}],
             anchor=MSO_ANCHOR.MIDDLE)
        cx += col_w[i]
    # rows
    for ri, row in enumerate(rows):
        ry = y + row_h * (ri + 1)
        fillc = rowA if ri % 2 == 0 else rowB
        cx = x
        for ci, cell in enumerate(row):
            rect(slide, cx, ry, col_w[ci], row_h, fill=fillc, fill_alpha=0.85,
                 line="FFFFFF", lw=0.4, line_alpha=0.18)
            text(slide, cx + 0.1, ry, col_w[ci] - 0.2, row_h,
                 [{"t": str(cell), "size": 10, "color": "0B1220", "font": "Inter"}],
                 anchor=MSO_ANCHOR.MIDDLE)
            cx += col_w[ci]
    return container


# ----------------------------------------------------------------- 5. Technical Specification Table (dark minimal)
def tech_spec_table(slide, x, y, w, rows, row_h=0.4, label_w=None,
                    title_txt=None):
    if label_w is None:
        label_w = w * 0.6
    yy = y
    if title_txt:
        text(slide, x, yy, w, 0.32,
             [{"t": title_txt.upper(), "size": 10, "color": "00D9FF", "font": "Inter",
               "bold": True, "spacing": 1.2}])
        yy += 0.42
    for i, (k, v) in enumerate(rows):
        text(slide, x, yy, label_w, row_h,
             [{"t": k, "size": 10.5, "color": "B8C5E0", "font": "Inter"}],
             anchor=MSO_ANCHOR.MIDDLE)
        text(slide, x + label_w, yy, w - label_w, row_h,
             [{"t": v, "size": 11, "color": "00D9FF", "font": "Inter", "bold": True}],
             align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
        line(slide, x, yy + row_h, x + w, yy + row_h, color="4CCBFF", w=0.5, alpha=0.18)
        yy += row_h
    return yy


# ----------------------------------------------------------------- 6. Comparison Cards
def comparison_card(slide, x, y, w, h, tag, heading, body, bullets, metric_label,
                    metric_value, accent="00D9FF", tag_color="00D9FF"):
    card = rect(slide, x, y, w, h, fill="071C4D", line=accent, lw=1.4,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04, line_alpha=0.8)
    add_glow(card, accent, 12, 0.35)
    # tag pill top-right
    pill_w = 1.25
    pill = rect(slide, x + w - pill_w - 0.18, y + 0.18, pill_w, 0.3, fill=None,
                line=tag_color, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    text(slide, x + w - pill_w - 0.18, y + 0.18, pill_w, 0.3,
         [{"t": tag.upper(), "size": 8, "color": tag_color, "font": "Inter", "bold": True,
           "spacing": 0.8}], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(slide, x + 0.22, y + 0.2, w - pill_w - 0.5, 0.5,
         [{"t": heading, "size": 15, "color": "FFFFFF", "font": "Inter", "bold": True}])
    text(slide, x + 0.22, y + 0.72, w - 0.44, 0.7,
         [{"t": body, "size": 9.5, "color": "B8C5E0", "font": "Inter"}], sp_after=2)
    # bullets
    by = y + 1.45
    for b in bullets:
        oval(slide, x + 0.32, by + 0.1, 0.04, fill=accent)
        text(slide, x + 0.46, by - 0.02, w - 0.7, 0.4,
             [{"t": b, "size": 9.5, "color": "FFFFFF", "font": "Inter"}])
        by += 0.36
    # metric footer
    line(slide, x + 0.22, y + h - 0.75, x + w - 0.22, y + h - 0.75,
         color=accent, w=0.6, alpha=0.4)
    text(slide, x + 0.22, y + h - 0.62, w * 0.6, 0.5,
         [{"t": metric_label.upper(), "size": 8, "color": "B8C5E0", "font": "Inter",
           "spacing": 0.8}], anchor=MSO_ANCHOR.MIDDLE)
    text(slide, x + w - w * 0.45 - 0.22, y + h - 0.66, w * 0.45, 0.55,
         [{"t": metric_value, "size": 18, "color": accent, "font": "Bebas Neue"}],
         align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    return card


# ----------------------------------------------------------------- 7. Financial Dashboard mini cards
def fin_card(slide, x, y, w, h, value, label, accent="00D9FF"):
    card = rect(slide, x, y, w, h, fill="081A48", line=accent, lw=1.1,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12, line_alpha=0.7)
    add_glow(card, accent, 8, 0.3)
    text(slide, x + 0.12, y + 0.12, w - 0.24, h * 0.55,
         [{"t": value, "size": 21, "color": accent, "font": "Bebas Neue", "spacing": 0.4}],
         anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.LEFT)
    text(slide, x + 0.14, y + h * 0.6, w - 0.28, h * 0.36,
         [{"t": label, "size": 8.5, "color": "B8C5E0", "font": "Inter"}])
    return card


# ----------------------------------------------------------------- 8. Horizontal Roadmap Timeline
def roadmap_timeline(slide, x, y, w, nodes, milestone_idx=None):
    """nodes: list of (number, title, subtitle). milestone_idx highlights one node."""
    n = len(nodes)
    cy = y + 0.5
    line(slide, x, cy, x + w, cy, color="00D9FF", w=1.6, alpha=0.5)
    gap = w / (n - 1) if n > 1 else 0
    for i, (num, ttl, sub) in enumerate(nodes):
        nx = x + gap * i
        is_m = (i == milestone_idx)
        r = 0.30 if is_m else 0.24
        col = "C34CFF" if is_m else "00D9FF"
        o = oval(slide, nx, cy, r, fill="071C4D", line=col, lw=2.0)
        add_glow(o, col, 10, 0.6 if is_m else 0.4)
        text(slide, nx - r, cy - r, 2 * r, 2 * r,
             [{"t": str(num), "size": 13, "color": col, "font": "Bebas Neue"}],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        text(slide, nx - gap * 0.45, cy + 0.42, gap * 0.9, 0.4,
             [{"t": ttl, "size": 9.5, "color": "FFFFFF", "font": "Inter", "bold": True}],
             align=PP_ALIGN.CENTER)
        text(slide, nx - gap * 0.45, cy + 0.74, gap * 0.9, 0.4,
             [{"t": sub, "size": 8, "color": "B8C5E0", "font": "Inter"}],
             align=PP_ALIGN.CENTER)


# ----------------------------------------------------------------- 9. Vertical Process Timeline
def vertical_timeline(slide, x, y, h, steps, accent="00D9FF"):
    """steps: list of (number, title, body)."""
    n = len(steps)
    line(slide, x + 0.25, y, x + 0.25, y + h, color=accent, w=1.6, alpha=0.45)
    gap = h / n
    for i, (num, ttl, body) in enumerate(steps):
        cy = y + gap * i + gap * 0.35
        o = oval(slide, x + 0.25, cy, 0.22, fill="071C4D", line=accent, lw=1.8)
        add_glow(o, accent, 8, 0.5)
        text(slide, x + 0.03, cy - 0.22, 0.44, 0.44,
             [{"t": str(num), "size": 12, "color": accent, "font": "Bebas Neue"}],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        text(slide, x + 0.65, cy - 0.22, 4.0, 0.34,
             [{"t": ttl, "size": 11.5, "color": "FFFFFF", "font": "Inter", "bold": True}])
        text(slide, x + 0.65, cy + 0.06, 4.0, 0.6,
             [{"t": body, "size": 8.8, "color": "B8C5E0", "font": "Inter"}])


# ----------------------------------------------------------------- 10. Partner Logo Container
def partner_container(slide, x, y, w, h, logos, cols=4):
    card = rect(slide, x, y, w, h, fill="071C4D", line="A35BFF", lw=1.4,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03, line_alpha=0.7)
    add_glow(card, "A35BFF", 14, 0.35)
    rows = (len(logos) + cols - 1) // cols
    cw = (w - 0.5) / cols
    ch = (h - 0.5) / rows
    for i, lg in enumerate(logos):
        r = i // cols
        c = i % cols
        cx = x + 0.25 + cw * c
        cy = y + 0.25 + ch * r
        slot = rect(slide, cx + 0.08, cy + 0.08, cw - 0.16, ch - 0.16, fill="081A48",
                    line="00D9FF", lw=0.7, line_alpha=0.4,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
        text(slide, cx + 0.08, cy + 0.08, cw - 0.16, ch - 0.16,
             [{"t": lg, "size": 12, "color": "FFFFFF", "font": "Inter", "bold": True,
               "spacing": 1.0}], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    return card


# ----------------------------------------------------------------- 11. Light Macro Environment Cards
def macro_card(slide, x, y, w, h, icon, heading, body, dark=False):
    if dark:
        card = rect(slide, x, y, w, h, fill="071C4D", line="00D9FF", lw=1.3,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05, line_alpha=0.8)
        add_glow(card, "00D9FF", 12, 0.4)
        htext, btext, lock = "FFFFFF", "B8C5E0", "C34CFF"
    else:
        card = rect(slide, x, y, w, h, fill="FFFFFF", line="DCE3F0", lw=1.0,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
        add_soft_shadow(card, blur=14, dist=4, alpha=0.12)
        htext, btext, lock = "0B1220", "5A6B8C", "00D9FF"
    # icon chip
    chip = rect(slide, x + (w - 0.7) / 2, y + 0.28, 0.7, 0.7, fill=None,
                line=lock, lw=1.6, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
    text(slide, x + (w - 0.7) / 2, y + 0.28, 0.7, 0.7,
         [{"t": icon, "size": 22, "color": lock, "font": "Inter"}],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(slide, x + 0.2, y + 1.15, w - 0.4, 0.4,
         [{"t": heading.upper(), "size": 10.5, "color": htext, "font": "Inter", "bold": True,
           "spacing": 0.6}], align=PP_ALIGN.CENTER)
    text(slide, x + 0.25, y + 1.55, w - 0.5, h - 1.7,
         [{"t": body, "size": 9, "color": btext, "font": "Inter"}],
         align=PP_ALIGN.CENTER)
    return card


# ----------------------------------------------------------------- 12. Investment Path Cards
def investment_card(slide, x, y, w, h, tag, heading, sub, metrics, accent="00D9FF"):
    """metrics: list of (label, value)."""
    card = rect(slide, x, y, w, h, fill="071C4D", line=accent, lw=1.4,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03, line_alpha=0.8)
    add_glow(card, accent, 14, 0.38)
    text(slide, x + 0.24, y + 0.24, w - 0.48, 0.34,
         [{"t": tag.upper(), "size": 9, "color": accent, "font": "Inter", "bold": True,
           "spacing": 1.0}])
    text(slide, x + 0.24, y + 0.56, w - 0.48, 0.4,
         [{"t": heading, "size": 15, "color": "FFFFFF", "font": "Inter", "bold": True}])
    text(slide, x + 0.24, y + 0.98, w - 0.48, 0.6,
         [{"t": sub, "size": 9.5, "color": "B8C5E0", "font": "Inter"}])
    # 3D placeholder area
    ph = rect(slide, x + 0.24, y + 1.6, w - 0.48, h - 3.0, fill="081A48",
              line=accent, lw=0.8, line_alpha=0.4,
              shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    text(slide, x + 0.24, y + 1.6, w - 0.48, h - 3.0,
         [{"t": "[  3D ASSET PLACEHOLDER  ]", "size": 10, "color": "4CCBFF",
           "font": "Inter", "spacing": 1.0}], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # metrics footer
    mw = (w - 0.48) / len(metrics)
    my = y + h - 1.0
    for i, (lbl, val) in enumerate(metrics):
        mx = x + 0.24 + mw * i
        m = rect(slide, mx + 0.04, my, mw - 0.08, 0.75, fill="081A48", line=accent,
                 lw=0.8, line_alpha=0.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
        text(slide, mx + 0.04, my + 0.06, mw - 0.08, 0.3,
             [{"t": lbl.upper(), "size": 7, "color": "B8C5E0", "font": "Inter",
               "spacing": 0.5}], align=PP_ALIGN.CENTER)
        text(slide, mx + 0.04, my + 0.32, mw - 0.08, 0.4,
             [{"t": val, "size": 15, "color": accent, "font": "Bebas Neue"}],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    return card


# ----------------------------------------------------------------- 13. Sidebar Light Layout
def sidebar_light(slide, section_title, sidebar_frac=0.2):
    sw = SW * sidebar_frac
    side = rect(slide, 0, 0, sw, SH, fill="03153E")
    glow_ring(slide, sw / 2, 1.1, 0.45)
    text(slide, 0.1, 2.2, sw - 0.2, 0.5,
         [{"t": "AION", "size": 26, "color": "4CCBFF", "font": "Bebas Neue", "spacing": 2.0}],
         align=PP_ALIGN.CENTER)
    text(slide, 0.1, 2.7, sw - 0.2, 0.3,
         [{"t": "DATA CENTERS", "size": 9, "color": "B8C5E0", "font": "Inter", "spacing": 2.5}],
         align=PP_ALIGN.CENTER)
    text(slide, 0.2, SH - 1.0, sw - 0.4, 0.8,
         [{"t": section_title.upper(), "size": 11, "color": "00D9FF", "font": "Inter",
           "bold": True, "spacing": 1.0}], anchor=MSO_ANCHOR.BOTTOM)
    return sw
