"""Short #12: Why Does the Moon Change Shape? Uses moon_parts.py + space_parts.py."""
import math, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from space_parts import star, starfield, sun, earth, arrow2, SUNC
from moon_parts import moon, moon_top, sun_rays, COPPER

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def stamp(cr, s, y, col, t0, t, size=72, x=540):
    b = back(prog(t, t0, 0.5))
    if b <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(-0.04); cr.scale(b, b)
    cr.select_font_face(HEAD); cr.set_font_size(size); tw = cr.text_extents(s)[4] + 3 * len(s)
    rrect(cr, -tw / 2 - 40, -size * 0.9, tw + 80, size * 1.65, 26); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, size * 0.36, size, NAVY, HEAD, spacing=3); cr.restore()

def counter(cr, s, x, y, size=100, w=420):
    cr.new_path(); rrect(cr, x - w / 2, y - size * 0.95, w, size * 1.35, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
    text(cr, s, x, y, size, WHITE, HEAD, spacing=3)

def phase_name(th):
    d = (th % 6.283) / 6.283
    names = ["NEW MOON", "WAXING CRESCENT", "FIRST QUARTER", "WAXING GIBBOUS", "FULL MOON", "WANING GIBBOUS", "LAST QUARTER", "WANING CRESCENT"]
    return names[int((d * 8 + 0.5) % 8)]

def hook(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.6))
    starfield(cr, 0, 250, W, 1100, 40, a, t, seed=12, rmax=3)
    text(cr, "WHY DOES THE MOON", 540, 360, 96, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "CHANGE SHAPE?", 540, 480, 124, AMBER, HEAD, spacing=5, alpha=ease(prog(t, 0.3, 0.4)))
    f = 0.04 + 0.96 * ease_io(prog(t, 0.8, 4.2))
    moon(cr, 540, 860, 270 * back(prog(t, 0.1, 0.9)), a, f, lit_right=True, earthshine=0.6)
    if 0.9 < t < 5.8:
        s = "CRESCENT" if f < 0.4 else ("HALF" if f < 0.62 else ("GIBBOUS" if f < 0.95 else "FULL"))
        pill(cr, s, 540, 1210, 50, NAVY, CYAN, ease(prog(t, 0.9, 0.3)))
    if t > 5.8: stamp(cr, "IT NEVER CHANGES!", 1210, PINK, 5.8, t, 60)

