"""Reusable light-bulb drawings (Short #4 / Long #4): bulb(), led_bulb(), candle(), gas_lamp(), heat_rgb(), electrons_on_path()."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, ease_io, back, prog, rrect, text, glow_circle, pill,
                    CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo

GLASS = (0.75, 0.88, 1.0); METAL = (0.72, 0.74, 0.8); METAL_D = (0.45, 0.47, 0.55)
OXY = (0.95, 0.35, 0.35)

def heat_rgb(h):
    """0 = cold dark grey, 0.35 dull red, 0.6 orange, 0.8 yellow, 1 = yellowish white."""
    stops = [(0.0, (0.35, 0.33, 0.35)), (0.3, (0.75, 0.08, 0.05)), (0.55, (1.0, 0.42, 0.05)),
             (0.78, (1.0, 0.8, 0.25)), (1.0, (1.0, 0.97, 0.85))]
    h = clamp(h)
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if h <= b:
            k = (h - a) / (b - a); return tuple(ca[i] + (cb[i] - ca[i]) * k for i in range(3))
    return stops[-1][1]

def _globe_path(cr, s):
    """Classic bulb outline centred on globe centre (0,0); neck down to y=150*s."""
    r = 100 * s
    cr.new_path()
    cr.arc(0, 0, r, math.radians(130), math.radians(50))
    cr.curve_to(r * 0.55, r * 0.95, r * 0.42, r * 1.1, r * 0.42, r * 1.42)
    cr.line_to(-r * 0.42, r * 1.42)
    cr.curve_to(-r * 0.42, r * 1.1, -r * 0.55, r * 0.95, r * math.cos(math.radians(130)), r * math.sin(math.radians(130)))
    cr.close_path()

def bulb(cr, x, y, s=1.0, heat=0.0, a=1.0, filament="loop", glow=True, t=0.0, base=True, broken=False):
    """Incandescent bulb. (x,y) = globe centre, globe radius 100*s. heat 0..1 drives filament colour and glow."""
    if a <= 0 or s <= 0: return
    cr.save(); cr.translate(x, y)
    col = heat_rgb(heat)
    if glow and heat > 0.45:
        g = (heat - 0.45) / 0.55
        glow_circle(cr, 0, -10 * s, 330 * s * (0.6 + 0.4 * g), (1.0, 0.82, 0.4), 0.55 * g * a)
        glow_circle(cr, 0, -10 * s, 150 * s, (1, 0.95, 0.8), 0.5 * g * a)
    # glass
    _globe_path(cr, s)
    gfill = 0.10 + (0.35 * clamp((heat - 0.5) / 0.5) if glow else 0)
    cr.set_source_rgba(1.0, 0.95, 0.8, gfill * a) if heat > 0.5 else cr.set_source_rgba(*GLASS, 0.10 * a)
    cr.fill_preserve(); cr.set_source_rgba(*GLASS, 0.75 * a); cr.set_line_width(5 * s); cr.stroke()
    # highlight
    cr.new_path(); cr.arc(0, 0, 78 * s, math.radians(200), math.radians(245)); cr.set_source_rgba(1, 1, 1, 0.55 * a)
    cr.set_line_width(9 * s); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    # stem and support wires
    cr.new_path(); cr.move_to(-14 * s, 142 * s); cr.line_to(-8 * s, 70 * s); cr.line_to(8 * s, 70 * s); cr.line_to(14 * s, 142 * s); cr.close_path()
    cr.set_source_rgba(*GLASS, 0.35 * a); cr.fill()
    cr.new_path(); cr.move_to(-6 * s, 80 * s); cr.line_to(-34 * s, -10 * s); cr.move_to(6 * s, 80 * s); cr.line_to(34 * s, -10 * s)
    cr.set_source_rgba(*METAL, a); cr.set_line_width(3.5 * s); cr.stroke()
    # filament
    cr.new_path()
    if filament == "loop":
        cr.move_to(-34 * s, -10 * s); cr.curve_to(-40 * s, -70 * s, 40 * s, -70 * s, 34 * s, -10 * s)
    elif filament == "coil":
        n = 9; x0, x1, yy = -38 * s, 38 * s, -18 * s
        cr.move_to(-34 * s, -10 * s); cr.line_to(x0, yy)
        for i in range(n * 8 + 1):
            u = i / (n * 8); xx = x0 + (x1 - x0) * u; ph = u * n * 2 * math.pi
            cr.line_to(xx + 3 * s * math.cos(ph), yy - 9 * s * math.sin(ph))
        cr.line_to(34 * s, -10 * s)
    else:  # zigzag (bamboo / carbon horseshoe)
        cr.move_to(-34 * s, -10 * s); cr.line_to(-34 * s, -55 * s); cr.curve_to(-30 * s, -80 * s, 30 * s, -80 * s, 34 * s, -55 * s); cr.line_to(34 * s, -10 * s)
    if broken:
        cr.set_source_rgba(0.3, 0.3, 0.3, a); cr.set_line_width(4 * s); cr.set_dash([10 * s, 12 * s]); cr.stroke(); cr.set_dash([])
    else:
        if heat > 0.4:
            cr.save(); cr.set_source_rgba(*col, 0.45 * a); cr.set_line_width(14 * s); cr.stroke_preserve(); cr.restore()
        cr.set_source_rgba(*col, a); cr.set_line_width(5 * s); cr.stroke()
    # base
    if base:
        for i in range(4):
            cr.new_path(); rrect(cr, -44 * s, (142 + i * 18) * s, 88 * s, 16 * s, 7 * s)
            cr.set_source_rgba(*(METAL if i % 2 == 0 else METAL_D), a); cr.fill()
        cr.new_path(); cr.move_to(-30 * s, 214 * s); cr.curve_to(-20 * s, 240 * s, 20 * s, 240 * s, 30 * s, 214 * s); cr.close_path()
        cr.set_source_rgba(0.18, 0.18, 0.22, a); cr.fill()
        cr.new_path(); cr.arc(0, 236 * s, 9 * s, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill()
    cr.restore()

def led_bulb(cr, x, y, s=1.0, on=1.0, a=1.0):
    """Modern LED bulb: frosted dome, white plastic body, small chip glow."""
    if a <= 0: return
    cr.save(); cr.translate(x, y)
    if on > 0:
        glow_circle(cr, 0, -10 * s, 300 * s, (0.85, 0.93, 1.0), 0.45 * on * a)
    cr.new_path(); cr.arc(0, 0, 100 * s, math.radians(150), math.radians(30))
    cr.line_to(62 * s, 70 * s); cr.line_to(-62 * s, 70 * s); cr.close_path()
    cr.set_source_rgba(0.95 + 0.05 * on, 0.97, 1.0, (0.55 + 0.45 * on) * a); cr.fill()
    cr.new_path(); rrect(cr, -66 * s, 66 * s, 132 * s, 26 * s, 8 * s); cr.set_source_rgba(0.92, 0.92, 0.95, a); cr.fill()
    cr.new_path(); cr.move_to(-62 * s, 92 * s); cr.line_to(62 * s, 92 * s); cr.line_to(44 * s, 142 * s); cr.line_to(-44 * s, 142 * s); cr.close_path()
    cr.set_source_rgba(0.85, 0.86, 0.9, a); cr.fill()
    for i in range(3):
        cr.new_path(); rrect(cr, -40 * s, (142 + i * 18) * s, 80 * s, 16 * s, 7 * s); cr.set_source_rgba(*(METAL if i % 2 == 0 else METAL_D), a); cr.fill()
    cr.new_path(); cr.arc(0, 210 * s, 9 * s, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill()
    cr.restore()

def candle(cr, x, y, s=1.0, t=0.0, a=1.0, seed=0):
    if a <= 0: return
    fl = 1 + 0.12 * math.sin(t * 13 + seed) + 0.06 * math.sin(t * 29 + seed * 2)
    glow_circle(cr, x, y - 130 * s, 160 * s * fl, AMBER, 0.35 * a)
    cr.new_path(); rrect(cr, x - 26 * s, y - 110 * s, 52 * s, 110 * s, 8 * s); cr.set_source_rgba(0.95, 0.9, 0.78, a); cr.fill()
    cr.new_path(); cr.move_to(x, y - 110 * s); cr.line_to(x, y - 122 * s); cr.set_source_rgba(0.2, 0.2, 0.2, a); cr.set_line_width(3 * s); cr.stroke()
    cr.save(); cr.translate(x + 3 * s * math.sin(t * 7 + seed), y - 140 * s); cr.scale(1, fl)
    cr.new_path(); cr.move_to(0, -34 * s); cr.curve_to(16 * s, -10 * s, 14 * s, 14 * s, 0, 16 * s); cr.curve_to(-14 * s, 14 * s, -16 * s, -10 * s, 0, -34 * s)
    cr.set_source_rgba(1, 0.7, 0.15, a); cr.fill()
    cr.new_path(); cr.arc(0, 6 * s, 7 * s, 0, 6.283); cr.set_source_rgba(1, 0.95, 0.7, a); cr.fill()
    cr.restore()

def gas_lamp(cr, x, y, s=1.0, t=0.0, a=1.0):
    """Street gas lamp; (x,y) = ground point."""
    if a <= 0: return
    cr.new_path(); rrect(cr, x - 9 * s, y - 420 * s, 18 * s, 420 * s, 6 * s); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.fill()
    fl = 1 + 0.08 * math.sin(t * 11 + x)
    glow_circle(cr, x, y - 470 * s, 170 * s * fl, AMBER, 0.3 * a)
    cr.new_path(); cr.move_to(x - 45 * s, y - 420 * s); cr.line_to(x + 45 * s, y - 420 * s); cr.line_to(x + 60 * s, y - 520 * s); cr.line_to(x - 60 * s, y - 520 * s); cr.close_path()
    cr.set_source_rgba(1, 0.8, 0.35, 0.55 * a); cr.fill_preserve(); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.set_line_width(6 * s); cr.stroke()
    cr.new_path(); cr.move_to(x - 70 * s, y - 520 * s); cr.line_to(x, y - 570 * s); cr.line_to(x + 70 * s, y - 520 * s); cr.close_path(); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.fill()

def electrons_on_path(cr, pts, t, n=12, speed=0.25, a=1.0, col=CYAN, r=8):
    """Dots flowing along a polyline pts."""
    segs = []; total = 0
    for p, q in zip(pts, pts[1:]):
        d = math.hypot(q[0] - p[0], q[1] - p[1]); segs.append((p, q, d)); total += d
    for i in range(n):
        u = ((i / n) + t * speed) % 1 * total
        for p, q, d in segs:
            if u <= d:
                k = u / d if d else 0; px, py = p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k
                glow_circle(cr, px, py, r * 2.2, col, 0.5 * a); cr.new_path(); cr.arc(px, py, r, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
                break
            u -= d

def bust(cr, x, y, r, a=1.0, col=CYAN):
    """Generic person silhouette (no real likeness)."""
    if a <= 0 or r <= 0: return
    glow_circle(cr, x, y, r * 1.3, col, 0.18 * a)
    cr.new_path(); cr.arc(x, y - r * 0.32, r * 0.36, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.new_path(); cr.move_to(x - r * 0.72, y + r * 0.78); cr.curve_to(x - r * 0.72, y + r * 0.1, x + r * 0.72, y + r * 0.1, x + r * 0.72, y + r * 0.78); cr.close_path()
    cr.set_source_rgba(*col, a); cr.fill()
