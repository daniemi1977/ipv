#!/usr/bin/env python3
"""Generate AION design-system vector assets as SVG files."""
import math, random, os

OUT = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(OUT, exist_ok=True)

CYAN = "#00D9FF"
CYAN2 = "#28D8FF"
PURPLE = "#A35BFF"
PURPLE2 = "#C34CFF"
GREEN = "#18F4D2"
NAVY = "#03153E"


def write(name, body):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(body)
    print("wrote", name)


# ------------------------------------------------------------------ #
# 1. Network polygon (top-right)  — thin triangles + nodes
# ------------------------------------------------------------------ #
def network_polygon(seed, name, anchor="tr", w=800, h=800, n=22):
    random.seed(seed)
    pts = []
    for _ in range(n):
        x = random.uniform(0, w)
        y = random.uniform(0, h)
        # bias density toward the anchor corner
        if anchor == "tr":
            x = w - (w - x) * random.uniform(0.4, 1.0)
            y = y * random.uniform(0.4, 1.0)
        elif anchor == "tl":
            x = x * random.uniform(0.4, 1.0)
            y = y * random.uniform(0.4, 1.0)
        elif anchor == "bl":
            x = x * random.uniform(0.4, 1.0)
            y = h - (h - y) * random.uniform(0.4, 1.0)
        pts.append((x, y))

    lines = []
    nodes = []
    for i, (x1, y1) in enumerate(pts):
        # connect to nearest 3 neighbours
        d = sorted(((math.hypot(x1 - x2, y1 - y2), j)
                    for j, (x2, y2) in enumerate(pts) if j != i))
        for _, j in d[:3]:
            x2, y2 = pts[j]
            lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
        nodes.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{random.uniform(2,4):.1f}"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="ng" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{PURPLE}"/>
    </linearGradient>
  </defs>
  <g stroke="url(#ng)" stroke-width="0.8" opacity="0.18" fill="none">
    {''.join(lines)}
  </g>
  <g fill="url(#ng)" opacity="0.5">
    {''.join(nodes)}
  </g>
</svg>'''
    write(name, svg)


network_polygon(11, "network_polygon_top_right.svg", "tr")
network_polygon(27, "network_polygon_bottom_left.svg", "bl")


# ------------------------------------------------------------------ #
# 2. Plus pattern — diagonal matrix of "+", cyan -> purple
# ------------------------------------------------------------------ #
def plus_pattern():
    w, h = 900, 600
    step = 34
    plus = []
    for yi, y in enumerate(range(20, h, step)):
        for xi, x in enumerate(range(20, w, step)):
            # diagonal cut: only draw where x+y under threshold band
            t = (x + y) / (w + h)
            if t > 0.72:
                continue
            op = 0.7 - t * 0.45
            s = 5
            plus.append(
                f'<path d="M{x-s},{y} h{2*s} M{x},{y-s} v{2*s}" opacity="{op:.2f}"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="pg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{PURPLE2}"/>
    </linearGradient>
  </defs>
  <g stroke="url(#pg)" stroke-width="1.6" stroke-linecap="round">
    {''.join(plus)}
  </g>
</svg>'''
    write("plus_pattern_cyan_purple.svg", svg)


plus_pattern()