def halflit(cr, t, rel, dur):
    text(cr, "HALF IS ALWAYS LIT", 540, 340, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    sun(cr, 40, 820, 150, ease(prog(t, 0.2, 0.5)), t)
    sun_rays(cr, 200, 820, 380, 420, ease(prog(t, 0.4, 0.5)), t, n=5)
    moon(cr, 640, 820, 250 * ease(prog(t, 0.2, 0.6)), 1, 0.5, lit_right=False)
    pill(cr, "NO LIGHT OF ITS OWN", 560, 1190, 46, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
    if t > at(rel, 0, 3.2):
        pill(cr, "REFLECTED SUNLIGHT", 560, 1300, 46, NAVY, SUNC, ease(prog(t, at(rel, 0, 3.2), 0.4)))
    k = prog(t, at(rel, 0, 4.6), 0.6)
    if k > 0:
        cr.new_path(); cr.arc(640, 820, 268, math.pi / 2, 3 * math.pi / 2); cr.set_source_rgba(*AMBER, ease(k)); cr.set_line_width(8); cr.set_dash([20, 12]); cr.stroke(); cr.set_dash([])
        text(cr, "SUNLIT", 330, 560, 44, AMBER, HEAD, alpha=ease(k), spacing=2)
        text(cr, "SHADOW", 900, 560, 44, SOFT, HEAD, alpha=ease(k), spacing=2)

def orbit(cr, t, rel, dur):
    k1, k2 = at(rel, 1), at(rel, 2)
    text(cr, "A MONTH-LONG TRIP", 540, 330, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    glow_circle(cr, -60, 830, 260, SUNC, 0.6)
    sun_rays(cr, 40, 830, 110, 560, 1, t, n=6)
    pill(cr, "SUNLIGHT", 110, 500, 30, NAVY, SUNC, ease(prog(t, 0.3, 0.4)))
    ex, ey, R = 440, 830, 265
    cr.new_path(); cr.arc(ex, ey, R, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.25); cr.set_line_width(3); cr.set_dash([10, 10]); cr.stroke(); cr.set_dash([])
    earth(cr, ex, ey, 70, 1, t * 0.3, lit_from=(-1, 0))
    if t < k1: th = 0.6 + (6.283 - 0.6) * ease_io(prog(t, 0.3, max(1, k1 - 0.5)))
    elif t < k2: th = 0.0
    else: th = math.pi * ease_io(prog(t, k2 + 0.2, 1.8))
    mx, my = ex - R * math.cos(th), ey + R * math.sin(th)
    cr.new_path(); cr.move_to(ex, ey); cr.line_to(mx, my); cr.set_source_rgba(*CYAN, 0.5); cr.set_line_width(3); cr.set_dash([8, 8]); cr.stroke(); cr.set_dash([])
    moon_top(cr, mx, my, 38, math.pi)
    # what we see from Earth
    bx, by = 880, 830
    cr.new_path(); rrect(cr, bx - 170, by - 240, 340, 470, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill_preserve()
    cr.set_source_rgba(*CYAN, 0.6); cr.set_line_width(3); cr.stroke()
    text(cr, "WE SEE", bx, by - 185, 38, CYAN, HEAD, spacing=2)
    f = (1 - math.cos(th)) / 2
    moon(cr, bx, by - 10, 115, 1, f, lit_right=math.sin(th) >= 0, earthshine=0.5)
    nm = phase_name(th).split(" ", 1)
    text(cr, nm[0], bx, by + 170, 34, WHITE, HEAD, spacing=2)
    if len(nm) > 1: text(cr, nm[1], bx, by + 210, 34, WHITE, HEAD, spacing=2)
    if k1 < t < k2: stamp(cr, "NEW MOON", 1240, SOFT, k1 + 1.2, t, 58)
    if t > k2 + 2.0: stamp(cr, "FULL MOON!", 1240, AMBER, k2 + 2.0, t, 64)

def cycle(cr, t, rel, dur):
    text(cr, "THE 8 PHASES", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    names = [("NEW", ""), ("WAXING", "CRESCENT"), ("FIRST", "QUARTER"), ("WAXING", "GIBBOUS"), ("FULL", ""), ("WANING", "GIBBOUS"), ("LAST", "QUARTER"), ("WANING", "CRESCENT")]
    for i, (n1, n2) in enumerate(names):
        th = i * math.pi / 4; f = (1 - math.cos(th)) / 2
        x = 165 + 250 * (i % 4); y = 570 + 380 * (i // 4)
        a = ease(prog(t, 0.4 + i * 0.45, 0.4))
        moon(cr, x, y, 95 * a, 1, f, lit_right=math.sin(th) >= 0.001, glow=False, earthshine=0.4)
        text(cr, n1, x, y + 150, 30, WHITE, HEAD, alpha=a, spacing=2)
        if n2: text(cr, n2, x, y + 188, 30, SOFT, HEAD, alpha=a, spacing=2)
    if t > at(rel, 0, 5.4): counter(cr, "29.5 DAYS", 540, 1290, 90, 560)

def myth(cr, t, rel, dur):
    text(cr, "MYTH: EARTH'S SHADOW?", 540, 340, 92, PINK, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    ex, ey, R = 420, 830, 90
    glow_circle(cr, -60, ey, 240, SUNC, 0.6)
    # shadow cone to the right of Earth
    cr.new_path(); cr.move_to(ex, ey - R); cr.line_to(1100, ey - R * 0.55); cr.line_to(1100, ey + R * 0.55); cr.line_to(ex, ey + R); cr.close_path()
    cr.set_source_rgba(0, 0, 0, 0.55); cr.fill()
    earth(cr, ex, ey, R, 1, t * 0.3, lit_from=(-1, 0))
    p = ease_io(prog(t, dur * 0.5, 1.4))
    mx = 820; my = ey - 260 * (1 - p)
    inside = p
    moon(cr, mx, my, 70, 1, 1.0, red=inside, glow=inside < 0.5)
    if p < 0.1:
        pill(cr, "PHASES: NOT THE SHADOW", 540, 1210, 44, NAVY, CYAN, ease(prog(t, 1.0, 0.4)))
        cr.new_path(); cr.set_source_rgba(*PINK, ease(prog(t, 1.4, 0.3))); cr.set_line_width(14)
        cr.move_to(700, 480); cr.line_to(940, 640); cr.move_to(940, 480); cr.line_to(700, 640); cr.stroke()
    else:
        stamp(cr, "LUNAR ECLIPSE", 1210, COPPER, dur * 0.5 + 1.0, t, 64)

def sameface(cr, t, rel, dur):
    text(cr, "ALWAYS THE SAME FACE", 540, 340, 94, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    ex, ey, R = 540, 840, 300
    cr.new_path(); cr.arc(ex, ey, R, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.25); cr.set_line_width(3); cr.set_dash([10, 10]); cr.stroke(); cr.set_dash([])
    earth(cr, ex, ey, 90, 1, t * 0.3)
    th = t * 0.9
    mx, my = ex + R * math.cos(th), ey + R * math.sin(th)
    toward = math.atan2(ey - my, ex - mx)
    cr.save(); cr.translate(mx, my); cr.rotate(toward + math.pi / 2)
    moon(cr, 0, 0, 60, 1, 1.0, glow=False)
    cr.restore()
    cr.new_path(); cr.arc(mx + 42 * math.cos(toward), my + 42 * math.sin(toward), 18, 0, 6.283); cr.set_source_rgb(*PINK); cr.fill()
    cr.new_path(); cr.move_to(mx + 60 * math.cos(toward), my + 60 * math.sin(toward)); cr.line_to(ex - 100 * math.cos(toward), ey - 100 * math.sin(toward))
    cr.set_source_rgba(*PINK, 0.5); cr.set_line_width(4); cr.set_dash([10, 10]); cr.stroke(); cr.set_dash([])
    pill(cr, "THIS SIDE ALWAYS FACES EARTH", 540, 480, 38, NAVY, PINK, ease(prog(t, 1.0, 0.4)))
    if t < at(rel, 0, 4.2): pill(cr, "SPINS ONCE PER ORBIT", 540, 1240, 46, NAVY, CYAN, ease(prog(t, 2.2, 0.4)))
    if t > at(rel, 0, 4.2): stamp(cr, "TIDALLY LOCKED", 1240 - 100 * 0, PINK, at(rel, 0, 4.2), t, 56)

SCENES = dict(hook=hook, halflit=halflit, orbit=orbit, cycle=cycle, myth=myth, sameface=sameface)
SERIES = "SPACE #5"
NEXT = "What Are Saturn's Rings Made Of?"
