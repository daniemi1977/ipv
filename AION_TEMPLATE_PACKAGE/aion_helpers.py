"""AION Design System – low-level PPTX helpers (native editable vectors)."""
import math, random
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import MSO_AUTO_SIZE
from pptx.oxml.ns import qn
from copy import deepcopy

# ----------------------------------------------------------------- palette
C = dict(
    navy="03153E", navy2="041B4D", navy3="071C4D", navy4="0B234F",
    card="081A48", cardln="0B234F",
    cyan="00D9FF", cyan2="28D8FF", cyan3="4CCBFF",
    purple="A35BFF", purple2="C34CFF", purple3="D14EFF",
    green="18F4D2",
    light="F5F7FB", white="FFFFFF",
    tdark="0B1220", tlight="FFFFFF", tmuted="B8C5E0",
    tblue="255D92", trowA="7E91BA", trowB="9A83C1",
)


def rgb(name):
    return RGBColor.from_string(C.get(name, name))


EMU_IN = 914400
SW = 13.333   # slide width inches
SH = 7.5      # slide height inches

# ----------------------------------------------------------------- low level XML helpers


def _set_fill_solid(shape, color, alpha=None):
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(color)
    if alpha is not None:
        _set_alpha(shape.fill.fore_color, alpha)


def _set_alpha(fore_color, alpha):
    """alpha 0..1 -> add <a:alpha> to srgbClr element."""
    srgb = fore_color._xFill.find(qn("a:srgbClr"))
    if srgb is None:
        return
    a = srgb.makeelement(qn("a:alpha"), {"val": str(int(alpha * 100000))})
    srgb.append(a)


def no_line(shape):
    shape.line.fill.background()


def set_line(shape, color, width_pt=1.0, alpha=None):
    shape.line.color.rgb = rgb(color)
    shape.line.width = Pt(width_pt)
    if alpha is not None:
        srgb = shape.line.color._xFill.find(qn("a:srgbClr"))
        if srgb is not None:
            srgb.append(srgb.makeelement(qn("a:alpha"), {"val": str(int(alpha * 100000))}))


def gradient_fill(shape, stops, angle_deg=90):
    """stops: list of (pos0..1, color). Replace spPr fill with linear gradient."""
    spPr = shape.fill._xPr  # element holding fill
    # remove existing fill children
    for tag in ("a:noFill", "a:solidFill", "a:gradFill", "a:blipFill", "a:pattFill", "a:grpFill"):
        el = spPr.find(qn(tag))
        if el is not None:
            spPr.remove(el)
    grad = spPr.makeelement(qn("a:gradFill"), {})
    gsLst = grad.makeelement(qn("a:gsLst"), {})
    for pos, col in stops:
        gs = grad.makeelement(qn("a:gs"), {"pos": str(int(pos * 100000))})
        c = grad.makeelement(qn("a:srgbClr"), {"val": C.get(col, col)})
        gs.append(c)
        gsLst.append(gs)
    grad.append(gsLst)
    lin = grad.makeelement(qn("a:lin"), {"ang": str(int(angle_deg * 60000)), "scaled": "1"})
    grad.append(lin)
    # insert after ln? fill goes before a:ln. Put it right after prstGeom/custGeom
    ln = spPr.find(qn("a:ln"))
    if ln is not None:
        ln.addprevious(grad)
    else:
        spPr.append(grad)


def add_glow(shape, color="00D9FF", radius_pt=14, alpha=0.55):
    """Add an outer glow effect to a shape via effectLst."""
    spPr = shape._element.spPr
    effLst = spPr.find(qn("a:effectLst"))
    if effLst is None:
        effLst = spPr.makeelement(qn("a:effectLst"), {})
        spPr.append(effLst)
    glow = effLst.makeelement(qn("a:glow"), {"rad": str(int(radius_pt * 12700))})
    c = glow.makeelement(qn("a:srgbClr"), {"val": C.get(color, color)})
    c.append(c.makeelement(qn("a:alpha"), {"val": str(int(alpha * 100000))}))
    glow.append(c)
    effLst.append(glow)


