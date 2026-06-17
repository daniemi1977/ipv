"""AION Design System – v2.1 additions inspired by the AION 21 hyperscale deck:
gradient wordmark, isometric data-center render, tech corner brackets,
hub-and-spoke network, donut chart, risk matrix, icon-chip CapEx grid."""
import math
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from aion_helpers import (rect, line, oval, text, add_glow, set_line, no_line,
                          gradient_fill, rgb, C, SW, SH)


# ----------------------------------------------------------------- gradient text wordmark
def grad_text(slide, x, y, w, h, t, size=64, font="Bebas Neue", spacing=2.0,
              align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE,
              c1="A35BFF", c2="00D9FF", angle=0):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = t
    f = run.font
    f.size = Pt(size)
    f.name = font
    f.bold = False
    rPr = run._r.get_or_add_rPr()
    rPr.set("spc", str(int(spacing * 100)))
    # remove any existing fill
    for tag in ("a:noFill", "a:solidFill", "a:gradFill"):
        e = rPr.find(qn(tag))
        if e is not None:
            rPr.remove(e)
    grad = rPr.makeelement(qn("a:gradFill"), {})
    gsLst = grad.makeelement(qn("a:gsLst"), {})
    for pos, col in ((0, c1), (1, c2)):
        gs = grad.makeelement(qn("a:gs"), {"pos": str(int(pos * 100000))})
        gs.append(grad.makeelement(qn("a:srgbClr"), {"val": C.get(col, col)}))
        gsLst.append(gs)
    grad.append(gsLst)
    grad.append(grad.makeelement(qn("a:lin"), {"ang": str(int(angle * 60000)), "scaled": "1"}))
    # gradFill must precede a:latin etc. -> insert as first child of rPr
    rPr.insert(0, grad)
    return tb


# ----------------------------------------------------------------- tech corner brackets
def corner_brackets(slide, x, y, w, h, size=0.45, color="00D9FF", lw=2.0, alpha=0.8):
    s = size
    pts = [
        # top-left
        [(x, y + s), (x, y), (x + s, y)],
        # top-right
        [(x + w - s, y), (x + w, y), (x + w, y + s)],
        # bottom-left
        [(x, y + h - s), (x, y + h), (x + s, y + h)],
        # bottom-right
        [(x + w - s, y + h), (x + w, y + h), (x + w, y + h - s)],
    ]
    for a, b, cc in pts:
        line(slide, a[0], a[1], b[0], b[1], color=color, w=lw, alpha=alpha)
        line(slide, b[0], b[1], cc[0], cc[1], color=color, w=lw, alpha=alpha)


# ----------------------------------------------------------------- isometric data-center render
def iso_datacenter(slide, cx, cy, scale=1.0, layers=3):
    """Exploded isometric stack of slabs with server racks (native vectors)."""
    w = 2.6 * scale          # slab half-width footprint
    d = 1.3 * scale
    lift = 0.95 * scale
    cols = ["071C4D", "0B234F", "041B4D"]
    edge = ["00D9FF", "A35BFF", "4CCBFF"]
    for i in range(layers):
        oy = cy - i * lift
        # diamond (isometric square) top face
        top = [(cx, oy - d / 2), (cx + w / 2, oy), (cx, oy + d / 2), (cx - w / 2, oy)]
        slab = _poly(slide, top, fill=cols[i % 3], line=edge[i % 3], lw=2.2,
                     alpha=0.85, line_alpha=1.0)
        add_glow(slab, edge[i % 3], 10, 0.55)
        # server racks on top face (small diamonds)
        for gx in (-0.30, 0.0, 0.30):
            for gy in (-0.26, 0.0, 0.26):
                rx = cx + gx * w * 0.7
                ry = oy + gy * d * 0.7
                r = 0.11 * scale
                rk = [(rx, ry - r * 0.5), (rx + r, ry), (rx, ry + r * 0.5), (rx - r, ry)]
                _poly(slide, rk, fill=None, line=edge[i % 3], lw=1.0, line_alpha=0.75)
        # connecting vertical glow line between layers
        if i < layers - 1:
            line(slide, cx, oy, cx, oy - lift, color=edge[i % 3], w=1.2, alpha=0.55)