# ------------------------------------------------------------------ #
# 3. Floor grid — perspective horizontal grid
# ------------------------------------------------------------------ #
def floor_grid():
    w, h = 1280, 420
    vx = w / 2          # vanishing x
    vy = -260           # vanishing point above frame
    lines = []
    # vertical converging lines
    for i in range(-14, 15):
        bx = w / 2 + i * (w / 14)
        lines.append(f'<line x1="{bx:.1f}" y1="{h}" x2="{vx:.1f}" y2="{vy}"/>')
    # horizontal lines, spacing grows toward viewer
    for k in range(1, 14):
        t = k / 14
        y = h - (h) * (1 - math.pow(1 - t, 2))
        lines.append(f'<line x1="0" y1="{y:.1f}" x2="{w}" y2="{y:.1f}"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="fg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{CYAN2}" stop-opacity="1"/>
    </linearGradient>
  </defs>
  <g stroke="url(#fg)" stroke-width="1" opacity="0.16" fill="none">
    {''.join(lines)}
  </g>
</svg>'''
    write("floor_grid.svg", svg)


floor_grid()


# ------------------------------------------------------------------ #
# 4. Wave background — thin layered waves
# ------------------------------------------------------------------ #
def wave_background():
    w, h = 1280, 360
    waves = []
    for idx in range(6):
        amp = 26 + idx * 6
        yb = 120 + idx * 32
        phase = idx * 0.8
        pts = []
        for x in range(0, w + 1, 16):
            y = yb + amp * math.sin(x / 150 + phase)
            pts.append(f'{x},{y:.1f}')
        op = 0.22 - idx * 0.025
        waves.append(
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="url(#wg)" stroke-width="1.4" opacity="{op:.2f}"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="wg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="50%" stop-color="{GREEN}"/>
      <stop offset="100%" stop-color="{PURPLE}"/>
    </linearGradient>
  </defs>
  {''.join(waves)}
</svg>'''
    write("wave_background.svg", svg)


wave_background()


# ------------------------------------------------------------------ #
# 5. Neon divider — gradient line
# ------------------------------------------------------------------ #
def neon_divider():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 8" width="1000" height="8">
  <defs>
    <linearGradient id="dg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{PURPLE}"/>
    </linearGradient>
  </defs>
  <rect x="0" y="3" width="1000" height="2" rx="1" fill="url(#dg)"/>
</svg>'''
    write("neon_divider.svg", svg)


neon_divider()


# ------------------------------------------------------------------ #
# 6. Glow ring logo placeholder — double ring + audio wave
# ------------------------------------------------------------------ #
def glow_ring():
    cx = cy = 200
    bars = []
    n = 26
    for i in range(n):
        x = 110 + i * (180 / (n - 1))
        amp = 18 * abs(math.sin(i / (n - 1) * math.pi * 2.2)) + 4
        bars.append(
            f'<line x1="{x:.1f}" y1="{cy-amp:.1f}" x2="{x:.1f}" y2="{cy+amp:.1f}" stroke="url(#rg)" stroke-width="3" stroke-linecap="round"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="rg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{PURPLE2}"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <g filter="url(#glow)">
    <circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{CYAN}" stroke-width="3" opacity="0.9"/>
    <circle cx="{cx}" cy="{cy}" r="138" fill="none" stroke="{PURPLE}" stroke-width="2" opacity="0.8"/>
  </g>
  <g opacity="0.95">
    {''.join(bars)}
  </g>
</svg>'''
    write("glow_ring_logo_placeholder.svg", svg)


glow_ring()


# ------------------------------------------------------------------ #
# 7. Isometric data-center render — exploded stacked slabs (from AION 21 deck)
# ------------------------------------------------------------------ #
def iso_datacenter():
    w, h = 700, 620
    cx = w / 2
    sw, sd = 300, 150           # slab half-width / half-depth
    lift = 130
    layers = 3
    edge = [CYAN, PURPLE, CYAN2]
    fills = ["071C4D", "0B234F", "041B4D"]
    parts = []
    for i in range(layers):
        oy = 420 - i * lift
        top = [(cx, oy - sd / 2), (cx + sw / 2, oy), (cx, oy + sd / 2), (cx - sw / 2, oy)]
        pth = " ".join(f"{x:.0f},{y:.0f}" for x, y in top)
        parts.append(f'<polygon points="{pth}" fill="#{fills[i]}" fill-opacity="0.85" '
                     f'stroke="{edge[i]}" stroke-width="2.2"/>')
        for gx in (-0.3, 0, 0.3):
            for gy in (-0.26, 0, 0.26):
                rx = cx + gx * sw * 0.7
                ry = oy + gy * sd * 0.7
                r = 17
                rk = f"{rx:.0f},{ry-r*0.5:.0f} {rx+r:.0f},{ry:.0f} {rx:.0f},{ry+r*0.5:.0f} {rx-r:.0f},{ry:.0f}"
                parts.append(f'<polygon points="{rk}" fill="none" stroke="{edge[i]}" '
                             f'stroke-width="1" stroke-opacity="0.7"/>')
        if i < layers - 1:
            parts.append(f'<line x1="{cx}" y1="{oy}" x2="{cx}" y2="{oy-lift}" '
                         f'stroke="{edge[i]}" stroke-width="1.4" stroke-opacity="0.55"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <filter id="ig" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <g filter="url(#ig)">
    {''.join(parts)}
  </g>
</svg>'''
    write("isometric_datacenter.svg", svg)


iso_datacenter()
print("\nAll assets generated.")
