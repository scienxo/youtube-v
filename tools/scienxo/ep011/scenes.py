"""Short #11: What Is a Black Hole? Uses blackhole_parts.py + space_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from space_parts import star, starfield, sun, earth, astronaut, arrow2, photon_ray, SUNC
from blackhole_parts import (black_hole, bare_hole, spacetime_grid, bent_ray, clock, eht_ring, collapse_star, marble,
                             stretch_body, DISK, RING, VIOLET)

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def stamp(cr, s, y, col, t0, t, size=72):
    b = back(prog(t, t0, 0.5))
    if b <= 0: return
    cr.save(); cr.translate(540, y); cr.rotate(-0.04); cr.scale(b, b)
    cr.select_font_face(HEAD); cr.set_font_size(size); tw = cr.text_extents(s)[4] + 3 * len(s)
    rrect(cr, -tw / 2 - 40, -size * 0.9, tw + 80, size * 1.65, 26); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, size * 0.36, size, NAVY, HEAD, spacing=3); cr.restore()

def counter(cr, s, x, y, size=100, w=420):
    cr.new_path(); rrect(cr, x - w / 2, y - size * 0.95, w, size * 1.35, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
    text(cr, s, x, y, size, WHITE, HEAD, spacing=3)

def hook(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.6))
    starfield(cr, 0, 250, W, 1100, 45, a, t, seed=11, rmax=3)
    black_hole(cr, 540, 800, 150 * back(prog(t, 0.1, 1.0)), a, t * 1.2, tilt=0.24)
    text(cr, "WHAT IS A", 540, 360, 110, WHITE, HEAD, spacing=5, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "BLACK HOLE?", 540, 480, 130, AMBER, HEAD, spacing=5, alpha=ease(prog(t, 0.3, 0.4)))
    # light ray falls in
    k = prog(t, 3.0, 2.0)
    if k > 0:
        bent_ray(cr, 60, 1180, 540, 800, 250, 1150, (1, 1, 0.8), 1 - prog(t, 5.2, 0.5), t, 6, grow=ease(k))
        pill(cr, "NOT EVEN LIGHT ESCAPES", 540, 1250, 46, NAVY, CYAN, ease(prog(t, 4.0, 0.4)))

def squeeze(cr, t, rel, dur):
    k1 = at(rel, 1)
    text(cr, "SQUEEZE IT SMALL", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    p = ease_io(prog(t, k1 + 1.0, 3.0))
    cx, cy = 540, 800
    r = 300 * (1 - p) + 30 * p
    if p < 1:
        earth(cr, cx, cy, r, 1, t * 0.4)
        if p > 0:
            for k in range(8):
                ang = k * math.pi / 4; R1 = r + 140; R0 = r + 30
                arrow2(cr, cx + R1 * math.cos(ang), cy + R1 * math.sin(ang), cx + R0 * math.cos(ang), cy + R0 * math.sin(ang), PINK, 1 - p * 0.5, 7, 24)
    if p >= 0.98:
        q = prog(t, k1 + 4.0, 0.8)
        marble(cr, cx, cy, 30 * (1 - q), 1 - q)
        black_hole(cr, cx, cy, 60 * back(q), ease(q), t * 1.5, tilt=0.24)
    if t < k1:
        pill(cr, "LOTS OF MASS", 540, 1180, 48, NAVY, CYAN, ease(prog(t, 0.6, 0.4)))
        pill(cr, "+  A TINY SPACE", 540, 1290, 48, NAVY, PINK, ease(prog(t, 1.6, 0.4)))
    else:
        pill(cr, "EARTH  \u2192  A MARBLE (2 CM)", 540, 1200, 46, NAVY, CYAN, ease(prog(t, k1 + 0.6, 0.4)))

def collapse(cr, t, rel, dur):
    text(cr, "A GIANT STAR DIES", 540, 340, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    p = clamp((t - 0.6) / max(1, dur - 1.6))
    collapse_star(cr, 540, 790, 260, p, 1, t)
    if p < 0.45:
        sun(cr, 900, 520, 26, ease(prog(t, 0.6, 0.4)), t)
        pill(cr, "THE SUN", 900, 590, 30, NAVY, SUNC, ease(prog(t, 0.8, 0.4)))
        pill(cr, "FUEL RUNS OUT", 540, 1230, 48, NAVY, CYAN, ease(prog(t, 2.0, 0.4)))
    else:
        pill(cr, "THE CORE COLLAPSES", 540, 1230, 48, NAVY, PINK, ease(prog(p, 0.47, 0.05)))

def horizon(cr, t, rel, dur):
    text(cr, "THE EVENT HORIZON", 540, 340, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    cx, cy, R = 540, 800, 230
    black_hole(cr, cx, cy, R, 1, t, disk=False, glow=0.6, lensed=False)
    # dashed horizon circle
    cr.new_path(); cr.arc(cx, cy, R + 4, 0, 6.283); cr.set_source_rgba(*CYAN, 0.9); cr.set_line_width(6); cr.set_dash([18, 12], -t * 40); cr.stroke(); cr.set_dash([])
    pill(cr, "POINT OF NO RETURN", 540, 1150, 46, NAVY, CYAN, ease(prog(t, 1.0, 0.4)))
    # escaping vs trapped photons
    for k in range(6):
        ang = k * math.pi / 3 + 0.3
        ph = (t * 0.5 + k / 6) % 1
        out = k % 2 == 0
        d = R + 40 + 200 * ph if out else R + 220 - 200 * ph
        col = (1, 1, 0.8) if out else PINK
        glow_circle(cr, cx + d * math.cos(ang), cy + d * math.sin(ang), 22, col, 0.8 * (1 - ph if out else 1))
    stamp(cr, "NO WAY BACK!", 1290, PINK, at(rel, 0) + 3.2, t, 66)

def spaghetti(cr, t, rel, dur):
    k1 = at(rel, 1)
    text(cr, "STRETCHED LIKE", 540, 330, 100, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "SPAGHETTI", 540, 440, 120, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0.3, 0.4)))
    black_hole(cr, 540, 1260, 80, 1, t, tilt=0.24)
    p = ease_io(prog(t, 0.8, k1 - 0.5))
    y = 760 + 120 * p
    sx = 1 - 0.5 * p; sy = 1 + 0.9 * p
    stretch_body(cr, 540, y, 0.75, sx, sy, 1, t)
    q = ease(prog(t, 1.6, 0.5))
    if q > 0:
        arrow2(cr, 720, y + 100, 720, y + 100 + 120 * (1 + p), PINK, q, 10, 30)
        arrow2(cr, 360, y - 120, 360, y - 120 + 60, CYAN, q, 6, 20)
        text(cr, "FEET: STRONG PULL", 830, y + 70, 36, PINK, alpha=q)
        text(cr, "HEAD: WEAKER", 250, y - 150, 36, CYAN, alpha=q)
    if t > k1: stamp(cr, "SPAGHETTIFICATION!", 560, PINK, k1 + 0.1, t, 54)

def time(cr, t, rel, dur):
    text(cr, "TIME SLOWS DOWN", 540, 340, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    black_hole(cr, 540, 1080, 120, 1, t, tilt=0.24)
    clock(cr, 300, 640, 150, t * 0.6, ease(prog(t, 0.3, 0.4)))
    clock(cr, 760, 900, 110, t * 0.12, ease(prog(t, 0.6, 0.4)), col=AMBER)
    pill(cr, "FAR AWAY: NORMAL", 300, 850, 36, NAVY, CYAN, ease(prog(t, 1.0, 0.4)))
    pill(cr, "NEAR: SLOW", 760, 760, 36, NAVY, AMBER, ease(prog(t, 1.6, 0.4)))

def giant(cr, t, rel, dur):
    text(cr, "OUR GALAXY'S GIANT", 540, 330, 96, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    from space_parts import galaxy
    z = ease_io(prog(t, 0.4, 3.0))
    if z < 1:
        galaxy(cr, 540, 800, 420 * (1 + 2 * z), 1 - z, t * 0.05, seed=3)
    q = prog(t, 2.6, 1.0)
    if q > 0:
        rnd = random.Random(5)
        for k in range(5):                        # stars orbiting the centre
            R = 160 + 50 * k; sp = 1.4 / (1 + k * 0.5); ang = t * sp + rnd.random() * 6
            cr.new_path(); cr.save(); cr.translate(540, 800); cr.scale(1, 0.55); cr.arc(0, 0, R, 0, 6.283); cr.restore()
            cr.set_source_rgba(1, 1, 1, 0.15 * q); cr.set_line_width(2); cr.stroke()
            star(cr, 540 + R * math.cos(ang), 800 + R * 0.55 * math.sin(ang), 5, (1, 0.9, 0.7), q, t)
        black_hole(cr, 540, 800, 70 * back(q), ease(q), t, tilt=0.24)
        pill(cr, "SAGITTARIUS A*", 540, 1110, 48, NAVY, CYAN, ease(prog(t, 3.0, 0.4)))
    if t > at(rel, 0) + 5.5: counter(cr, "4 MILLION SUNS", 540, 1290, 84, 720)

def photo(cr, t, rel, dur):
    text(cr, "THE FIRST IMAGE", 540, 340, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    p = ease(prog(t, 0.4, 0.8))
    cr.new_path(); rrect(cr, 190, 500, 700, 620, 30); cr.set_source_rgba(1, 1, 1, 0.9 * p); cr.fill()
    cr.save(); cr.new_path(); rrect(cr, 215, 525, 650, 560, 20); cr.clip()
    cr.set_source_rgba(0.05, 0.01, 0, p); cr.paint()
    eht_ring(cr, 540, 805, 150 * (0.9 + 0.1 * p), ease(prog(t, 1.0, 1.5)), t)
    cr.restore()
    pill(cr, "2019", 540, 470, 46, NAVY, AMBER, ease(prog(t, 0.6, 0.4)))
    pill(cr, "DARK SHADOW", 540, 1200, 44, NAVY, CYAN, ease(prog(t, 4.0, 0.4)))
    pill(cr, "GLOWING RING", 540, 1300, 44, NAVY, (1, 0.7, 0.3), ease(prog(t, 5.2, 0.4)))

SCENES = dict(hook=hook, squeeze=squeeze, collapse=collapse, horizon=horizon, spaghetti=spaghetti, time=time, giant=giant, photo=photo)
SERIES = "SPACE #4"
NEXT = "Why Does the Moon Change Shape?"