def _poly(slide, pts, fill=None, line=None, lw=1.0, alpha=None, line_alpha=None):
    # local coords in EMU (integers) with scale=1 -> full precision
    ept = [(int(Inches(px)), int(Inches(py))) for px, py in pts]
    fb = slide.shapes.build_freeform(ept[0][0], ept[0][1], scale=1.0)
    fb.add_line_segments(ept[1:], close=True)
    sp = fb.convert_to_shape()
    sp.shadow.inherit = False
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid()
        sp.fill.fore_color.rgb = rgb(fill)
        if alpha is not None:
            srgb = sp.fill.fore_color._xFill.find(qn("a:srgbClr"))
            if srgb is not None:
                srgb.append(srgb.makeelement(qn("a:alpha"), {"val": str(int(alpha * 100000))}))
    if line is None:
        no_line(sp)
    else:
        set_line(sp, line, lw, line_alpha)
    return sp


def add_glow_poly(slide, pts, color):
    pass  # glow on freeform optional; kept light for performance


# ----------------------------------------------------------------- hub-and-spoke network
def hub_spoke(slide, cx, cy, r, nodes, hub_label="AION"):
    """nodes: list of label strings placed radially around a glowing hub."""
    from aion_helpers import glow_ring
    n = len(nodes)
    bub_r = 0.62
    for i, lbl in enumerate(nodes):
        ang = -math.pi / 2 + i * (2 * math.pi / n)
        nx = cx + r * math.cos(ang)
        ny = cy + r * math.sin(ang)
        # spoke
        line(slide, cx + (bub_r * 0.0), cy, nx, ny, color="00D9FF", w=1.2, alpha=0.45)
    # redraw bubbles on top
    for i, lbl in enumerate(nodes):
        ang = -math.pi / 2 + i * (2 * math.pi / n)
        nx = cx + r * math.cos(ang)
        ny = cy + r * math.sin(ang)
        col = "00D9FF" if i % 2 == 0 else "A35BFF"
        b = oval(slide, nx, ny, bub_r, fill="071C4D", line=col, lw=1.6)
        add_glow(b, col, 9, 0.45)
        text(slide, nx - bub_r, ny - bub_r, 2 * bub_r, 2 * bub_r,
             [{"t": lbl, "size": 9, "color": "FFFFFF", "font": "Inter", "bold": True}],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # hub
    glow_ring(slide, cx, cy, r * 0.0 + bub_r + 0.18)
    text(slide, cx - 1.0, cy - 0.25, 2.0, 0.5,
         [{"t": hub_label, "size": 18, "color": "4CCBFF", "font": "Bebas Neue", "spacing": 2}],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ----------------------------------------------------------------- donut chart
def _set_pie_angles(pie, a1_deg, a2_deg):
    geom = pie._element.spPr.find(qn("a:prstGeom"))
    av = geom.find(qn("a:avLst"))
    for gd in list(av):
        av.remove(gd)
    for nm, deg in (("adj1", a1_deg), ("adj2", a2_deg)):
        gd = av.makeelement(qn("a:gd"), {"name": nm, "fmla": "val %d" % int(deg * 60000)})
        av.append(gd)


def donut(slide, cx, cy, r, segments, hole=0.55, title=None):
    """segments: list of (label, fraction0..1, color). Drawn with PIE shapes."""
    start = -90
    for lbl, frac, col in segments:
        sweep = frac * 360
        pie = slide.shapes.add_shape(MSO_SHAPE.PIE, Inches(cx - r), Inches(cy - r),
                                     Inches(2 * r), Inches(2 * r))
        pie.shadow.inherit = False
        pie.fill.solid()
        pie.fill.fore_color.rgb = rgb(col)
        no_line(pie)
        # set pie adjustments directly in 1/60000 degree (python-pptx mis-scales angles)
        _set_pie_angles(pie, start, start + sweep)
        start += sweep
    # hole
    hr = r * hole
    oval(slide, cx, cy, hr, fill="071C4D")
    oval(slide, cx, cy, hr, fill=None, line="00D9FF", lw=0.8, line_alpha=0.4)
    if title:
        text(slide, cx - hr, cy - 0.3, 2 * hr, 0.6,
             [{"t": title, "size": 13, "color": "FFFFFF", "font": "Bebas Neue", "spacing": 1}],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def donut_legend(slide, x, y, segments, sw=0.16):
    yy = y
    for lbl, frac, col in segments:
        rect(slide, x, yy + 0.03, sw, sw, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
             radius=0.3)
        text(slide, x + sw + 0.1, yy - 0.02, 3.0, 0.3,
             [{"t": f"{lbl} ({int(frac*100)}%)", "size": 8.5, "color": "B8C5E0",
               "font": "Inter"}])
        yy += 0.32


# ----------------------------------------------------------------- risk matrix quadrant
def risk_matrix(slide, x, y, w, h, items, xlabel="Mitigation / Residual Risk",
                ylabel="Impact Factor"):
    """items: list of (label, col0..1, row0..1, accent). 0,0 = bottom-left."""
    grid = rect(slide, x, y, w, h, fill="081A48", line="00D9FF", lw=1.0, line_alpha=0.4,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.02)
    add_glow(grid, "00D9FF", 8, 0.2)
    # quadrant lines
    line(slide, x + w / 2, y, x + w / 2, y + h, color="4CCBFF", w=0.6, alpha=0.25)
    line(slide, x, y + h / 2, x + w, y + h / 2, color="4CCBFF", w=0.6, alpha=0.25)
    # axes labels
    text(slide, x, y + h + 0.08, w, 0.3,
         [{"t": xlabel.upper(), "size": 8, "color": "B8C5E0", "font": "Inter", "spacing": 1}],
         align=PP_ALIGN.CENTER)
    text(slide, x - 1.6, y + h / 2 - 0.15, 1.5, 0.3,
         [{"t": ylabel.upper(), "size": 8, "color": "B8C5E0", "font": "Inter", "spacing": 1}],
         align=PP_ALIGN.RIGHT)
    cw = 1.55
    ch = 0.5
    for lbl, cx_f, ry_f, acc in items:
        px = x + cx_f * (w - cw)
        py = y + (1 - ry_f) * (h - ch)
        chip = rect(slide, px, py, cw, ch, fill="071C4D", line=acc, lw=1.0, line_alpha=0.8,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        add_glow(chip, acc, 6, 0.35)
        text(slide, px + 0.08, py, cw - 0.16, ch,
             [{"t": lbl, "size": 8, "color": "FFFFFF", "font": "Inter", "bold": True}],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ----------------------------------------------------------------- icon-chip CapEx grid
def icon_chip_grid(slide, x, y, w, items, cols=3, ch=0.95, gap=0.18):
    """items: list of (icon, label, value, accent)."""
    cw = (w - gap * (cols - 1)) / cols
    rows = (len(items) + cols - 1) // cols
    for i, (icon, lbl, val, acc) in enumerate(items):
        r = i // cols
        c = i % cols
        cx = x + c * (cw + gap)
        cy = y + r * (ch + gap)
        card = rect(slide, cx, cy, cw, ch, fill="071C4D", line=acc, lw=1.1, line_alpha=0.7,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
        add_glow(card, acc, 7, 0.3)
        chip = rect(slide, cx + 0.14, cy + (ch - 0.5) / 2, 0.5, 0.5, fill="081A48",
                    line=acc, lw=1.2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.22)
        text(slide, cx + 0.14, cy + (ch - 0.5) / 2, 0.5, 0.5,
             [{"t": icon, "size": 13, "color": acc, "font": "Inter", "bold": True}],
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        text(slide, cx + 0.76, cy + 0.14, cw - 0.85, 0.32,
             [{"t": lbl, "size": 8.5, "color": "B8C5E0", "font": "Inter"}])
        text(slide, cx + 0.76, cy + 0.42, cw - 0.85, 0.42,
             [{"t": val, "size": 16, "color": acc, "font": "Bebas Neue", "spacing": 0.5}])
    return rows
