"""Short #9: How Big Is the Sun, Really? Uses sun_parts.py + space_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from space_parts import star, starfield, earth, moon_ball, photon_ray, arrow2, SUNC, STAR_COLS
from sun_parts import sun_disc, corona, red_giant, coin, door, prominence, GIANT

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def stamp(cr, s, y, col, t0, t, size=72):
    b = back(prog(t, t0, 0.5))
    if b <= 0: return
    cr.save(); cr.translate(540, y); cr.rotate(-0.04); cr.scale(b, b)
    cr.select_font_face(HEAD); cr.set_font_size(size); tw = cr.text_extents(s)[4] + 3 * len(s)
    rrect(cr, -tw / 2 - 40, -size * 0.9, tw + 80, size * 1.65, 26); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, size * 0.36, size, NAVY, HEAD, spacing=3); cr.restore()

def hook(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.6))
    starfield(cr, 0, 250, W, 1100, 60, a, t, seed=9, rmax=3)
    r = 270 * back(prog(t, 0.2, 1.0))
    corona(cr, 540, 800, r, a, t); sun_disc(cr, 540, 800, r, a, t, spots=[(0.3, -0.4, 0.06), (-0.2, 0.5, 0.04)], rot=t * 0.1)
    text(cr, "HOW BIG IS", 540, 340, 110, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    b = back(prog(t, 1.4, 0.5)); cr.save(); cr.translate(540, 1300); cr.scale(b, b); text(cr, "THE SUN?", 0, 0, 150, AMBER, HEAD, spacing=5); cr.restore()

def across(cr, t, rel, dur):
    text(cr, "EARTHS ACROSS", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    cx, cy, R = 540, 870, 455
    sun_disc(cr, cx, cy, R, ease(prog(t, 0, 0.5)), t)
    n = 109; d = 2 * R / n; shown = int(n * ease(prog(t, 0.6, 3.4)))
    cr.new_path(); cr.rectangle(cx - R, cy - d * 0.9, 2 * R, d * 1.8); cr.set_source_rgba(0.02, 0.03, 0.1, 0.35); cr.fill()
    for i in range(shown):
        earth(cr, cx - R + d * (i + 0.5), cy, d / 2 * 0.92, 1, 0, atmo=0)
    # magnifier on the first Earth
    a = ease(prog(t, 0.9, 0.5)); ex = cx - R + d * 0.5
    if a > 0 and shown:
        cr.new_path(); cr.move_to(ex, cy); cr.line_to(cx - 250, cy - 250); cr.set_source_rgba(1, 1, 1, 0.8 * a); cr.set_line_width(3); cr.stroke()
        cr.new_path(); cr.arc(cx - 250, cy - 250, 70, 0, 6.283); cr.set_source_rgba(0.02, 0.03, 0.1, 0.9 * a); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(4); cr.stroke()
        earth(cr, cx - 250, cy - 250, 52, a, t * 0.3)
        pill(cr, "EARTH", cx - 250, cy - 150, 30, NAVY, CYAN, a)
    b = back(prog(t, 0.6, 0.4)); cr.save(); cr.translate(cx, cy + 210); cr.scale(b, b)
    cr.new_path(); rrect(cr, -150, -95, 300, 140, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
    text(cr, str(shown), 0, 30, 120, WHITE, HEAD, spacing=4); cr.restore()

def inside(cr, t, rel, dur):
    text(cr, "1.3 MILLION", 540, 340, 130, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "EARTHS INSIDE", 540, 450, 80, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0.3, 0.4)))
    cx, cy, R = 540, 900, 360
    corona(cr, cx, cy, R, 0.6, t, streamers=False)
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(1, 0.7, 0.25, 0.25); cr.fill_preserve()
    cr.set_source_rgba(1, 0.8, 0.4, 0.9); cr.set_line_width(6); cr.stroke()
    fill = ease_io(prog(t, 0.5, dur - 1.2)); rnd = random.Random(2)
    cr.save(); cr.new_path(); cr.arc(cx, cy, R - 4, 0, 6.283); cr.clip()
    rows = int(2 * R / 16)
    for j in range(rows):
        y = cy + R - (j + 0.5) * 16
        if j / rows > fill: break
        for i in range(int(2 * R / 16)):
            x = cx - R + (i + 0.5 + (0.5 if j % 2 else 0)) * 16
            if math.hypot(x - cx, y - cy) < R - 6:
                cr.new_path(); cr.arc(x, y, 6.5, 0, 6.283); cr.set_source_rgb(0.2, 0.5, 0.95); cr.fill()
                if rnd.random() < 0.4: cr.new_path(); cr.arc(x - 2, y - 1, 3, 0, 6.283); cr.set_source_rgb(0.25, 0.7, 0.4); cr.fill()
    cr.restore()
    # falling earths
    for i in range(10):
        ph = (t * 0.8 + i / 10) % 1; x = cx - 250 + (i * 53) % 500; y = 520 + ph * 300
        earth(cr, x, y, 12, 1 - ph, 0, atmo=0)

def mass(cr, t, rel, dur):
    k1 = at(rel, 1)
    text(cr, "99.8%", 540, 360, 170, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "OF THE SOLAR SYSTEM'S MASS", 540, 450, 50, WHITE, HEAD, spacing=2, alpha=ease(prog(t, 0.3, 0.4)))
    # balance scale
    tilt = 0.32 * ease(prog(t, 0.8, 1.2)); px, py = 540, 760
    cr.new_path(); cr.move_to(px, py); cr.line_to(px - 60, 1160); cr.line_to(px + 60, 1160); cr.close_path(); cr.set_source_rgb(*SOFT); cr.fill()
    cr.save(); cr.translate(px, py); cr.rotate(-tilt)
    cr.new_path(); cr.move_to(-380, 0); cr.line_to(380, 0); cr.set_source_rgb(*SOFT); cr.set_line_width(14); cr.stroke()
    lx, rx = -360, 360
    cr.restore()
    lxw, lyw = px + lx * math.cos(tilt), py + 360 * math.sin(tilt)     # left end goes down
    rxw, ryw = px + rx * math.cos(tilt), py - 360 * math.sin(tilt)
    for (x, y) in ((lxw, lyw), (rxw, ryw)):
        cr.new_path(); cr.move_to(x, y); cr.line_to(x - 110, y + 170); cr.move_to(x, y); cr.line_to(x + 110, y + 170); cr.set_source_rgba(*SOFT, 0.8); cr.set_line_width(4); cr.stroke()
        cr.new_path(); cr.move_to(x - 130, y + 170); cr.line_to(x + 130, y + 170); cr.set_line_width(12); cr.stroke()
    sun_disc(cr, lxw, lyw + 70, 100, 1, t, glow=True)
    # planets pile on the right pan
    py0 = ryw + 160
    for i, (r_, col) in enumerate([(26, (0.85, 0.65, 0.45)), (22, (0.85, 0.75, 0.55)), (12, (0.2, 0.5, 0.95)), (18, (0.5, 0.7, 0.95)), (9, (0.9, 0.4, 0.3)), (16, (0.4, 0.8, 0.85))]):
        x = rxw - 80 + (i % 3) * 70; y = py0 - r_ - (i // 3) * 40
        cr.new_path(); cr.arc(x, y, r_, 0, 6.283); cr.set_source_rgb(*col); cr.fill()
    pill(cr, "THE SUN", lxw, lyw + 260, 40, NAVY, AMBER, ease(prog(t, 1.0, 0.4)))
    pill(cr, "EVERYTHING ELSE", rxw, ryw + 260, 34, NAVY, CYAN, ease(prog(t, 1.2, 0.4)))
    if t > k1: stamp(cr, "JUST CRUMBS!", 1260, PINK, k1 + 0.6, t, 70)

def door_s(cr, t, rel, dur):
    k1 = at(rel, 1)
    text(cr, "SHRINK IT DOWN", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    gy = 1180
    cr.new_path(); cr.rectangle(0, gy, W, 12); cr.set_source_rgba(*SOFT, 0.5); cr.fill()
    # door scale left, with sun same height
    a = ease(prog(t, 0.3, 0.5)); dh = 560
    door(cr, 310, gy, 260, dh, a)
    sun_disc(cr, 310, gy - dh / 2, dh / 2, ease(prog(t, 1.5, 0.6)) * 0.45, t, glow=False, gran=False)
    pill(cr, "SUN = A DOOR", 310, gy + 70, 36, NAVY, AMBER, a)
    if t > 2.8:
        b = ease(prog(t, 2.8, 0.5))
        coin(cr, 880, gy - 40, 30 * b, 1); earth(cr, 880, gy - 40, 26 * b, 1, 0, atmo=0)
        pill(cr, "EARTH = A COIN", 860, gy + 70, 36, NAVY, CYAN, b)
    if t > k1:
        g = ease(prog(t, k1, 1.0))
        arrow2(cr, 620, gy - 300, 620 + 230 * g, gy - 300, WHITE, 1)
        arrow2(cr, 850, gy - 300, 850 - 230 * g, gy - 300, WHITE, 1)
        stamp(cr, "200 METRES AWAY", 640, PINK, k1 + 0.3, t, 66)

def light(cr, t, rel, dur):
    text(cr, "8 MIN 20 SEC", 540, 360, 130, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "AT THE SPEED OF LIGHT", 540, 450, 56, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 0.3, 0.4)))
    sun_disc(cr, 160, 860, 140, 1, t); earth(cr, 960, 860, 40, 1, t * 0.3, lit_from=(-1, 0))
    p = clamp((t - 0.5) / max(1, dur - 1.2))
    for i in range(3):
        y = 840 + i * 20
        cr.new_path(); cr.move_to(300, y); cr.line_to(300 + 620 * p, y); cr.set_source_rgba(*SUNC, 0.5); cr.set_line_width(4); cr.stroke()
        glow_circle(cr, 300 + 620 * p, y, 26, (1, 1, 0.8), 1)
    sec = int(500 * p); m, s = divmod(sec, 60)
    cr.new_path(); rrect(cr, 340, 1040, 400, 140, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
    text(cr, f"{m}:{s:02d}", 540, 1145, 110, WHITE, HEAD, spacing=6)
    pill(cr, "150 MILLION KM", 540, 1260, 40, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))

def betel(cr, t, rel, dur):
    text(cr, "THE SUN IS", 540, 340, 100, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "ORDINARY!", 540, 460, 120, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0.3, 0.4)))
    cx, cy = 540, 880; k = 210                      # pixels per astronomical unit
    g = ease_io(prog(t, 3.0, 2.5))
    if g > 0:
        cr.save(); cr.new_path(); cr.rectangle(0, 520, W, 720); cr.clip()
        red_giant(cr, cx, cy, 6 + 3.5 * k * g, 0.9, t); cr.restore()
    for f, name in ((0.39, ""), (0.72, ""), (1.0, "EARTH"), (1.52, "MARS")):
        cr.new_path(); cr.arc(cx, cy, f * k, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.55); cr.set_line_width(3); cr.stroke()
        if name:
            ang = -0.9 if name == "EARTH" else -2.3
            px, py = cx + f * k * math.cos(ang), cy + f * k * math.sin(ang)
            cr.new_path(); cr.arc(px, py, 11, 0, 6.283); cr.set_source_rgb(*((0.2, 0.5, 0.95) if name == "EARTH" else (0.9, 0.4, 0.3))); cr.fill()
            text(cr, name, px, py - 24, 32, WHITE, HEAD, spacing=2)
    sun_disc(cr, cx, cy, 9, 1 - g, t, glow=True, gran=False)
    pill(cr, "THE SUN", cx, cy + 60, 30, NAVY, AMBER, (1 - g) * ease(prog(t, 0.5, 0.4)))
    pill(cr, "BETELGEUSE", cx, 1290, 46, NAVY, (1.0, 0.55, 0.4), ease(prog(t, 3.0, 0.4)))

SCENES = dict(hook=hook, across=across, inside=inside, mass=mass, door=door_s, light=light, betel=betel)
SERIES = "SPACE #2"
NEXT = "Venus: A Day Longer Than a Year"
