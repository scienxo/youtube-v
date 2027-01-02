"""Reusable Saturn drawings (Scienxo ep013 / long013: Saturn's rings). Work in 9:16 and 16:9.
saturn(x, y, r, open_=ring opening 0..0.5, rot=tilt of the whole picture, rings=0..1 ring alpha, gap_hi=ring name to highlight,
       cut=0..1 fraction of the ring shown radially from the inside (for 'build-up' reveals), front=False to skip front rings),
ring_band(), RINGS (name -> inner/outer radius in Saturn radii), ice_chunk(), rock_moon(), enceladus(), cassini_craft(),
comet(), bathtub(), blur_saturn() (Galileo's blurry view with 'ears'), shepherd_strand(), balance()."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo

GOLD = (0.93, 0.8, 0.55); TAN = (0.82, 0.66, 0.42); CREAM = (0.97, 0.9, 0.74); ICE = (0.82, 0.92, 1.0); ICE2 = (0.55, 0.75, 0.95)
DUSTY = (0.62, 0.5, 0.38); ROCK = (0.55, 0.52, 0.5)

# name: (inner, outer, colour, alpha)  radii in Saturn equatorial radii
RINGS = {"D": (1.11, 1.235, (0.62, 0.56, 0.5), 0.12), "C": (1.235, 1.525, (0.68, 0.6, 0.52), 0.42),
         "B": (1.525, 1.95, (0.95, 0.87, 0.72), 0.95), "CD": (1.95, 2.025, (0.6, 0.55, 0.5), 0.12),
         "A": (2.025, 2.27, (0.87, 0.8, 0.68), 0.78), "F": (2.32, 2.335, (0.9, 0.88, 0.85), 0.75),
         "G": (2.75, 2.87, (0.7, 0.68, 0.7), 0.16), "E": (3.0, 8.0, (0.7, 0.85, 1.0), 0.07)}
MAIN = ["D", "C", "B", "CD", "A", "F"]

def _band_alpha(rr, seed=0):
    for k in MAIN:
        a0, a1, col, al = RINGS[k]
        if a0 <= rr < a1:
            if k == "A" and 2.205 < rr < 2.222: return col, 0.05
            n = 0.75 + 0.25 * math.sin(rr * 211.0 + seed) * math.sin(rr * 57.0)
            return col, al * n
    return None, 0

def _rings(cr, x, y, r, open_, a, half, cut=1.0, hi=None, extra=()):
    """half: -1 back (far side, y<0), +1 front, 0 both. Draws main rings as many ringlets."""
    cr.save(); cr.translate(x, y)
    if half:
        cr.new_path(); cr.rectangle(-r * 9, 0 if half > 0 else -r * 9, r * 18, r * 9); cr.clip()
    cr.scale(1, max(0.004, open_))
    lim = 1.11 + (2.335 - 1.11) * cut
    rr = 1.11; step = 0.012
    while rr < min(lim, 2.34):
        col, al = _band_alpha(rr)
        if col is not None and al > 0.01:
            if hi:
                inside = RINGS[hi][0] <= rr < RINGS[hi][1]
                if not inside: al *= 0.35
                else: col = tuple(min(1, c * 0.6 + q * 0.4) for c, q in zip(col, AMBER)); al = max(al, 0.55)
            cr.new_path(); cr.arc(0, 0, r * (rr + step / 2), 0, 6.283)
            cr.set_source_rgba(*col, al * a); cr.set_line_width(r * step * 1.9); cr.stroke()
        rr += step
    for name in extra:
        a0, a1, col, al = RINGS[name]
        cr.new_path(); cr.arc(0, 0, r * (a0 + a1) / 2, 0, 6.283); cr.set_source_rgba(*col, (al + (0.25 if name == hi else 0)) * a)
        cr.set_line_width(r * (a1 - a0)); cr.stroke()
    cr.restore()

def globe(cr, x, y, r, a=1.0, lit=-1, t=0.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y)
    cr.new_path(); cr.save(); cr.scale(1, 0.9); cr.arc(0, 0, r, 0, 6.283); cr.restore(); cr.clip()
    bands = [(-1.0, (0.78, 0.62, 0.42)), (-0.72, (0.88, 0.75, 0.52)), (-0.5, (0.95, 0.84, 0.62)), (-0.32, (0.86, 0.7, 0.47)),
             (-0.15, (0.97, 0.9, 0.72)), (0.05, (0.92, 0.8, 0.58)), (0.22, (0.98, 0.9, 0.7)), (0.4, (0.86, 0.72, 0.5)),
             (0.58, (0.93, 0.82, 0.6)), (0.78, (0.76, 0.62, 0.45))]
    for i, (y0, col) in enumerate(bands):
        y1 = bands[i + 1][0] if i + 1 < len(bands) else 1.0
        cr.new_path(); cr.rectangle(-r, y0 * r * 0.9, 2 * r, (y1 - y0) * r * 0.9 + 1); cr.set_source_rgba(*col, a); cr.fill()
    # soft band edges
    for i in range(1, len(bands)):
        cr.new_path(); cr.rectangle(-r, bands[i][0] * r * 0.9 - r * 0.02, 2 * r, r * 0.04); cr.set_source_rgba(1, 1, 1, 0.08 * a); cr.fill()
    g = cairo.RadialGradient(lit * r * 0.45, -r * 0.35, r * 0.1, lit * r * 0.2, -r * 0.1, r * 1.35)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.18 * a); g.add_color_stop_rgba(0.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.02, 0.02, 0.08, 0.85 * a)
    cr.new_path(); cr.rectangle(-r, -r, 2 * r, 2 * r); cr.set_source(g); cr.fill()
    cr.restore()

def saturn(cr, x, y, r, a=1.0, t=0.0, open_=0.28, rot=-0.3, rings=1.0, hi=None, cut=1.0, extra=(), lit=-1, ring_shadow=False):
    if a <= 0 or r <= 0: return
    glow_circle(cr, x, y, r * 2.2, GOLD, 0.16 * a)
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    if rings > 0: _rings(cr, 0, 0, r, open_, a * rings, -1, cut, hi, extra)
    globe(cr, 0, 0, r, a, lit, t)
    if rings > 0 and ring_shadow and open_ > 0.03:
        # thin shadow of the rings across the globe, just below the front rings
        cr.save(); cr.new_path(); cr.save(); cr.scale(1, 0.9); cr.arc(0, 0, r, 0, 6.283); cr.restore(); cr.clip()
        cr.new_path(); cr.save(); cr.scale(1, open_); cr.arc(0, r * 0.35, r * 1.75, 0, 6.283); cr.restore()
        cr.set_source_rgba(0, 0, 0, 0.18 * a * rings); cr.set_line_width(r * 0.1 * max(0.3, open_ * 3)); cr.stroke(); cr.restore()
    if rings > 0: _rings(cr, 0, 0, r, open_, a * rings, 1, cut, hi, extra)
    cr.restore()

def ice_chunk(cr, x, y, r, a=1.0, seed=0, rot=0.0, col=ICE, dirt=0.0):
    if a <= 0 or r <= 0.3: return
    rnd = random.Random(seed); n = 9
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.new_path()
    for i in range(n):
        ang = i / n * 6.283; rr = r * rnd.uniform(0.72, 1.12)
        (cr.move_to if i == 0 else cr.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    cr.close_path()
    c = tuple(ci * (1 - dirt) + d * dirt for ci, d in zip(col, DUSTY))
    g = cairo.RadialGradient(-r * 0.4, -r * 0.4, r * 0.1, 0, 0, r * 1.2)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(0.5, *c, a); g.add_color_stop_rgba(1, c[0] * 0.5, c[1] * 0.55, c[2] * 0.7, a)
    cr.set_source(g); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, 0.35 * a); cr.set_line_width(max(1, r * 0.06)); cr.stroke()
    cr.restore()

def rock_moon(cr, x, y, r, a=1.0, seed=3, col=(0.78, 0.78, 0.8), crater=None, stretch=1.0):
    if a <= 0 or r <= 0: return
    rnd = random.Random(seed)
    cr.save(); cr.translate(x, y); cr.scale(stretch, 1 / max(0.3, stretch ** 0.5))
    cr.new_path(); cr.arc(0, 0, r, 0, 6.283)
    g = cairo.RadialGradient(-r * 0.35, -r * 0.35, r * 0.1, 0, 0, r)
    g.add_color_stop_rgba(0, min(1, col[0] + 0.15), min(1, col[1] + 0.15), min(1, col[2] + 0.15), a); g.add_color_stop_rgba(1, col[0] * 0.45, col[1] * 0.45, col[2] * 0.5, a)
    cr.set_source(g); cr.fill()
    for _ in range(7):
        ang = rnd.uniform(0, 6.283); d = rnd.uniform(0, 0.7) * r; cr_ = rnd.uniform(0.06, 0.16) * r
        cr.new_path(); cr.arc(d * math.cos(ang), d * math.sin(ang), cr_, 0, 6.283); cr.set_source_rgba(0, 0, 0, 0.18 * a); cr.fill()
    if crater:
        cr.new_path(); cr.arc(r * 0.3, -r * 0.05, r * 0.33, 0, 6.283); cr.set_source_rgba(0, 0, 0, 0.3 * a); cr.fill()
        cr.new_path(); cr.arc(r * 0.3, -r * 0.05, r * 0.33, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.3 * a); cr.set_line_width(r * 0.04); cr.stroke()
    cr.restore()

def enceladus(cr, x, y, r, a=1.0, t=0.0, jets=1.0):
    if a <= 0: return
    if jets > 0:
        for k in range(7):
            ang = math.pi / 2 + (k - 3) * 0.13
            for j in range(14):
                ph = (t * 0.5 + j / 14 + k * 0.13) % 1
                d = r * (0.9 + ph * 3.2); spread = (k - 3) * 0.05 * ph
                px = x + d * math.cos(ang + spread); py = y + d * math.sin(ang + spread)
                cr.new_path(); cr.arc(px, py, r * (0.03 + 0.05 * ph), 0, 6.283); cr.set_source_rgba(*ICE, (1 - ph) * 0.75 * a * jets); cr.fill()
        glow_circle(cr, x, y + r * 1.6, r * 1.6, ICE, 0.25 * a * jets)
    glow_circle(cr, x, y, r * 1.5, ICE, 0.25 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283)
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, 0.55, 0.65, 0.75, a); cr.set_source(g); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    for k in range(4):
        cr.new_path(); yy = y + r * (0.5 + k * 0.1); cr.move_to(x - r * 0.45, yy); cr.curve_to(x - r * 0.1, yy - r * 0.08, x + r * 0.1, yy + r * 0.08, x + r * 0.45, yy - r * 0.03)
        cr.set_source_rgba(0.25, 0.6, 0.95, 0.85 * a); cr.set_line_width(r * 0.05); cr.stroke()
    cr.restore()

def cassini_craft(cr, x, y, s=1.0, a=1.0, rot=0.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.new_path(); rrect(cr, -28, -10, 56, 110, 10); cr.set_source_rgba(0.75, 0.62, 0.25, a); cr.fill()  # gold body
    cr.new_path(); rrect(cr, -20, 100, 40, 40, 6); cr.set_source_rgba(0.35, 0.35, 0.4, a); cr.fill()
    cr.new_path(); cr.move_to(-14, 140); cr.line_to(14, 140); cr.line_to(22, 170); cr.line_to(-22, 170); cr.close_path(); cr.set_source_rgba(0.3, 0.3, 0.33, a); cr.fill()
    cr.new_path(); cr.save(); cr.scale(1, 0.3); cr.arc(0, -40 / 0.3, 80, 0, 6.283); cr.restore(); cr.set_source_rgba(0.92, 0.92, 0.95, a); cr.fill()
    cr.new_path(); cr.move_to(0, -40); cr.line_to(0, -75); cr.set_source_rgba(0.9, 0.9, 0.95, a); cr.set_line_width(4); cr.stroke()
    cr.new_path(); cr.move_to(28, 40); cr.line_to(150, 10); cr.set_source_rgba(0.8, 0.8, 0.85, a); cr.set_line_width(3); cr.stroke()
    cr.new_path(); cr.arc(-40, 90, 16, 0, 6.283); cr.set_source_rgba(0.3, 0.3, 0.32, a); cr.fill()
    cr.restore()

def comet(cr, x, y, r, a=1.0, ang=math.pi, t=0.0):
    if a <= 0: return
    for k in range(18):
        d = r * (1 + k * 0.6); w = r * (0.9 - k * 0.04)
        glow_circle(cr, x + d * math.cos(ang), y + d * math.sin(ang), max(2, w), ICE, 0.12 * a * (1 - k / 18))
    ice_chunk(cr, x, y, r, a, seed=9, rot=t * 0.5, dirt=0.35)

def bathtub(cr, x, y, w, h, a=1.0, t=0.0, water=0.55):
    if a <= 0: return
    cr.save(); cr.translate(x, y)
    # water
    wy = h * (1 - water)
    cr.new_path(); cr.move_to(-w / 2, wy)
    for i in range(41):
        xx = -w / 2 + w * i / 40; cr.line_to(xx, wy + 8 * math.sin(i * 0.7 + t * 3))
    cr.line_to(w / 2, h); cr.line_to(-w / 2, h); cr.close_path()
    g = cairo.LinearGradient(0, wy, 0, h); g.add_color_stop_rgba(0, 0.3, 0.65, 0.95, 0.6 * a); g.add_color_stop_rgba(1, 0.1, 0.3, 0.7, 0.75 * a)
    cr.set_source(g); cr.fill()
    # tub outline
    cr.new_path(); cr.move_to(-w / 2 - 20, 0); cr.line_to(-w / 2, h - 60); cr.curve_to(-w / 2, h + 10, -w / 2 + 60, h + 10, -w / 2 + 80, h + 10)
    cr.line_to(w / 2 - 80, h + 10); cr.curve_to(w / 2 - 60, h + 10, w / 2, h + 10, w / 2, h - 60); cr.line_to(w / 2 + 20, 0)
    cr.set_source_rgba(0.95, 0.96, 1, a); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    for sx in (-1, 1):
        cr.new_path(); cr.move_to(sx * (w / 2 - 80), h + 10); cr.line_to(sx * (w / 2 - 60), h + 50); cr.stroke()
    cr.restore()

def blur_saturn(cr, x, y, s=1.0, a=1.0, ears=1.0):
    """Galileo-style blurry view: a round planet with two 'ears' either side."""
    if a <= 0: return
    glow_circle(cr, x, y, 110 * s, CREAM, 0.6 * a)
    cr.new_path(); cr.arc(x, y, 70 * s, 0, 6.283); cr.set_source_rgba(*CREAM, a); cr.fill()
    if ears > 0:
        for sx in (-1, 1):
            glow_circle(cr, x + sx * 118 * s, y, 60 * s, CREAM, 0.85 * a * ears)
            cr.new_path(); cr.arc(x + sx * 118 * s, y, 32 * s, 0, 6.283); cr.set_source_rgba(*CREAM, a * ears); cr.fill()

def particle_field(cr, x0, y0, w, h, a=1.0, t=0.0, n=60, seed=4, rmin=3, rmax=40, drift=40, dirt=0.0):
    rnd = random.Random(seed)
    cr.save(); cr.new_path(); cr.rectangle(x0, y0, w, h); cr.clip()
    for i in range(n):
        r = rmin + (rmax - rmin) * rnd.random() ** 3
        px = x0 + (rnd.random() * w + t * drift * (0.6 + 0.8 * rnd.random())) % (w + 80) - 40
        py = y0 + rnd.random() * h
        ice_chunk(cr, px, py, r, a * rnd.uniform(0.6, 1), seed=i + seed * 100, rot=t * rnd.uniform(-0.5, 0.5), dirt=dirt)
    cr.restore()

def balance(cr, x, y, tilt, a=1.0, w=520):
    """Beam balance. tilt > 0 = left pan lower. Returns (left pan point, right pan point)."""
    if a <= 0: return (x - w / 2, y), (x + w / 2, y)
    cr.new_path(); cr.move_to(x, y); cr.line_to(x - 60, y + 260); cr.line_to(x + 60, y + 260); cr.close_path(); cr.set_source_rgba(*SOFT, a * 0.8); cr.fill()
    dx, dy = w / 2 * math.cos(tilt), w / 2 * math.sin(tilt)
    cr.new_path(); cr.move_to(x - dx, y + dy); cr.line_to(x + dx, y - dy); cr.set_source_rgba(*SOFT, a); cr.set_line_width(10); cr.stroke()
    pts = []
    for sx, sy in ((x - dx, y + dy), (x + dx, y - dy)):
        cr.new_path(); cr.move_to(sx, sy); cr.line_to(sx - 70, sy + 110); cr.move_to(sx, sy); cr.line_to(sx + 70, sy + 110)
        cr.set_source_rgba(*SOFT, 0.7 * a); cr.set_line_width(3); cr.stroke()
        cr.new_path(); cr.save(); cr.translate(sx, sy + 110); cr.scale(1, 0.25); cr.arc(0, 0, 95, 0, math.pi); cr.restore()
        cr.set_source_rgba(*SOFT, a); cr.fill(); pts.append((sx, sy + 105))
    return pts[0], pts[1]