def add_soft_shadow(shape, blur=10, dist=6, alpha=0.45, dir=5400000):
    spPr = shape._element.spPr
    effLst = spPr.find(qn("a:effectLst"))
    if effLst is None:
        effLst = spPr.makeelement(qn("a:effectLst"), {})
        spPr.append(effLst)
    sh = effLst.makeelement(qn("a:outerShdw"),
                            {"blurRad": str(int(blur * 12700)),
                             "dist": str(int(dist * 12700)),
                             "dir": str(dir), "rotWithShape": "0"})
    c = sh.makeelement(qn("a:srgbClr"), {"val": "000000"})
    c.append(c.makeelement(qn("a:alpha"), {"val": str(int(alpha * 100000))}))
    sh.append(c)
    effLst.append(sh)


def set_corner_radius(shape, frac):
    """Set adjustment for ROUNDED_RECTANGLE (frac of short side)."""
    try:
        shape.adjustments[0] = frac
    except Exception:
        pass

# ----------------------------------------------------------------- primitives


def rect(slide, x, y, w, h, fill=None, line=None, lw=1.0, shape=MSO_SHAPE.RECTANGLE,
         radius=None, line_alpha=None, fill_alpha=None):
    sp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sp.shadow.inherit = False
    if fill is None:
        sp.fill.background()
    else:
        _set_fill_solid(sp, fill, fill_alpha)
    if line is None:
        no_line(sp)
    else:
        set_line(sp, line, lw, line_alpha)
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        set_corner_radius(sp, radius)
    return sp


def line(slide, x1, y1, x2, y2, color="00D9FF", w=1.0, alpha=None):
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
                                    Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    cn.shadow.inherit = False
    set_line(cn, color, w, alpha)
    return cn


def oval(slide, cx, cy, r, fill=None, line=None, lw=1.0, alpha=None, line_alpha=None):
    sp = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                Inches(cx - r), Inches(cy - r), Inches(2 * r), Inches(2 * r))
    sp.shadow.inherit = False
    if fill is None:
        sp.fill.background()
    else:
        _set_fill_solid(sp, fill, alpha)
    if line is None:
        no_line(sp)
    else:
        set_line(sp, line, lw, line_alpha)
    return sp


