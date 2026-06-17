"""Generate documentation/AION_Template_Guide.pdf — printable style guide."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import os, textwrap

OUT = "documentation/AION_Template_Guide.pdf"
os.makedirs("documentation", exist_ok=True)

NAVY = colors.HexColor("#03153E")
NAVY2 = colors.HexColor("#071C4D")
CARD = colors.HexColor("#081A48")
CYAN = colors.HexColor("#00D9FF")
PURPLE = colors.HexColor("#A35BFF")
GREEN = colors.HexColor("#18F4D2")
MUTED = colors.HexColor("#B8C5E0")
WHITE = colors.white

W, Hh = A4
c = canvas.Canvas(OUT, pagesize=A4)


def page_bg():
    c.setFillColor(NAVY)
    c.rect(0, 0, W, Hh, fill=1, stroke=0)


def header(title, sub):
    c.setFillColor(CYAN)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(20 * mm, Hh - 18 * mm, "AION DATA CENTERS  ·  DESIGN SYSTEM")
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(20 * mm, Hh - 30 * mm, title)
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 11)
    c.drawString(20 * mm, Hh - 37 * mm, sub)
    c.setStrokeColor(CYAN)
    c.setLineWidth(1.5)
    c.line(20 * mm, Hh - 40 * mm, W - 20 * mm, Hh - 40 * mm)


def footer(n):
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 8)
    c.drawString(20 * mm, 12 * mm, f"AION Template Guide · page {n}")
    c.drawRightString(W - 20 * mm, 12 * mm, "v2")


def body(lines, y, size=10, lead=15, color=MUTED, x=20 * mm):
    c.setFont("Helvetica", size)
    for ln in lines:
        if ln.startswith("##"):
            c.setFillColor(CYAN)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(x, y, ln[2:].strip())
            c.setFont("Helvetica", size)
            c.setFillColor(color)
        else:
            for w in textwrap.wrap(ln, 95) or [""]:
                c.drawString(x, y, w)
                y -= lead
            continue
        y -= lead + 3
    return y


# ---------------- page 1 : cover ----------------
page_bg()
c.setFillColor(CYAN)
c.setFont("Helvetica-Bold", 54)
c.drawString(20 * mm, Hh - 70 * mm, "AION")
c.setFillColor(WHITE)
c.setFont("Helvetica-Bold", 20)
c.drawString(20 * mm, Hh - 80 * mm, "DATA CENTERS")
c.setStrokeColor(CYAN); c.setLineWidth(2)
c.line(20 * mm, Hh - 86 * mm, 90 * mm, Hh - 86 * mm)
c.setFillColor(MUTED); c.setFont("Helvetica", 14)
c.drawString(20 * mm, Hh - 96 * mm, "PowerPoint Design System — Template Guide v2")
c.setFont("Helvetica", 10)
c.drawString(20 * mm, 30 * mm, "Reusable 16:9 template kit · components · vector assets · usage rules")
footer(1)
c.showPage()

# ---------------- page 2 : palette + type ----------------
page_bg()
header("Palette & Typography", "Core colors and type system")
groups = [("DARK NAVY", ["#03153E", "#041B4D", "#071C4D", "#0B234F"]),
          ("CYAN NEON", ["#00D9FF", "#28D8FF", "#4CCBFF"]),
          ("PURPLE NEON", ["#A35BFF", "#C34CFF", "#D14EFF"]),
          ("GREEN / LIGHT / TEXT", ["#18F4D2", "#F5F7FB", "#FFFFFF", "#0B1220", "#B8C5E0"])]
y = Hh - 52 * mm
for name, cols in groups:
    c.setFillColor(CYAN); c.setFont("Helvetica-Bold", 10)
    c.drawString(20 * mm, y, name)
    x = 20 * mm
    for col in cols:
        c.setFillColor(colors.HexColor(col))
        c.roundRect(x, y - 18 * mm, 22 * mm, 14 * mm, 2 * mm, fill=1, stroke=0)
        c.setFillColor(WHITE if col not in ("#FFFFFF", "#F5F7FB", "#18F4D2", "#00D9FF", "#28D8FF", "#4CCBFF") else colors.HexColor("#0B1220"))
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(x + 11 * mm, y - 11 * mm, col)
        x += 25 * mm
    y -= 26 * mm
y -= 4 * mm
body(["## Typography",
      "Display / Titles:  Bebas Neue  (fallback Oswald / Arial Narrow)  ·  48–80 pt",
      "Body:  Inter  (fallback Montserrat / Arial)  ·  10–11 pt",
      "Eyebrow labels:  Inter Bold, +200 letter-tracking, 10 pt, cyan or purple.",
      "Scale: Display 48–80 · H1 26–30 · H2 15–18 · Body 10–11 · Caption 8–9."], y)
footer(2)
c.showPage()

# ---------------- page 3 : components ----------------
page_bg()
header("Components", "20 reusable building blocks (incl. AION 21 additions)")
comps = [
    ("01 KPI Card V2", "Rounded card, navy fill #081A48, neon outline + glow, big value + label."),
    ("02 Glow Frame KPI Small", "Cut-corner card, double neon border, label over value."),
    ("03 Glow Card Large", "Tall card, bevel/cut corners, big number bottom-left."),
    ("04 Data Table", "Header #255D92, alt rows #7E91BA / #9A83C1, glow container."),
    ("05 Technical Spec Table", "Dark minimal list, cyan values, thin separators."),
    ("06 Comparison Cards", "Two routes (RTB / Build-to-Lease) — tag, body, bullets, metric."),
    ("07 Financial Mini Cards", "Grid of compact metric cards, accent value + label."),
    ("08 Horizontal Roadmap", "Central neon line, numbered nodes, RTB milestone highlight."),
    ("09 Vertical Process Timeline", "Right-column execution path, numbered steps."),
    ("10 Partner Logo Container", "Purple-bordered grid of logo slots with glow."),
    ("11 Macro Cards", "Light cards + one dark highlight, outline icon chip."),
    ("12 Investment Path Cards", "Tag, heading, 3D placeholder, footer metrics."),
    ("13 Sidebar Light Layout", "18–20% dark sidebar + white content area."),
    ("14 Gradient Wordmark", "AION title with purple->cyan character gradient fill."),
    ("15 Isometric DC Render", "Exploded stacked slabs + racks, editable freeform."),
    ("16 Tech Corner Brackets", "Angular neon frame accents for cover / closing."),
    ("17 Hub-and-Spoke Network", "Glowing hub + radial advisory bubbles."),
    ("18 Donut Chart", "Native PIE-wedge donut + legend, OPEX/yield splits."),
    ("19 Risk-Matrix Quadrant", "Impact vs mitigation grid with positioned chips."),
    ("20 Icon-Chip CapEx Grid", "Cost cards with neon icon chips + accent values."),
]
y = Hh - 48 * mm
for name, desc in comps:
    c.setFillColor(CARD)
    c.roundRect(20 * mm, y - 5.5 * mm, W - 40 * mm, 9 * mm, 1.6 * mm, fill=1, stroke=0)
    c.setStrokeColor(CYAN); c.setLineWidth(0.5)
    c.roundRect(20 * mm, y - 5.5 * mm, W - 40 * mm, 9 * mm, 1.6 * mm, fill=0, stroke=1)
    c.setFillColor(CYAN); c.setFont("Helvetica-Bold", 9)
    c.drawString(24 * mm, y - 1.5 * mm, name)
    c.setFillColor(MUTED); c.setFont("Helvetica", 8)
    c.drawString(74 * mm, y - 1.5 * mm, desc)
    y -= 11 * mm
footer(3)
c.showPage()

# ---------------- page 4 : usage + assets ----------------
page_bg()
header("Usage Rules & Assets", "Keep every deck on-brand")
y = body([
    "## Do",
    "Keep >= 0.55 in safe margins on every edge.",
    "Use navy backgrounds for dark slides, #F5F7FB for light slides.",
    "Pair cyan + purple for neon glow; reserve green for positive metrics.",
    "Duplicate components from the Component Library slide — never rebuild.",
    "Keep all text inside its container box.",
    "Bebas Neue for display, Inter for body.",
], Hh - 52 * mm)
y = body([
    "## Don't",
    "Overlap cards or let glows collide.",
    "Stretch logos or paste raster screenshots.",
    "Mix more than two accent colors per card.",
    "Place text outside shape boundaries.",
    "Use drop shadows on dark slides (use Glow instead).",
    "Alter the core palette hex values.",
], y - 4 * mm)
y = body([
    "## Vector Assets (assets/)",
    "network_polygon_top_right / bottom_left · plus_pattern_cyan_purple · floor_grid ·",
    "wave_background · glow_ring_logo_placeholder · neon_divider.",
    "Drop SVGs in via Insert > Picture (vector preserved) or recolor in Illustrator/Figma.",
    "Keep decorative pattern opacity between 10–25% so they never overpower content.",
], y - 4 * mm)
footer(4)
c.showPage()

c.save()
print("Wrote", OUT)
