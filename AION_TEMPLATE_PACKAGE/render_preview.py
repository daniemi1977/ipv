"""Approximate slide renderer reading the real PPTX shape tree (for visual QA).
Not pixel-perfect (no glow/gradient nuance), but reflects true geometry/colors."""
from pptx import Presentation
from pptx.util import Emu
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont
import math, os

F = "AION_Design_System_Template_v2.pptx"
SCALE = 96  # px per inch
W = int(13.333 * SCALE)
Hh = int(7.5 * SCALE)


def emu_in(v):
    return v / 914400.0


def load_font(sz, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def shape_fill_rgb(sp):
    el = sp._element
    spPr = el.find(qn("p:spPr")) if el.find(qn("p:spPr")) is not None else None
    if spPr is None:
        return None, None
    grad = spPr.find(qn("a:gradFill"))
    if grad is not None:
        cols = [g.find(qn("a:srgbClr")).get("val") for g in grad.iter(qn("a:gs"))
                if g.find(qn("a:srgbClr")) is not None]
        if cols:
            return ("#" + cols[0], "#" + cols[-1]), "grad"
    solid = spPr.find(qn("a:solidFill"))
    if solid is not None:
        c = solid.find(qn("a:srgbClr"))
        if c is not None:
            return "#" + c.get("val"), "solid"
    return None, None


def line_rgb(sp):
    spPr = sp._element.find(qn("p:spPr"))
    if spPr is None:
        return None, 1
    ln = spPr.find(qn("a:ln"))
    if ln is None:
        return None, 1
    sf = ln.find(qn("a:solidFill"))
    w = int(ln.get("w") or 12700) / 12700.0
    if sf is not None:
        c = sf.find(qn("a:srgbClr"))
        if c is not None:
            return "#" + c.get("val"), w
    return None, w


def hx(c):
    c = c.lstrip("#")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))


def gmix(c1, c2, t):
    a, b = hx(c1), hx(c2)
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_grad_rect(img, box, c1, c2, horizontal=False):
    x0, y0, x1, y1 = box
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    d = ImageDraw.Draw(img)
    if horizontal:
        for x in range(x0, x1):
            t = (x - x0) / max(1, x1 - x0)
            d.line([(x, y0), (x, y1)], fill=gmix(c1, c2, t))
    else:
        for y in range(y0, y1):
            t = (y - y0) / max(1, y1 - y0)
            d.line([(x0, y), (x1, y)], fill=gmix(c1, c2, t))


def render_slide(slide):
    img = Image.new("RGB", (W, Hh), (3, 21, 62))
    d = ImageDraw.Draw(img)
    for sp in slide.shapes:
        try:
            x = emu_in(sp.left) * SCALE
            y = emu_in(sp.top) * SCALE
            w = emu_in(sp.width) * SCALE
            h = emu_in(sp.height) * SCALE
        except Exception:
            continue
        box = (x, y, x + w, y + h)
        st = sp.shape_type
        if sp.has_text_frame and sp.shape_type == MSO_SHAPE_TYPE.TEXT_BOX:
            # text
            for para in sp.text_frame.paragraphs:
                txt = "".join(r.text for r in para.runs)
                if not txt:
                    continue
                run = para.runs[0]
                sz = int((run.font.size.pt if run.font.size else 12) * SCALE / 72)
                col = run.font.color.rgb if run.font.color and run.font.color.type else None
                color = hx("#" + str(col)) if col else (255, 255, 255)
                fnt = load_font(max(8, sz), bold=bool(run.font.bold))
                tx = x
                align = para.alignment
                tw = d.textlength(txt, font=fnt)
                if align == 2:  # center
                    tx = x + (w - tw) / 2
                elif align == 3:  # right
                    tx = x + (w - tw)
                d.text((tx, y), txt, fill=color, font=fnt)
            continue
        # shapes
        fill, kind = shape_fill_rgb(sp)
        lcol, lw = line_rgb(sp)
        try:
            ast = str(sp.auto_shape_type)
        except Exception:
            ast = ""
        if "PIE" in ast:
            geom = sp._element.spPr.find(qn("a:prstGeom"))
            gds = {g.get("name"): int(g.get("fmla").split()[1]) / 60000.0
                   for g in geom.iter(qn("a:gd"))}
            a1 = gds.get("adj1", 0); a2 = gds.get("adj2", 90)
            fc = fill[0] if isinstance(fill, tuple) else fill
            if fc:
                d.pieslice(box, a1, a2, fill=hx(fc))
            continue
        if str(st) == "FREEFORM (5)" or "Freeform" in str(st):
            pts = []
            for mt in sp._element.iter(qn("a:moveTo")):
                p = mt.find(qn("a:pt")); pts.append((int(p.get("x")), int(p.get("y"))))
            for lt in sp._element.iter(qn("a:lnTo")):
                p = lt.find(qn("a:pt")); pts.append((int(p.get("x")), int(p.get("y"))))
            if len(pts) >= 3:
                off_x = sp.left; off_y = sp.top
                poly = [((off_x + px) / 914400.0 * SCALE, (off_y + py) / 914400.0 * SCALE)
                        for px, py in pts]
                wpx = max(1, int(lw))
                if fill:
                    fc = fill[0] if isinstance(fill, tuple) else fill
                    d.polygon(poly, fill=hx(fc) if fc else None,
                              outline=hx(lcol) if lcol else None, width=wpx)
                elif lcol:
                    d.polygon(poly, outline=hx(lcol), width=wpx)
            continue
        if fill:
            if kind == "grad":
                horiz = False
                draw_grad_rect(img, box, fill[0], fill[1], horizontal=("DIVIDER" in ast))
            else:
                if "OVAL" in ast:
                    d.ellipse(box, fill=hx(fill))
                elif "ROUND" in ast:
                    d.rounded_rectangle(box, radius=min(14, h / 4), fill=hx(fill))
                else:
                    d.rectangle(box, fill=hx(fill))
        if lcol:
            wpx = max(1, int(lw))
            if "OVAL" in ast:
                d.ellipse(box, outline=hx(lcol), width=wpx)
            elif "ROUND" in ast:
                d.rounded_rectangle(box, radius=min(14, h / 4), outline=hx(lcol), width=wpx)
            elif sp.shape_type == MSO_SHAPE_TYPE.LINE or "Connector" in str(st):
                d.line([(x, y), (x + w, y + h)], fill=hx(lcol), width=wpx)
            else:
                d.rectangle(box, outline=hx(lcol), width=wpx)
        # connectors may have flip; approximate as diagonal already handled
    return img


prs = Presentation(F)
os.makedirs("/tmp/slides", exist_ok=True)
imgs = []
for i, slide in enumerate(prs.slides, 1):
    im = render_slide(slide)
    p = f"/tmp/slides/slide_{i:02d}.png"
    im.save(p)
    imgs.append(im)
    print("rendered", p)

# contact sheet
cols = 3
tw = W // 3
th = Hh // 3
rows = (len(imgs) + cols - 1) // cols
pad = 10
sheet = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + pad) + pad), (10, 14, 28))
for i, im in enumerate(imgs):
    r = i // cols
    c = i % cols
    sheet.paste(im.resize((tw, th)), (pad + c * (tw + pad), pad + r * (th + pad)))
sheet.save("/tmp/deck_sheet.png")
print("sheet saved", sheet.size)