def text(slide, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         wrap=True, sp_after=2):
    """runs: list of dicts OR list of paragraphs (list of run-dicts).
    run dict keys: t, size, color, bold, font, italic, spacing(letterspacing pt*100)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.auto_size = MSO_AUTO_SIZE.NONE
    for m in (tf.margin_left, ):
        pass
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    # normalise: if first element is a dict -> single paragraph
    paras = runs if (runs and isinstance(runs[0], (list, tuple))) else [runs]
    for pi, para in enumerate(paras):
        p = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(sp_after)
        p.space_before = Pt(0)
        for r in para:
            run = p.add_run()
            run.text = r["t"]
            f = run.font
            f.size = Pt(r.get("size", 14))
            f.bold = r.get("bold", False)
            f.italic = r.get("italic", False)
            f.name = r.get("font", "Inter")
            f.color.rgb = rgb(r.get("color", "FFFFFF"))
            if "spacing" in r:
                _letter_spacing(run, r["spacing"])
    return tb


def _letter_spacing(run, pts):
    rPr = run._r.get_or_add_rPr()
    rPr.set("spc", str(int(pts * 100)))


# convenience single-line title
def title(slide, x, y, w, h, t, size=40, color="FFFFFF", font="Bebas Neue",
          align=PP_ALIGN.LEFT, spacing=1.0, bold=False, anchor=MSO_ANCHOR.TOP):
    return text(slide, x, y, w, h,
                [{"t": t, "size": size, "color": color, "font": font,
                  "bold": bold, "spacing": spacing}],
                align=align, anchor=anchor)


# ----------------------------------------------------------------- backgrounds


def bg_solid(slide, color="03153E"):
    sp = rect(slide, -0.06, -0.06, SW + 0.12, SH + 0.12, fill=color)
    sp.shadow.inherit = False
    return sp


def bg_gradient(slide, stops=(("03153E"), ("071C4D")), angle=90):
    sp = rect(slide, -0.06, -0.06, SW + 0.12, SH + 0.12, fill=stops[0])
    gradient_fill(sp, [(0, stops[0]), (1, stops[1])], angle)
    return sp


def send_to_back(slide, sp):
    spTree = slide.shapes._spTree
    spTree.remove(sp._element)
    spTree.insert(2, sp._element)


# ----------------------------------------------------------------- decorative pattern shapes (native vectors)


def floor_grid(slide, x, y, w, h, color="28D8FF", alpha=0.16):
    """Perspective grid drawn with connectors."""
    cx = x + w / 2
    vy = y - h * 0.7
    for i in range(-7, 8):
        bx = cx + i * (w / 14)
        line(slide, bx, y + h, cx, vy, color=color, w=0.75, alpha=alpha)
    for k in range(1, 9):
        t = k / 9
        yy = y + h * (1 - (1 - t) ** 2)
        line(slide, x, yy, x + w, yy, color=color, w=0.75, alpha=alpha)


def wave(slide, x, y, w, h, layers=5, color1="00D9FF", color2="A35BFF", alpha=0.20):
    for idx in range(layers):
        amp = 0.18 + idx * 0.05
        yb = y + idx * (h / (layers + 2))
        phase = idx * 0.7
        pts = []
        steps = 40
        for s in range(steps + 1):
            xx = x + w * s / steps
            yy = yb + amp * math.sin(s / 4.0 + phase)
            pts.append((xx, yy))
        col = color1 if idx % 2 == 0 else color2
        op = max(0.06, alpha - idx * 0.03)
        for a, b in zip(pts, pts[1:]):
            line(slide, a[0], a[1], b[0], b[1], color=col, w=1.1, alpha=op)


def network_polygon(slide, x, y, w, h, n=14, seed=3, color1="00D9FF", color2="A35BFF",
                    alpha=0.16):
    random.seed(seed)
    pts = [(x + random.uniform(0, w), y + random.uniform(0, h)) for _ in range(n)]
    for i, (x1, y1) in enumerate(pts):
        d = sorted(((math.hypot(x1 - x2, y1 - y2), j)
                    for j, (x2, y2) in enumerate(pts) if j != i))
        for _, j in d[:2]:
            x2, y2 = pts[j]
            line(slide, x1, y1, x2, y2, color=color1, w=0.6, alpha=alpha)
    for (px, py) in pts:
        oval(slide, px, py, 0.03, fill=color2, alpha=0.5)


def plus_pattern(slide, x, y, w, h, cols=10, rows=6, color1="00D9FF", color2="C34CFF",
                 alpha=0.5):
    sx = w / cols
    sy = h / rows
    s = min(sx, sy) * 0.18
    for r in range(rows):
        for c in range(cols):
            px = x + sx * (c + 0.5)
            py = y + sy * (r + 0.5)
            tcut = (c / cols + r / rows) / 2
            if tcut > 0.7:
                continue
            col = color1 if tcut < 0.4 else color2
            op = max(0.15, alpha - tcut * 0.4)
            line(slide, px - s, py, px + s, py, color=col, w=1.0, alpha=op)
            line(slide, px, py - s, px, py + s, color=col, w=1.0, alpha=op)


def neon_divider(slide, x, y, w, thick_pt=2.2):
    sp = rect(slide, x, y, w, thick_pt / 72.0, fill="00D9FF")
    gradient_fill(sp, [(0, "00D9FF"), (1, "A35BFF")], 0)
    return sp


def glow_ring(slide, cx, cy, r):
    """Double neon ring + stylised audio wave bars."""
    o1 = oval(slide, cx, cy, r, fill=None, line="00D9FF", lw=2.5)
    add_glow(o1, "00D9FF", 16, 0.6)
    oval(slide, cx, cy, r * 0.92, fill=None, line="A35BFF", lw=1.6)
    n = 18
    for i in range(n):
        xx = cx - r * 0.62 + (1.24 * r) * i / (n - 1)
        amp = (0.42 * r) * abs(math.sin(i / (n - 1) * math.pi * 2.2)) + r * 0.06
        col = "00D9FF" if i % 2 == 0 else "C34CFF"
        line(slide, xx, cy - amp, xx, cy + amp, color=col, w=2.2, alpha=0.95)
