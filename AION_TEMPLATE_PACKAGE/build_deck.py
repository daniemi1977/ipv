"""AION Design System – assemble the full editable template deck."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import aion_helpers as H
from aion_helpers import (rect, line, oval, text, title, bg_solid, bg_gradient,
                          floor_grid, wave, network_polygon, plus_pattern,
                          neon_divider, glow_ring, add_glow, add_soft_shadow,
                          send_to_back, C, SW, SH)
import aion_components as K
import aion_extra as X

prs = Presentation()
prs.slide_width = Inches(SW)
prs.slide_height = Inches(SH)
BLANK = prs.slide_layouts[6]


def newslide():
    return prs.slides.add_slide(BLANK)


_SLIDE_NO = [0]


def footer(slide, num=None, dark=True):
    _SLIDE_NO[0] += 1
    num = _SLIDE_NO[0]
    col = "B8C5E0" if dark else "5A6B8C"
    text(slide, 0.55, SH - 0.42, 2.5, 0.3,
         [{"t": f"{num:02d}", "size": 9, "color": "00D9FF", "font": "Bebas Neue", "spacing": 1},
          {"t": "   AION DATA CENTERS", "size": 8, "color": col, "font": "Inter", "spacing": 1.5}],
         anchor=MSO_ANCHOR.MIDDLE)


def eyebrow(slide, t, x=0.55, y=0.5, color="00D9FF"):
    text(slide, x, y, 8, 0.3,
         [{"t": t.upper(), "size": 10, "color": color, "font": "Inter", "bold": True,
           "spacing": 2.0}])


def section_heading(slide, t, x=0.55, y=0.8, color="FFFFFF", size=30, w=9):
    title(slide, x, y, w, 0.7, t, size=size, color=color, font="Bebas Neue", spacing=1.0)


# ============================================================ 01 COVER
def s01_cover():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    network_polygon(s, 8.6, -0.3, 5.0, 4.0, n=16, seed=5)
    floor_grid(s, 0, 5.2, SW, 2.3)
    wave(s, 0, 5.6, SW, 1.8, layers=5)
    X.corner_brackets(s, 0.35, 0.3, 12.63, 6.9, size=0.5, color="00D9FF", lw=2.0, alpha=0.7)
    glow_ring(s, 2.3, 2.5, 0.95)
    X.grad_text(s, 4.0, 1.9, 8.5, 1.2, "AION", size=80, c1="A35BFF", c2="00D9FF",
                anchor=MSO_ANCHOR.MIDDLE)
    text(s, 4.05, 3.05, 8.5, 0.5,
         [{"t": "DATA CENTERS", "size": 24, "color": "FFFFFF", "font": "Inter",
           "bold": True, "spacing": 6}])
    neon_divider(s, 4.08, 3.7, 3.2)
    text(s, 4.05, 3.9, 8.0, 0.5,
         [{"t": "[ PRESENTATION TITLE / SUBTITLE PLACEHOLDER ]", "size": 13,
           "color": "B8C5E0", "font": "Inter", "spacing": 1}])
    text(s, 4.05, 4.35, 8.0, 0.4,
         [{"t": "Institutional Investment Teaser  ·  Location Placeholder", "size": 10.5,
           "color": "B8C5E0", "font": "Inter"}])
    footer(s, 1)
    return s


# ============================================================ 02 SECTION DIVIDER
def s02_divider():
    s = newslide()
    bg_gradient(s, ("041B4D", "03153E"), 110)
    plus_pattern(s, 8.4, 0.3, 4.6, 4.0)
    wave(s, 0, 3.0, SW, 3.5, layers=6, alpha=0.22)
    glow_ring(s, 11.4, 5.6, 0.7)
    eyebrow(s, "Section 0X")
    title(s, 0.55, 2.4, 9.5, 1.3, "SECTION TITLE", size=58,
          color="FFFFFF", font="Bebas Neue", spacing=1.5)
    neon_divider(s, 0.58, 3.7, 3.5)
    text(s, 0.58, 3.95, 8.5, 0.5,
         [{"t": "Supporting one-line description placeholder for this section.",
           "size": 12, "color": "B8C5E0", "font": "Inter"}])
    footer(s, 2)
    return s


# ============================================================ 03 KPI DASHBOARD
def s03_kpi():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    network_polygon(s, 9.5, -0.2, 4.0, 3.0, n=12, seed=9)
    eyebrow(s, "At a glance")
    section_heading(s, "KEY METRICS DASHBOARD", y=0.85)
    cards = [("300 MW", "IT Critical Load Capacity placeholder text.", "00D9FF"),
             ("€1.78B", "Total estimated investment placeholder.", "A35BFF"),
             ("12–20", "Months — timeline placeholder.", "18F4D2"),
             ("30%", "Security deposit / metric placeholder.", "C34CFF")]
    cw, gap = 2.9, 0.27
    x0 = (SW - (cw * 4 + gap * 3)) / 2
    for i, (v, l, a) in enumerate(cards):
        K.kpi_card(s, x0 + i * (cw + gap), 2.4, cw, 2.4, v, l, a)
    footer(s, 3)
    return s


# ============================================================ 04 MACRO ENVIRONMENT LIGHT
def s04_macro():
    s = newslide()
    bg_solid(s, "F5F7FB")
    eyebrow(s, "The Macro Environment", color="A35BFF")
    section_heading(s, "STRUCTURAL SCARCITY", y=0.85, color="0B1220")
    cards = [("AI", "Surging Demand", "AI compute and hyperscaler expansion driving structural tailwinds placeholder.", False),
             ("RM", "The Rome Hub", "Growing hub for Mediterranean and MENA latency-sensitive workloads placeholder.", False),
             ("IT", "The Italian Premium", "Grid connections are the primary constraint on Italian DC development placeholder.", True)]
    cw, gap = 3.7, 0.35
    x0 = (SW - (cw * 3 + gap * 2)) / 2
    for i, (ic, hd, bd, dk) in enumerate(cards):
        K.macro_card(s, x0 + i * (cw + gap), 2.0, cw, 3.0, ic, hd, bd, dark=dk)
    cta = rect(s, x0, 5.35, cw * 3 + gap * 2, 0.85, fill="FFFFFF", line="00D9FF", lw=1.2,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
    add_soft_shadow(cta, blur=12, dist=3, alpha=0.1)
    text(s, x0 + 0.3, 5.35, cw * 3 + gap * 2 - 0.6, 0.85,
         [{"t": "Call-to-action / key takeaway box placeholder — risk mitigation statement.",
           "size": 11.5, "color": "0B1220", "font": "Inter", "bold": True}],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 4, dark=False)
    return s


# ============================================================ 05 STRATEGIC OPTIONS DARK
def s05_options():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    plus_pattern(s, 10.0, 0.2, 3.0, 2.4)
    eyebrow(s, "Section 1 — Business Model")
    section_heading(s, "STRATEGIC APPROACH & TWO PATHS", y=0.85, size=28)
    text(s, 0.55, 1.55, 12.2, 0.5,
         [{"t": "Introductory paragraph placeholder describing the two operational paths available to maximise returns.",
           "size": 10.5, "color": "B8C5E0", "font": "Inter"}])
    cw, gap = 5.85, 0.5
    x0 = (SW - (cw * 2 + gap)) / 2
    K.comparison_card(s, x0, 2.2, cw, 4.6, "Exit Route", "Option 1 · RTB License Sale",
                      "Body description placeholder for the first operational path.",
                      ["Bullet point placeholder one", "Bullet point placeholder two",
                       "Bullet point placeholder three"],
                      "Observed RTB multiplier", "5x – 7x", accent="00D9FF", tag_color="00D9FF")
    K.comparison_card(s, x0 + cw + gap, 2.2, cw, 4.6, "Hold Route", "Option 2 · Build-To-Lease",
                      "Body description placeholder for the second operational path.",
                      ["Bullet point placeholder one", "Bullet point placeholder two",
                       "Bullet point placeholder three"],
                      "Premium valuation", "3x Avg", accent="A35BFF", tag_color="C34CFF")
    footer(s, 5)
    return s


# ============================================================ 06 PROJECT CASE STUDY DARK
def s06_case():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    eyebrow(s, "Hyperscaler Case Study")
    section_heading(s, "PROJECT — 300 MW STRATEGIC SITE", y=0.82, size=26)
    # isometric data-center render area
    img = rect(s, 0.55, 1.55, 6.0, 2.4, fill="081A48", line="00D9FF", lw=1.0,
               line_alpha=0.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    add_glow(img, "00D9FF", 10, 0.3)
    X.iso_datacenter(s, 3.45, 3.0, scale=0.55)
    text(s, 0.75, 1.68, 2.4, 0.3,
         [{"t": "ISOMETRIC SITE RENDER", "size": 8.5, "color": "4CCBFF",
           "font": "Inter", "spacing": 1.2}], anchor=MSO_ANCHOR.TOP)
    # tech spec table
    K.tech_spec_table(s, 0.55, 4.1, 3.0, [
        ("Location", "North Rome Area"), ("Lot Size", "387,269 m²"),
        ("Gross Area", "137,503 m²"), ("Total Capacity", "300 MW")],
        title_txt="Technical Specifications")
    # project economics
    K.tech_spec_table(s, 3.85, 4.1, 2.7, [
        ("Land Price", "€70.0M"), ("DEVEX to RTB", "€15M"),
        ("Data Center Capex", "€1.7B"), ("Total Investment", "€1.78B")],
        title_txt="Project Economics")
    # roadmap on right
    text(s, 6.9, 1.6, 6.0, 0.3,
         [{"t": "PROJECT ROADMAP (45 MONTHS)", "size": 10, "color": "00D9FF",
           "font": "Inter", "bold": True, "spacing": 1.2}])
    K.roadmap_timeline(s, 7.2, 2.1, 5.6, [
        ("1", "Connessione", "Da Terna"), ("2", "Filing", "Mese 0-10"),
        ("3", "Permitting", "Mese 8-20"), ("RTB", "Ready", "Mese 18-20"),
        ("5", "Build", "Mese 20-44")], milestone_idx=3)
    note = rect(s, 6.9, 5.0, 5.9, 1.5, fill="071C4D", line="C34CFF", lw=1.0,
                line_alpha=0.6, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    add_glow(note, "C34CFF", 8, 0.3)
    text(s, 7.1, 5.15, 5.5, 0.3,
         [{"t": "STRATEGIC NOTE", "size": 9, "color": "C34CFF", "font": "Inter",
           "bold": True, "spacing": 1.2}])
    text(s, 7.1, 5.5, 5.5, 0.9,
         [{"t": "Strategic note box placeholder text describing positioning and capacity advantages for cloud providers.",
           "size": 9.5, "color": "B8C5E0", "font": "Inter"}])
    footer(s, 6)
    return s


# ============================================================ 07 EDGE MODULAR LIGHT
def s07_edge():
    s = newslide()
    bg_solid(s, "F5F7FB")
    eyebrow(s, "Section 2 — Edge Data Center", color="A35BFF")
    section_heading(s, "HIGH-EFFICIENCY MODULAR INTEGRATION", y=0.85,
                    color="0B1220", size=26)
    # left content bullets
    items = [("1", "Native ESG Synergy", "Direct coupling with solar/wind installations placeholder description text."),
             ("2", "Modular & Standardized", "Pre-engineered enclosures reduce construction risk placeholder."),
             ("3", "Robust Built-to-Lease", "Long-term inflation-linked leases placeholder description."),
             ("4", "Clean SPV Governance", "Each site developed inside a dedicated SPV placeholder.")]
    yy = 2.05
    for num, hd, bd in items:
        ch = oval(s, 0.78, yy + 0.12, 0.16, fill=None, line="00D9FF", lw=1.6)
        text(s, 0.55, yy - 0.06, 0.46, 0.4,
             [{"t": num, "size": 12, "color": "00D9FF", "font": "Bebas Neue"}],
             align=PP_ALIGN.CENTER)
        text(s, 1.15, yy - 0.06, 5.7, 0.34,
             [{"t": hd, "size": 12.5, "color": "0B1220", "font": "Inter", "bold": True}])
        text(s, 1.15, yy + 0.26, 5.7, 0.5,
             [{"t": bd, "size": 9.5, "color": "5A6B8C", "font": "Inter"}])
        yy += 1.05
    # right dark execution path card
    card = rect(s, 7.6, 1.9, 5.2, 4.7, fill="03153E", line="00D9FF", lw=1.3,
                line_alpha=0.7, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    add_glow(card, "00D9FF", 14, 0.35)
    text(s, 7.85, 2.15, 4.7, 0.6,
         [{"t": "24-MONTH BUILT-TO-LEASE", "size": 11, "color": "FFFFFF", "font": "Inter",
           "bold": True, "spacing": 1}, ],)
    text(s, 7.85, 2.45, 4.7, 0.3,
         [{"t": "EXECUTION PATH", "size": 11, "color": "00D9FF", "font": "Inter",
           "bold": True, "spacing": 1}])
    K.vertical_timeline(s, 7.95, 2.95, 3.5, [
        ("1", "Origination & Screening", "Site validation and pre-feasibility placeholder."),
        ("2", "Engineering & Connection", "System sizing and grid requests placeholder."),
        ("3", "Permitting & RTB", "Municipal permits and interconnection placeholder."),
        ("4", "Construction & COD", "Civil works and commercial start placeholder.")])
    footer(s, 7, dark=False)
    return s


# ============================================================ 08 FINANCIAL DASHBOARD DARK
def s08_financial():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    plus_pattern(s, 10.3, 0.2, 2.8, 2.2)
    eyebrow(s, "Edge Data Center Economics")
    section_heading(s, "STAND-ALONE vs. SCALABLE PIPELINE", y=0.85, size=26)
    # two columns
    text(s, 0.55, 1.7, 5.8, 0.3,
         [{"t": "STAND-ALONE PROJECT (1 MW UNIT)", "size": 11, "color": "00D9FF",
           "font": "Inter", "bold": True, "spacing": 1}])
    sa = [("€3.06M", "Indicative Annual Revenue", "00D9FF"),
          ("€1.47M", "Indicative Annual EBITDA", "00D9FF"),
          ("48%", "EBITDA Margin", "18F4D2"),
          ("€7.14M", "Total Capital Cost", "00D9FF"),
          ("14–20%", "Project IRR", "18F4D2"),
          ("6–8 Yrs", "Payback Period", "A35BFF")]
    cw, gap = 1.82, 0.18
    for i, (v, l, a) in enumerate(sa):
        cx = 0.55 + (i % 3) * (cw + gap)
        cy = 2.15 + (i // 3) * 1.25
        K.fin_card(s, cx, cy, cw, 1.1, v, l, a)
    # right column
    text(s, 6.9, 1.7, 5.9, 0.3,
         [{"t": "PLATFORM PIPELINE (10 UNITS)", "size": 11, "color": "A35BFF",
           "font": "Inter", "bold": True, "spacing": 1}])
    pp = [("€31–35M", "Annual Portfolio Revenue", "00D9FF"),
          ("€17–19M", "Annual Portfolio EBITDA", "00D9FF"),
          ("55%", "Portfolio EBITDA Margin", "18F4D2"),
          ("€200M+", "Estimated Enterprise Value", "C34CFF")]
    for i, (v, l, a) in enumerate(pp):
        cx = 6.9 + (i % 3) * (cw + gap)
        cy = 2.15 + (i // 3) * 1.25
        K.fin_card(s, cx, cy, cw, 1.1, v, l, a)
    note = rect(s, 0.55, 4.75, 12.25, 1.4, fill="071C4D", line="00D9FF", lw=1.0,
                line_alpha=0.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
    text(s, 0.78, 4.95, 11.8, 1.1,
         [{"t": "PORTFOLIO EFFICIENCY", "size": 9, "color": "00D9FF", "font": "Inter",
           "bold": True, "spacing": 1.2}],)
    text(s, 0.78, 5.3, 11.8, 0.8,
         [{"t": "Footnote / portfolio efficiency box placeholder — describe parallel build economics and corporate-level margin maximisation.",
           "size": 10, "color": "B8C5E0", "font": "Inter"}])
    footer(s, 8)
    return s


# ============================================================ 09 INVESTMENT STRUCTURE LIGHT
def s09_invest():
    s = newslide()
    bg_solid(s, "F5F7FB")
    eyebrow(s, "Investment Structure", color="A35BFF")
    section_heading(s, "TWO PARTNERSHIP PATHWAYS", y=0.85, color="0B1220", size=26)
    cw, gap = 5.85, 0.5
    x0 = (SW - (cw * 2 + gap)) / 2
    K.investment_card(s, x0, 1.9, cw, 4.8, "Pathway A · Project-Level JV",
                      "Stand-Alone Deployment",
                      "Funding the direct DEVEX and CAPEX of specific Data Center assets placeholder.",
                      [("Initial DEVEX Ticket", "€500–700K"), ("Construction Capex", "€7–11M")],
                      accent="00D9FF")
    K.investment_card(s, x0 + cw + gap, 1.9, cw, 4.8, "Pathway B · Platform JV",
                      "Pipeline Acquisition",
                      "Backing the roll-up and management of the entire AION pipeline placeholder.",
                      [("Equity Commitment", "€2–5M+"), ("Pipeline Value", "Upside 5–10x")],
                      accent="A35BFF")
    footer(s, 9, dark=False)
    return s


# ============================================================ 10 STRATEGIC PARTNERS DARK
def s10_partners():
    s = newslide()
    bg_gradient(s, ("041B4D", "03153E"), 110)
    wave(s, 0, 4.6, SW, 2.8, layers=6, alpha=0.2)
    eyebrow(s, "Strategic Partners")
    section_heading(s, "BUILDING THE FUTURE, TOGETHER", y=0.85, size=28)
    K.partner_container(s, 0.9, 1.9, 11.5, 3.5,
                        ["VERTIV", "TERNA", "ABB", "SCHNEIDER",
                         "STMG", "RITTAL", "PRYSMIAN", "EQUINIX"], cols=4)
    text(s, 0.9, 5.7, 11.5, 0.5,
         [{"t": "And more trusted partners across technology, energy and infrastructure — footer placeholder.",
           "size": 10.5, "color": "B8C5E0", "font": "Inter"}], align=PP_ALIGN.CENTER)
    footer(s, 10)
    return s


# ============================================================ 11 DARK TABLE LAYOUT
def s11_table():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    eyebrow(s, "Comparative Overview")
    section_heading(s, "DATA TABLE LAYOUT", y=0.85, size=28)
    K.data_table(s, 0.7, 2.0, 8.2,
                 ["Parameter", "Stand-Alone", "Platform", "Δ Uplift"],
                 [["Annual Revenue", "€3.06M", "€31–35M", "+10x"],
                  ["EBITDA Margin", "48%", "55%", "+7pt"],
                  ["Capital Cost", "€7.14M", "€71M", "—"],
                  ["IRR", "14–20%", "18–24%", "+4pt"],
                  ["Payback", "6–8 Yrs", "5–6 Yrs", "Faster"]],
                 col_w=[2.6, 1.9, 1.9, 1.8], row_h=0.5)
    # side KPI boxes
    K.glow_frame_small(s, 9.4, 2.0, 3.3, 1.35, "400+ MW", "Total Identified", "00D9FF")
    K.glow_frame_small(s, 9.4, 3.55, 3.3, 1.35, "€1.78B", "Total Investment", "A35BFF")
    K.glow_frame_small(s, 9.4, 5.1, 3.3, 1.35, "55%", "Portfolio Margin", "18F4D2")
    footer(s, 11)
    return s


# ============================================================ 12 PARTNER CARDS LAYOUT
def s12_partnercards():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    plus_pattern(s, 10.4, 0.2, 2.7, 2.0)
    eyebrow(s, "Ecosystem")
    section_heading(s, "PARTNER CARDS LAYOUT", y=0.85, size=28)
    partners = [("VERTIV", "Cooling and power infrastructure systems placeholder description."),
                ("TERNA", "National grid operator and connection authority placeholder."),
                ("ABB", "Electrification and automation technology placeholder."),
                ("SCHNEIDER", "Energy management and digital automation placeholder.")]
    yy = 1.9
    for name, desc in partners:
        card = rect(s, 0.7, yy, 11.9, 1.05, fill="071C4D", line="A35BFF", lw=1.1,
                    line_alpha=0.6, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
        add_glow(card, "A35BFF", 8, 0.25)
        logo = rect(s, 0.9, yy + 0.18, 2.0, 0.68, fill="081A48", line="00D9FF", lw=0.8,
                    line_alpha=0.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        text(s, 0.9, yy + 0.18, 2.0, 0.68,
             [{"t": name, "size": 13, "color": "FFFFFF", "font": "Inter", "bold": True,
               "spacing": 1}], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        text(s, 3.2, yy, 9.1, 1.05,
             [{"t": desc, "size": 10.5, "color": "B8C5E0", "font": "Inter"}],
             anchor=MSO_ANCHOR.MIDDLE)
        yy += 1.18
    footer(s, 12)
    return s


# ============================================================ 13 THANK YOU
def s13_closing():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    network_polygon(s, -0.3, -0.3, 4.5, 3.5, n=14, seed=7)
    network_polygon(s, 9.0, 4.0, 4.5, 3.5, n=14, seed=11)
    floor_grid(s, 0, 5.2, SW, 2.3)
    wave(s, 0, 5.5, SW, 1.9, layers=6, alpha=0.24)
    X.corner_brackets(s, 0.35, 0.3, 12.63, 6.9, size=0.5, color="A35BFF", lw=2.0, alpha=0.7)
    glow_ring(s, SW / 2, 2.4, 0.9)
    X.grad_text(s, 0, 3.45, SW, 1.0, "THANK YOU", size=64, c1="A35BFF", c2="00D9FF",
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 0, 4.5, SW, 0.4,
         [{"t": "Powering Italy's Digital Future — contact placeholder", "size": 12,
           "color": "B8C5E0", "font": "Inter", "spacing": 1}], align=PP_ALIGN.CENTER)
    footer(s, 13)
    return s


# ============================================================ COMPONENT LIBRARY
def s_library():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    eyebrow(s, "Design System")
    section_heading(s, "COMPONENT LIBRARY", y=0.8, size=28)
    def lbl(x, y, t):
        text(s, x, y, 2.4, 0.25, [{"t": t, "size": 8, "color": "00D9FF", "font": "Inter",
                                 "bold": True, "spacing": 1}])
    lbl(0.55, 1.5, "01 · KPI CARD V2")
    K.kpi_card(s, 0.55, 1.75, 2.0, 1.2, "300 MW", "Capacity placeholder", "00D9FF")
    lbl(2.75, 1.5, "02 · GLOW FRAME SMALL")
    K.glow_frame_small(s, 2.75, 1.75, 2.1, 1.2, "400+ MW", "Total identified", "A35BFF")
    lbl(5.1, 1.5, "03 · GLOW CARD LARGE")
    K.glow_card_large(s, 5.1, 1.75, 1.7, 2.4, "01", "Sustainability & Efficiency")
    lbl(7.0, 1.5, "07 · FINANCIAL MINI CARDS")
    K.fin_card(s, 7.0, 1.75, 1.7, 1.0, "48%", "EBITDA Margin", "18F4D2")
    K.fin_card(s, 8.8, 1.75, 1.7, 1.0, "€1.78B", "Investment", "C34CFF")
    lbl(10.7, 1.5, "11 · MACRO CARD")
    K.macro_card(s, 10.6, 1.75, 2.2, 2.4, "AI", "Demand", "Body placeholder text.", dark=True)
    lbl(0.55, 3.35, "04 · DATA TABLE")
    K.data_table(s, 0.7, 3.6, 4.4, ["Param", "A", "B"],
                 [["Revenue", "€3M", "€31M"], ["Margin", "48%", "55%"]],
                 col_w=[2.0, 1.2, 1.2], row_h=0.36)
    lbl(5.4, 3.35, "05 · TECH SPEC TABLE")
    K.tech_spec_table(s, 5.4, 3.65, 2.6, [("Location", "Rome"), ("Capacity", "300 MW"),
                                          ("Area", "137k m²")])
    lbl(8.4, 3.35, "08 · ROADMAP TIMELINE")
    K.roadmap_timeline(s, 8.7, 3.75, 3.9, [("1", "Filing", "M0"), ("RTB", "Ready", "M18"),
                                           ("3", "Build", "M44")], milestone_idx=1)
    lbl(0.55, 5.2, "09 · VERTICAL TIMELINE")
    K.vertical_timeline(s, 0.7, 5.4, 1.7, [("1", "Origination", "Placeholder."),
                                           ("2", "Construction", "Placeholder.")])
    lbl(5.4, 5.2, "06 · COMPARISON CARD")
    K.comparison_card(s, 5.4, 5.4, 3.0, 1.7, "RTB", "Option 1", "Body.",
                      ["Bullet one"], "Multiplier", "5x–7x")
    lbl(8.7, 5.2, "10 · PARTNER CONTAINER")
    K.partner_container(s, 8.7, 5.4, 3.9, 1.65, ["VERTIV", "TERNA", "ABB", "STMG"], cols=4)
    footer(s, 14)
    return s


# ============================================================ COLOR PALETTE
def s_palette():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    eyebrow(s, "Design System")
    section_heading(s, "COLOR PALETTE", y=0.8, size=28)
    groups = [("DARK NAVY", ["03153E", "041B4D", "071C4D", "0B234F"]),
              ("CYAN NEON", ["00D9FF", "28D8FF", "4CCBFF"]),
              ("PURPLE NEON", ["A35BFF", "C34CFF", "D14EFF"]),
              ("GREEN ACCENT", ["18F4D2"]),
              ("LIGHT / BG", ["F5F7FB", "FFFFFF"]),
              ("TEXT", ["0B1220", "FFFFFF", "B8C5E0"])]
    x0 = 0.55
    cw = 2.0
    for gi, (gname, cols) in enumerate(groups):
        gx = x0 + (gi % 3) * 4.2
        gy = 1.7 + (gi // 3) * 2.6
        text(s, gx, gy, 4.0, 0.3, [{"t": gname, "size": 11, "color": "00D9FF",
                                    "font": "Inter", "bold": True, "spacing": 1}])
        for ci, col in enumerate(cols):
            sw = rect(s, gx + ci * 1.0, gy + 0.4, 0.9, 1.3, fill=col, line="FFFFFF",
                      lw=0.5, line_alpha=0.2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
            tcol = "0B1220" if col in ("F5F7FB", "FFFFFF", "18F4D2", "00D9FF", "28D8FF", "4CCBFF") else "FFFFFF"
            text(s, gx + ci * 1.0, gy + 1.25, 0.9, 0.4,
                 [{"t": "#" + col, "size": 7, "color": tcol, "font": "Inter", "bold": True}],
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 15)
    return s


# ============================================================ TYPOGRAPHY
def s_typography():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    eyebrow(s, "Design System")
    section_heading(s, "TYPOGRAPHY", y=0.8, size=28)
    # Title family
    text(s, 0.55, 1.7, 6, 0.3, [{"t": "DISPLAY / TITLES — BEBAS NEUE", "size": 10,
                                 "color": "00D9FF", "font": "Inter", "bold": True, "spacing": 1.5}])
    text(s, 0.55, 2.05, 7.5, 1.0, [{"t": "AION DATA CENTERS", "size": 48, "color": "FFFFFF",
                                    "font": "Bebas Neue", "spacing": 1.5}])
    text(s, 0.55, 3.0, 7.5, 0.4, [{"t": "Fallback: Oswald / Arial Narrow", "size": 11,
                                   "color": "B8C5E0", "font": "Inter"}])
    neon_divider(s, 0.58, 3.5, 7.0)
    text(s, 0.55, 3.7, 6, 0.3, [{"t": "BODY — INTER", "size": 10, "color": "A35BFF",
                                 "font": "Inter", "bold": True, "spacing": 1.5}])
    text(s, 0.55, 4.05, 7.5, 0.4, [{"t": "Heading Bold 18pt — Inter SemiBold", "size": 18,
                                    "color": "FFFFFF", "font": "Inter", "bold": True}])
    text(s, 0.55, 4.55, 7.5, 0.4, [{"t": "Body 11pt — The quick brown fox jumps over the lazy dog. 0123456789",
                                    "size": 11, "color": "B8C5E0", "font": "Inter"}])
    text(s, 0.55, 5.0, 7.5, 0.4, [{"t": "Caption 8.5pt — supporting label placeholder", "size": 8.5,
                                   "color": "B8C5E0", "font": "Inter"}])
    text(s, 0.55, 5.4, 7.5, 0.4, [{"t": "Fallback: Montserrat / Arial", "size": 11,
                                   "color": "B8C5E0", "font": "Inter"}])
    # scale card
    card = rect(s, 8.6, 1.7, 4.2, 4.4, fill="071C4D", line="00D9FF", lw=1.0,
                line_alpha=0.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    text(s, 8.85, 1.9, 3.8, 0.3, [{"t": "TYPE SCALE", "size": 10, "color": "00D9FF",
                                   "font": "Inter", "bold": True, "spacing": 1.5}])
    scale = [("Display", "48–80 pt", "Bebas Neue"), ("H1 Section", "26–30 pt", "Bebas Neue"),
             ("H2 Card", "15–18 pt", "Inter Bold"), ("Body", "10–11 pt", "Inter"),
             ("Caption", "8–9 pt", "Inter"), ("Eyebrow", "10 pt · +200 tracking", "Inter Bold")]
    yy = 2.35
    for nm, sz, fam in scale:
        text(s, 8.85, yy, 1.5, 0.3, [{"t": nm, "size": 10, "color": "FFFFFF", "font": "Inter", "bold": True}])
        text(s, 10.3, yy, 1.3, 0.3, [{"t": sz, "size": 9.5, "color": "4CCBFF", "font": "Inter"}])
        text(s, 11.5, yy, 1.2, 0.3, [{"t": fam, "size": 8.5, "color": "B8C5E0", "font": "Inter"}])
        line(s, 8.85, yy + 0.4, 12.55, yy + 0.4, color="4CCBFF", w=0.5, alpha=0.15)
        yy += 0.58
    footer(s, 16)
    return s


# ============================================================ USAGE RULES
def s_usage():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    eyebrow(s, "Design System")
    section_heading(s, "USAGE RULES", y=0.8, size=28)
    rules = [
        ("✓ DO", "00D9FF", [
            "Keep safe margins ≥ 0.55in on every edge.",
            "Use navy backgrounds for dark slides, #F5F7FB for light.",
            "Pair cyan with purple for neon glow borders.",
            "Duplicate components — never rebuild from scratch.",
            "Keep all text inside its container box.",
            "Use Bebas Neue for display, Inter for body."]),
        ("✗ DON'T", "C34CFF", [
            "Don't overlap cards or let glows collide.",
            "Don't stretch logos or use raster screenshots.",
            "Don't mix more than two accent colors per card.",
            "Don't place text outside shape boundaries.",
            "Don't use drop shadows on dark slides (use glow).",
            "Don't alter the core palette hex values."])]
    for gi, (hd, col, items) in enumerate(rules):
        gx = 0.7 + gi * 6.3
        card = rect(s, gx, 1.7, 5.8, 4.7, fill="071C4D", line=col, lw=1.3,
                    line_alpha=0.7, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
        add_glow(card, col, 12, 0.3)
        text(s, gx + 0.3, 1.95, 5.2, 0.4, [{"t": hd, "size": 18, "color": col,
                                            "font": "Bebas Neue", "spacing": 1}])
        yy = 2.65
        for it in items:
            oval(s, gx + 0.42, yy + 0.1, 0.05, fill=col)
            text(s, gx + 0.6, yy - 0.04, 5.0, 0.5,
                 [{"t": it, "size": 10.5, "color": "FFFFFF", "font": "Inter"}])
            yy += 0.58
    footer(s, 17)
    return s


# ============================================================ UNIT ECONOMICS (donut)
def s_unit():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    plus_pattern(s, 10.4, 0.2, 2.7, 2.0)
    eyebrow(s, "Unit Economics")
    section_heading(s, "200 MW BASELINE OPERATIONS", y=0.85, size=26)
    # Revenue engine card
    rcard = rect(s, 0.7, 1.9, 3.6, 4.4, fill="071C4D", line="00D9FF", lw=1.3,
                 line_alpha=0.7, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    add_glow(rcard, "00D9FF", 12, 0.35)
    text(s, 0.95, 2.15, 3.1, 0.4, [{"t": "REVENUE ENGINE", "size": 11, "color": "FFFFFF",
                                    "font": "Inter", "bold": True, "spacing": 1}])
    X.grad_text(s, 0.95, 3.1, 3.1, 1.0, "€1.20B", size=40, c1="00D9FF", c2="A35BFF",
                anchor=MSO_ANCHOR.MIDDLE)
    text(s, 0.95, 4.2, 3.1, 0.7, [{"t": "Year 1 Revenue (200 MW base)", "size": 11,
                                   "color": "B8C5E0", "font": "Inter"}])
    text(s, 0.95, 5.6, 3.1, 0.4, [{"t": "Base tariff: €500K/MW/month", "size": 9.5,
                                   "color": "4CCBFF", "font": "Inter"}])
    # OPEX donut
    text(s, 4.7, 1.95, 3.6, 0.3, [{"t": "OPEX BREAKDOWN (77% MARGIN)", "size": 10,
                                   "color": "00D9FF", "font": "Inter", "bold": True, "spacing": 1}])
    segs = [("Element", 0.21, "00D9FF"), ("OPEX", 0.34, "A35BFF"),
            ("Operating", 0.15, "18F4D2"), ("Other", 0.30, "C34CFF")]
    X.donut(s, 6.1, 4.0, 1.25, segs, title="77%")
    X.donut_legend(s, 4.75, 5.55, segs)
    # Yield metrics
    text(s, 8.9, 1.95, 3.8, 0.3, [{"t": "YIELD METRICS", "size": 10, "color": "A35BFF",
                                   "font": "Inter", "bold": True, "spacing": 1}])
    yields = [("EBITDA (Yr1)", "23.0%"), ("Net Operating Income", "14.6%"),
              ("DSCR", "1.41x"), ("Cash Yield (Yr1)", "6.2%")]
    yy = 2.4
    for lbl, val in yields:
        c = rect(s, 8.9, yy, 3.8, 0.78, fill="081A48", line="A35BFF", lw=1.0, line_alpha=0.6,
                 shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.14)
        add_glow(c, "A35BFF", 6, 0.25)
        text(s, 9.15, yy, 2.4, 0.78, [{"t": lbl, "size": 10.5, "color": "FFFFFF",
                                       "font": "Inter"}], anchor=MSO_ANCHOR.MIDDLE)
        text(s, 11.3, yy, 1.15, 0.78, [{"t": val, "size": 17, "color": "4CCBFF",
                                        "font": "Bebas Neue"}], align=PP_ALIGN.RIGHT,
             anchor=MSO_ANCHOR.MIDDLE)
        yy += 0.95
    footer(s)
    return s


# ============================================================ CAPEX ARCHITECTURE (icon grid)
def s_capex():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    network_polygon(s, 9.6, -0.2, 4.0, 3.0, n=12, seed=4)
    eyebrow(s, "Capital Expenditure Architecture")
    section_heading(s, "200 MW BASELINE", y=0.85, size=28)
    pill = rect(s, 4.4, 1.6, 4.5, 0.55, fill="071C4D", line="00D9FF", lw=1.2,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    add_glow(pill, "00D9FF", 8, 0.4)
    text(s, 4.4, 1.6, 4.5, 0.55, [{"t": "TOTAL CAPEX  ·  €1,307,047,100", "size": 12,
                                   "color": "FFFFFF", "font": "Inter", "bold": True, "spacing": 1}],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    items = [("▲", "Land & Construction", "€300M", "00D9FF"),
             ("≈", "Electrical Systems", "€290M", "A35BFF"),
             ("◇", "Consultancy & Design", "€201.8M", "4CCBFF"),
             ("△", "Fire & HVAC Systems", "€170M", "18F4D2"),
             ("○", "Fire Suppression", "€30M", "C34CFF"),
             ("◆", "Renewables / Trigeneration", "€150M", "00D9FF"),
             ("■", "IT Rack & Security", "€90M", "A35BFF"),
             ("?", "Contingency (10%)", "€105.1M", "4CCBFF")]
    X.icon_chip_grid(s, 0.7, 2.45, 11.9, items, cols=4, ch=1.05, gap=0.2)
    text(s, 0.7, 5.95, 11.9, 0.4,
         [{"t": "Metric benchmark = €6.54M/MW (consistent with Tier IV infrastructure standards).",
           "size": 10, "color": "B8C5E0", "font": "Inter"}], align=PP_ALIGN.CENTER)
    footer(s)
    return s


# ============================================================ RISK DIAGNOSTICS (matrix)
def s_risk():
    s = newslide()
    bg_gradient(s, ("03153E", "071C4D"), 70)
    plus_pattern(s, 10.4, 0.2, 2.7, 2.0)
    eyebrow(s, "Transparent Risk Diagnostics")
    section_heading(s, "IMPACT vs. MITIGATION", y=0.85, size=28)
    X.risk_matrix(s, 2.4, 1.9, 9.7, 4.3, [
        ("Offtaker / Revenue", 0.04, 0.92, "C34CFF"),
        ("Permitting", 0.40, 0.55, "A35BFF"),
        ("Construction Cost", 0.62, 0.55, "A35BFF"),
        ("Golden Power Act", 0.40, 0.30, "4CCBFF"),
        ("Water / Cooling", 0.62, 0.30, "4CCBFF"),
        ("Grid Power (STMG)", 0.62, 0.10, "00D9FF"),
        ("Seismic Class", 0.93, 0.10, "00D9FF"),
    ], xlabel="Mitigation Status / Residual Risk", ylabel="Impact Factor")
    footer(s)
    return s


# ============================================================ ECOSYSTEM (hub & spoke)
def s_ecosystem():
    s = newslide()
    bg_gradient(s, ("041B4D", "03153E"), 110)
    network_polygon(s, 9.2, 4.0, 4.2, 3.4, n=14, seed=6)
    eyebrow(s, "Execution Engine")
    section_heading(s, "SPONSORS & CORE ADVISORY NETWORK", y=0.85, size=26)
    X.hub_spoke(s, SW / 2, 4.25, 2.05, [
        "OBH Lawyers", "Pexapark", "Lombardini22", "Advisory TNA",
        "Bruno Del Prete", "STIMP Srl"], hub_label="AION")
    footer(s)
    return s


# ----------------------------------------------------------- BUILD ALL
for fn in [s01_cover, s02_divider, s03_kpi, s04_macro, s05_options, s06_case,
           s07_edge, s08_financial, s_unit, s_capex, s09_invest, s_risk,
           s10_partners, s_ecosystem, s12_partnercards, s11_table, s13_closing,
           s_library, s_palette, s_typography, s_usage]:
    fn()

OUT = "AION_Design_System_Template_v2.pptx"
prs.save(OUT)
print("Saved", OUT, "with", len(prs.slides._sldIdLst), "slides")
