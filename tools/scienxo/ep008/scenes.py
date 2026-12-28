"""Short #8: Why Is Space Dark at Night? Uses space_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from space_parts import (star, starfield, sun, earth, moon_ball, astronaut, tree_top, photon_ray, wave, wl_col, galaxy, cmb_map, eye,
                         SUNC, SKY, STAR_COLS)
from long import bust

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def stamp(cr, s, y, col, t0, t, size=72, w=None):
    b = back(prog(t, t0, 0.5))
    if b <= 0: return
    cr.save(); cr.translate(540, y); cr.rotate(-0.04); cr.scale(b, b)
    cr.select_font_face(HEAD); cr.set_font_size(size); tw = w or (cr.text_extents(s)[4] + 3 * len(s))
    rrect(cr, -tw / 2 - 40, -size * 0.9, tw + 80, size * 1.65, 26); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, size * 0.36, size, NAVY, HEAD, spacing=3); cr.restore()

def hook(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.8))
    starfield(cr, 0, 250, W, 1000, 120, a, t, seed=8)
    galaxy(cr, 760, 620, 150, 0.8 * a, rot=t * 0.05, seed=3)
    cr.new_path(); cr.move_to(0, 1250); cr.curve_to(300, 1150, 700, 1190, 1080, 1160); cr.line_to(1080, 1920); cr.line_to(0, 1920); cr.close_path()
    cr.set_source_rgb(0.03, 0.04, 0.09); cr.fill()
    cr.save(); cr.translate(330, 1170); cr.set_source_rgb(0.03, 0.04, 0.09)
    cr.new_path(); cr.arc(0, -80, 30, 0, 6.283); cr.fill(); cr.new_path(); rrect(cr, -34, -52, 68, 130, 30); cr.fill(); cr.restore()
    text(cr, "WHY IS THE NIGHT", 540, 340, 96, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    b = back(prog(t, 2.6, 0.5)); cr.save(); cr.translate(540, 470); cr.scale(b, b); text(cr, "SKY DARK?", 0, 0, 130, AMBER, HEAD, spacing=4); cr.restore()

def infinite(cr, t, rel, dur):
    cx, cy = 540, 820; k1 = at(rel, 1)
    text(cr, "ENDLESS STARS?", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    rnd = random.Random(7); grow = ease(prog(t, 0, 3.0))
    for i in range(320):
        r = 700 * math.sqrt(rnd.random()) + 50; ang = rnd.uniform(0, 6.283); col = rnd.choice(STAR_COLS)
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        if r < 700 * grow + 50 and 420 < y < 1300: star(cr, x, y, max(1.5, 7 - r / 120), col, 0.9, t, spikes=r < 200)
    n = 20
    for i in range(n):
        ang = i / n * 6.283 + 0.1; L_ = 140 + (i * 97 % 260); gr = ease(prog(t, 1.2 + i * 0.06, 0.4))
        x1, y1 = cx + math.cos(ang) * L_ * gr, cy + math.sin(ang) * L_ * gr
        cr.new_path(); cr.move_to(cx, cy); cr.line_to(x1, y1); cr.set_source_rgba(*AMBER, 0.6); cr.set_line_width(3); cr.stroke()
        if gr >= 1: star(cr, x1, y1, 7, AMBER, 1, t)
    eye(cr, cx, cy, 1.4, 1)
    if t > k1:
        k = ease(prog(t, k1, 1.5))
        glow_circle(cr, cx, cy, 1500, SUNC, 0.85 * k); cr.set_source_rgba(1, 0.95, 0.75, 0.5 * k); cr.paint()
        stamp(cr, "AS BRIGHT AS THE SUN!", 1260, AMBER, k1 + 1.0, t, 70)

def _forest(seed=3, n=170, R=560):
    rnd = random.Random(seed); out = []
    while len(out) < n:
        x, y = rnd.uniform(-R, R), rnd.uniform(-R, R)
        if math.hypot(x, y) < 80: continue
        out.append((x, y, rnd.uniform(16, 24)))
    return out

def _hit(trees, ang, maxL):
    dx, dy = math.cos(ang), math.sin(ang); best = maxL
    for (x, y, r) in trees:
        proj = x * dx + y * dy
        if proj <= 0: continue
        d = abs(x * dy - y * dx)
        if d < r: best = min(best, proj - math.sqrt(r * r - d * d))
    return best

def forest(cr, t, rel, dur):
    cx, cy = 540, 860
    text(cr, "AN ENDLESS FOREST", 540, 340, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    trees = _forest(); show = ease(prog(t, 0, 1.0))
    cr.save(); cr.new_path(); rrect(cr, 60, 440, 960, 860, 30); cr.clip()
    cr.set_source_rgba(0.1, 0.22, 0.12, 0.6); cr.paint()
    for (x, y, r) in trees: tree_top(cr, cx + x, cy + y, r, show)
    n = 36
    for i in range(n):
        ang = i / n * 6.283 + 0.05; L_ = _hit(trees, ang, 900); gr = ease(prog(t, 1.5 + i * 0.05, 0.5))
        cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + math.cos(ang) * L_ * gr, cy + math.sin(ang) * L_ * gr)
        cr.set_source_rgba(*AMBER, 0.9); cr.set_line_width(3); cr.stroke()
    cr.restore()
    cr.new_path(); cr.arc(cx, cy, 30, 0, 6.283); cr.set_source_rgb(*WHITE); cr.fill(); text(cr, "YOU", cx, cy + 9, 22, NAVY, HEAD)
    stamp(cr, "EVERY VIEW ENDS ON A TREE", 1250, PINK, 3.8, t, 58)

def olbers(cr, t, rel, dur):
    text(cr, "OLBERS' PARADOX", 540, 340, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "HEINRICH OLBERS  \u2022  GERMANY", 540, 440, 40, NAVY, CYAN, ease(prog(t, 0.6, 0.4)))
    bust(cr, 540, 820, 240 * back(prog(t, 0.2, 0.6)), 1.0)
    starfield(cr, 60, 520, 960, 600, 40, 0.6, t, seed=12, rmax=3)
    b = back(prog(t, 5.0, 0.5)); cr.save(); cr.translate(540, 1210); cr.scale(b, b); text(cr, "1823", 0, 0, 150, WHITE, HEAD, spacing=6); cr.restore()

def age(cr, t, rel, dur):
    cx, cy = 540, 840; k1 = at(rel, 1)
    text(cr, "13.8 BILLION", 540, 330, 120, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "YEARS OLD", 540, 440, 80, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0.3, 0.4)))
    if t < 2.8:
        b = ease(prog(t, 0.6, 1.5)); glow_circle(cr, cx, cy, 380 * b, SUNC, 0.9 * (1 - b * 0.5)); glow_circle(cr, cx, cy, 90, (1, 1, 0.9), 1 - b)
        pill(cr, "THE BIG BANG", 540, 1260, 50, NAVY, AMBER, ease(prog(t, 0.6, 0.4)))
        return
    R = 330 * ease(prog(t, 2.8, 1.6)); rnd = random.Random(21)
    for i in range(80):
        r = rnd.uniform(30, 520); ang = rnd.uniform(0, 6.283); x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        galaxy(cr, x, y, 16, 0.95 if r < R else 0.12, rot=i, seed=i % 5)
    glow_circle(cr, cx, cy, R, CYAN, 0.12)
    cr.new_path(); cr.arc(cx, cy, max(1, R), 0, 6.283); cr.set_source_rgba(*CYAN, 0.9); cr.set_line_width(5); cr.stroke()
    eye(cr, cx, cy, 0.9, 1)
    if t > k1: stamp(cr, "LIGHT HASN'T ARRIVED YET!", 1260, PINK, k1 + 0.3, t, 58)

def stretch(cr, t, rel, dur):
    k1 = at(rel, 1)
    text(cr, "SPACE STRETCHES", 540, 340, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "THE LIGHT", 540, 450, 90, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0.3, 0.4)))
    s = ease(prog(t, 0.6, 3.5)); lam = 40 + 240 * s
    wave(cr, 80, 1000, 680, lam, 70, wl_col(0.6 + 0.8 * s), 1, t * 4, 8)
    text(cr, "VISIBLE", 540, 820, 50, (1, 0.8, 0.4), HEAD, alpha=1 - s, spacing=2)
    text(cr, "MICROWAVES", 540, 820, 60, CYAN, HEAD, alpha=s, spacing=3)
    if t > k1:
        a = ease(prog(t, k1, 0.6)); cmb_map(cr, 540, 1060, 400, 200, a, t=t)
        stamp(cr, "THE SKY DOES GLOW!", 1310, AMBER, k1 + 1.5, t, 62)

def astro(cr, t, rel, dur):
    text(cr, "BONUS FACT", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    earth(cr, 300, 1720, 560, 1, t * 0.2, lit_from=(1, -0.8))
    sun(cr, 900, 560, 80, 1, t)
    for i in range(4): photon_ray(cr, 840, 600 + i * 20, 100, 900 + i * 40, SUNC, 0.8, t + i * 0.2, n=3, width=3, line=0.15)
    astronaut(cr, 540, 760, 0.9 * back(prog(t, 0, 0.7)), 1, t, visor_glow=0.6)
    stamp(cr, "NO AIR: A BLACK SKY", 1230, CYAN, 4.0, t, 66)

SCENES = dict(hook=hook, infinite=infinite, forest=forest, olbers=olbers, age=age, stretch=stretch, astro=astro)
SERIES = "SPACE #1"
NEXT = "How Big Is the Sun?"
