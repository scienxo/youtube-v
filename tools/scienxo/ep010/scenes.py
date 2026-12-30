"""Short #10: On Venus, a Day Is Longer Than a Year. Uses venus_parts.py + space_parts.py + sun_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from space_parts import star, starfield, sun, earth, arrow2, SUNC
from sun_parts import thermometer
from venus_parts import (venus, venus_radar, phase, spin_arrow, landscape, volcano, submarine, droplet, LAVA, VEN, VEN_D)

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
    starfield(cr, 0, 250, W, 1100, 50, a, t, seed=10, rmax=3)
    venus(cr, 540, 820, 300 * back(prog(t, 0.1, 1.0)), a, t, night=0.4)
    text(cr, "ON VENUS", 540, 360, 120, WHITE, HEAD, spacing=5, alpha=ease(prog(t, 0, 0.4)))
    b = back(prog(t, 1.2, 0.5)); cr.save(); cr.translate(540, 1240); cr.scale(b, b)
    text(cr, "A DAY IS LONGER", 0, 0, 96, AMBER, HEAD, spacing=4); cr.restore()
    b = back(prog(t, 1.7, 0.5)); cr.save(); cr.translate(540, 1335); cr.scale(b, b)
    text(cr, "THAN A YEAR!", 0, 0, 96, AMBER, HEAD, spacing=4); cr.restore()

def spin(cr, t, rel, dur):
    text(cr, "ONE SLOW SPIN", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    cx, cy, R = 540, 820, 290
    venus_radar(cr, cx, cy, R, ease(prog(t, 0, 0.5)), rot=-t * 0.12)
    # a marker on the equator travelling slowly (clockwise from above = right-to-left on the front)
    p = clamp((t - 0.8) / max(1, dur - 1.4)); lon = 1.2 - p * 2.4
    mx = cx + R * math.sin(lon); glow_circle(cr, mx, cy, 40, CYAN, 0.6); cr.new_path(); cr.arc(mx, cy, 13, 0, 6.283); cr.set_source_rgb(*WHITE); cr.fill()
    spin_arrow(cr, cx, cy + 10, R + 60, 90, True, ease(prog(t, 0.5, 0.4)), AMBER)
    days = int(243 * p)
    counter(cr, f"DAY {days}", 540, 1250, 100, 440)

def orbit(cr, t, rel, dur):
    k1 = at(rel, 1)
    text(cr, "ONE TRIP AROUND", 540, 320, 96, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "THE SUN", 540, 420, 96, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0.2, 0.4)))
    cx, cy, R = 540, 760, 260
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(*SOFT, 0.4); cr.set_line_width(3); cr.set_dash([12, 10]); cr.stroke(); cr.set_dash([])
    sun(cr, cx, cy, 70, 1, t)
    p = clamp((t - 0.5) / max(1, k1 - 0.6)) if t < k1 else 1.0
    ang = -math.pi / 2 - p * 2 * math.pi            # anticlockwise as seen from above
    vx, vy = cx + R * math.cos(ang), cy + R * math.sin(ang)
    venus(cr, vx, vy, 46, 1, t, glow=True)
    spinp = p * 225 / 243                              # the spin lags behind the orbit
    sa = -math.pi / 2 + spinp * 2 * math.pi            # clockwise spin marker
    cr.new_path(); cr.move_to(vx, vy); cr.line_to(vx + 62 * math.cos(sa), vy + 62 * math.sin(sa)); cr.set_source_rgb(*CYAN); cr.set_line_width(6); cr.stroke()
    # bars: both measure elapsed days on one scale (full width = 243 days)
    w = 820; fw = w * p * 225 / 243
    for i, (lab, full, col) in enumerate([("YEAR: 225 DAYS", 225, AMBER), ("ONE SPIN: 243 DAYS", 243, CYAN)]):
        y = 1120 + i * 110; tw = w * full / 243
        cr.new_path(); rrect(cr, 540 - w / 2, y - 30, tw, 60, 30); cr.set_source_rgba(1, 1, 1, 0.14); cr.fill()
        cr.new_path(); rrect(cr, 540 - w / 2, y - 30, max(60, fw), 60, 30); cr.set_source_rgba(*col, 0.9); cr.fill()
        text(cr, lab, 540 - w / 2 + 30, y + 14, 40, NAVY if fw > 420 else WHITE, align="l")
    if t > k1: stamp(cr, "SPIN TAKES LONGER!", 1330, PINK, k1 + 0.3, t, 66)

def backwards(cr, t, rel, dur):
    k1 = at(rel, 1)
    if t < k1 - 0.1:
        text(cr, "IT SPINS BACKWARDS", 540, 340, 96, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
        earth(cr, 290, 800, 150, ease(prog(t, 0.2, 0.4)), t * 0.5)
        spin_arrow(cr, 290, 810, 205, 60, False, ease(prog(t, 0.5, 0.4)), CYAN)
        venus(cr, 790, 800, 150, ease(prog(t, 0.6, 0.4)), t)
        spin_arrow(cr, 790, 810, 205, 60, True, ease(prog(t, 0.9, 0.4)), PINK)
        pill(cr, "EARTH", 290, 1040, 42, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
        pill(cr, "VENUS", 790, 1040, 42, NAVY, PINK, ease(prog(t, 0.8, 0.4)))
        text(cr, "MOST PLANETS", 290, 1140, 40, SOFT, alpha=ease(prog(t, 0.6, 0.4)))
        text(cr, "THE OTHER WAY!", 790, 1140, 40, SOFT, alpha=ease(prog(t, 1.0, 0.4)))
    else:
        lt = t - k1
        text(cr, "SUNRISE IN THE WEST", 540, 340, 96, AMBER, HEAD, spacing=4, alpha=ease(prog(lt, 0, 0.4)))
        x0, y0, w, h = 60, 480, 960, 820
        cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 40); cr.clip()
        landscape(cr, x0, y0, w, h, 1, t, volcano_far=False)
        p = clamp(lt / max(1, dur - k1 - 0.5)); hy = y0 + h * 0.42
        ang = math.pi - p * math.pi; sx = 540 + 400 * math.cos(ang); sy = hy + 40 - 300 * math.sin(ang)
        glow_circle(cr, sx, sy, 140, (1, 0.9, 0.6), 0.6); cr.new_path(); cr.arc(sx, sy, 45, 0, 6.283); cr.set_source_rgba(1, 0.97, 0.85, 0.95); cr.fill()
        cr.restore()
        cr.new_path(); cr.save(); cr.translate(540, hy + 40); cr.scale(1, 0.75); cr.arc(0, 0, 400, math.pi, 2 * math.pi); cr.restore()
        cr.set_source_rgba(1, 1, 1, 0.5); cr.set_line_width(3); cr.set_dash([10, 10]); cr.stroke(); cr.set_dash([])
        pill(cr, "WEST: RISES", 230, 1250, 40, NAVY, AMBER, ease(prog(lt, 0.3, 0.4)))
        pill(cr, "EAST: SETS", 850, 1250, 40, NAVY, CYAN, ease(prog(lt, 1.2, 0.4)))

def sunrise(cr, t, rel, dur):
    text(cr, "SUNRISE TO SUNRISE", 540, 340, 96, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    cx, cy, R = 540, 820, 330
    p = clamp((t - 0.4) / max(1, dur - 1.0))
    # day / night dial
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(0.02, 0.03, 0.1, 0.7); cr.fill()
    cr.new_path(); cr.move_to(cx, cy); cr.arc(cx, cy, R, math.pi, 2 * math.pi); cr.close_path(); cr.set_source_rgba(1, 0.75, 0.35, 0.28); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(*SOFT, 0.6); cr.set_line_width(4); cr.stroke()
    venus(cr, cx, cy, 120, 1, t, glow=False)
    ang = math.pi + p * 2 * math.pi
    sx, sy = cx + (R - 50) * math.cos(ang), cy + (R - 50) * math.sin(ang)
    sun(cr, sx, sy, 36, 1, t)
    text(cr, "DAY", cx, cy - R + 70, 44, AMBER, HEAD, spacing=3); text(cr, "NIGHT", cx, cy + R - 40, 44, SOFT, HEAD, spacing=3)
    counter(cr, f"{int(117 * p)} EARTH DAYS", 540, 1290, 90, 640)

def hot(cr, t, rel, dur):
    text(cr, "OVER 460°C", 540, 340, 130, (1, 0.5, 0.2), HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    x0, y0, w, h = 60, 470, 960, 840
    cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 40); cr.clip()
    landscape(cr, x0, y0, w, h, 1, t)
    glow_circle(cr, 540, 1100, 700, LAVA, 0.25 + 0.1 * math.sin(t * 3))
    cr.restore()
    f = ease(prog(t, 0.4, 2.5))
    thermometer(cr, 240, 1130, 560, f, (1, 0.35, 0.15), 1, value=f"{int(460 * f)}°C", size=44)
    # lead bar melting
    m = ease(prog(t, 3.0, 2.5)); bx, by = 700, 1000
    cr.new_path(); rrect(cr, bx - 150, by - 70 + 50 * m, 300, 70 - 50 * m, 10); cr.set_source_rgb(0.6, 0.62, 0.7); cr.fill()
    cr.new_path(); cr.save(); cr.translate(bx, by + 4); cr.scale(1 + 0.7 * m, 0.25); cr.arc(0, 0, 150, 0, 6.283); cr.restore(); cr.set_source_rgb(0.68, 0.7, 0.78); cr.fill()
    pill(cr, "LEAD", bx, by - 120 + 50 * m, 42, NAVY, SOFT, ease(prog(t, 2.6, 0.4)))
    if m > 0.6: pill(cr, "LEAD MELTS AT 327°C", bx, 1220, 36, NAVY, AMBER, ease(prog(t, 4.3, 0.4)))

def pressure(cr, t, rel, dur):
    text(cr, "90 TIMES", 540, 330, 130, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "EARTH'S AIR PRESSURE", 540, 430, 66, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 0.3, 0.4)))
    x0, y0, w, h = 120, 490, 840, 820
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgb(0, 0.1, 0.45, 0.75); g.add_color_stop_rgb(1, 0.01, 0.05, 0.18)
    cr.new_path(); rrect(cr, x0, y0, w, h, 36); cr.set_source(g); cr.fill()
    p = ease_io(prog(t, 0.5, dur - 1.5)); sy = y0 + 90 + p * (h - 230)
    rnd = random.Random(3)
    for i in range(16):
        bx = x0 + 40 + rnd.random() * (w - 80); by = y0 + h - ((t * 80 + rnd.random() * h) % h)
        cr.new_path(); cr.arc(bx, by, 5, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.3); cr.fill()
    submarine(cr, 470, sy, 0.9, 1)
    for k in range(6):
        ang = k * math.pi / 3; L_ = 60 + 40 * p
        arrow2(cr, 470 + math.cos(ang) * (L_ + 190), sy + math.sin(ang) * (L_ + 100), 470 + math.cos(ang) * 180, sy + math.sin(ang) * 90, PINK, p, 6, 22)
    # depth ruler
    cr.new_path(); cr.move_to(880, y0 + 60); cr.line_to(880, y0 + h - 60); cr.set_source_rgba(1, 1, 1, 0.6); cr.set_line_width(4); cr.stroke()
    for i in range(10):
        yy = y0 + 60 + i * (h - 120) / 9; cr.new_path(); cr.move_to(860, yy); cr.line_to(900, yy); cr.stroke()
    pill(cr, f"{int(900 * p)} M DEEP", 750, sy - 120, 40, NAVY, CYAN)

def why(cr, t, rel, dur):
    text(cr, "WHY SO STRANGE?", 540, 340, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    cx, cy = 540, 780
    hit = 3.2
    venus(cr, cx, cy, 230, 1, t, night=0.3)
    if t < hit + 0.2:
        p = ease_io(prog(t, 1.0, hit - 1.0)); ix, iy = 80 + (cx - 200 - 80) * p, 450 + (cy - 120 - 450) * p
        glow_circle(cr, ix, iy, 70, (1, 0.6, 0.3), 0.5); cr.new_path(); cr.arc(ix, iy, 40, 0, 6.283); cr.set_source_rgb(0.5, 0.42, 0.38); cr.fill()
    f = prog(t, hit, 1.0)
    if 0 < f < 1: glow_circle(cr, cx - 190, cy - 110, 300 * f + 40, (1, 0.85, 0.5), 1 - f)
    if t > hit:
        spin_arrow(cr, cx, cy + 10, 300, 80, True, ease(prog(t, hit + 0.3, 0.5)), PINK)
    pill(cr, "A GIANT COLLISION?", 540, 1130, 46, NAVY, PINK, ease(prog(t, hit + 0.5, 0.4)))
    pill(cr, "THE SUN'S PULL ON ITS AIR?", 540, 1240, 46, NAVY, CYAN, ease(prog(t, hit + 3.0, 0.4)))

SCENES = dict(hook=hook, spin=spin, orbit=orbit, backwards=backwards, sunrise=sunrise, hot=hot, pressure=pressure, why=why)
SERIES = "SPACE #3"
NEXT = "What Is a Black Hole?"
