"""Long #12 (The Moon: phases, tides and eclipses) scene types. Import alone after long: overrides title (icon "moon")
and wraps timeline (an intro line before the first item is skipped). Adds: meet, distance, temps, impact, halflit, orbit,
wheel, month, earthshine, myth, locked, farside, tides, tideclock, springneap, solar, coincidence, lunar, tilt, drift,
daylength, wobble, calendar, galileo, footprint, recap. Drawings live in moon_parts.py (+ space_parts.py, sun_parts.py)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
import cairocffi as cairo
from space_parts import star, starfield, sun, earth, arrow2, eye, SUNC, SKY
from sun_parts import thermometer, sun_disc, corona
from blackhole_parts import clock
from venus_parts import mercury
from moon_parts import (moon, moon_top, sun_rays, tide_earth, surface, lander, flag, footprint, reflector, telescope, molten,
                        person_dot, COPPER, LAVA, MOON_L)

def s_at(st, i): return st[i] if i < len(st) else 1e9
def on(t, st, i, d=0.45): return ease(prog(t, s_at(st, i) - 0.1, d))
def label(cr, s, x, y, size, col, a):
    if a > 0: pill(cr, s, x, y, size, NAVY, col, a)
def box(cr, s, x, y, size=80, w=520, col=WHITE):
    cr.new_path(); rrect(cr, x - w / 2, y - size * 0.95, w, size * 1.35, 26); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
    text(cr, s, x, y, size, col, HEAD, spacing=3)
def dashed_circle(cr, x, y, r, a=0.25, sy=1.0):
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, sy); cr.arc(0, 0, r, 0, 6.283); cr.restore()
    cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(3); cr.set_dash([10, 10]); cr.stroke(); cr.set_dash([])
def cross(cr, x, y, s, a, col=PINK):
    if a <= 0: return
    cr.new_path(); cr.set_source_rgba(*col, a); cr.set_line_width(14)
    cr.move_to(x - s, y - s * 0.7); cr.line_to(x + s, y + s * 0.7); cr.move_to(x + s, y - s * 0.7); cr.line_to(x - s, y + s * 0.7); cr.stroke()
def phase_of(th): return (1 - math.cos(th)) / 2, math.sin(th) >= 0.001
PHASES = [("NEW", "MOON"), ("WAXING", "CRESCENT"), ("FIRST", "QUARTER"), ("WAXING", "GIBBOUS"), ("FULL", "MOON"), ("WANING", "GIBBOUS"), ("LAST", "QUARTER"), ("WANING", "CRESCENT")]
def phase_name(th):
    return PHASES[int(((th % 6.283) / 6.283 * 8 + 0.5) % 8)]

# ---------------- title ----------------
_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "moon": return _old_title(cr, t, st, dur, v)
    a = ease(prog(t, 0, 1.0))
    starfield(cr, 0, 120, 1000, 860, 50, a, t, seed=14, rmax=3)
    f = 0.12 + 0.88 * ease_io(prog(t, 0.5, 8.0))
    moon(cr, 500, 560, 300 * back(prog(t, 0.1, 1.0)), a, f, lit_right=True, earthshine=0.7)
    a1 = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1400, 440); cr.scale(a1, a1); text(cr, v["t"], 0, 0, 170, WHITE, HEAD, spacing=10); cr.restore()
    a2 = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1400, 540); cr.scale(a2, a2); text(cr, v["t2"], 0, 0, 56, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1400, 640, 32, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))
    for i, (s, col) in enumerate([("PHASES", CYAN), ("TIDES", SKY), ("ECLIPSES", COPPER), ("ORIGIN", PINK)]):
        label(cr, s, 1055 + i * 230, 790, 32, col, ease(prog(t, s_at(st, 1) + 2.0 + i * 0.8, 0.4)))

_old_tl = L.SCENES["timeline"]
def sc_timeline(cr, t, st, dur, v):
    if len(st) == len(v["items"]) + 1: st = st[1:]
    return _old_tl(cr, t, st, dur, v)

# ---------------- 1: meet the Moon ----------------
def sc_meet(cr, t, st, dur, v):
    title_block(cr, "EARTH'S ONLY NATURAL SATELLITE", 180, t, 76, AMBER)
    r = 250
    earth(cr, 520, 580, r * ease(prog(t, 0.2, 0.6)), 1, t * 0.3)
    moon(cr, 1080, 580, r * 0.273 * ease(prog(t, 0.6, 0.6)), 1, 1.0)
    label(cr, "EARTH: 12,742 KM", 520, 880, 36, CYAN, ease(prog(t, 0.8, 0.4)))
    label(cr, "MOON: 3,474 KM", 1080, 700, 36, SOFT, ease(prog(t, 1.2, 0.4)))
    k1 = on(t, st, 1)
    if k1 > 0:
        gy = 820
        for i, (x, name, hmax, col) in enumerate(((1480, "EARTH", 45, CYAN), (1740, "MOON", 270, SOFT))):
            cr.new_path(); cr.move_to(x - 100, gy); cr.line_to(x + 100, gy); cr.set_source_rgba(*col, k1); cr.set_line_width(6); cr.stroke()
            j = abs(math.sin((t - s_at(st, 1)) * 1.6)) * hmax
            person_dot(cr, x, gy - 20 - j, 1.6, k1, AMBER)
            cr.new_path(); cr.move_to(x + 70, gy); cr.line_to(x + 70, gy - hmax); cr.set_source_rgba(1, 1, 1, 0.4 * k1); cr.set_line_width(3); cr.set_dash([8, 8]); cr.stroke(); cr.set_dash([])
            text(cr, name, x, gy + 55, 40, col, HEAD, alpha=k1, spacing=2)
            text(cr, "0.5 M" if i == 0 else "ABOUT 3 M", x + 70, gy - hmax - 18, 30, WHITE, alpha=k1)
        banner(cr, "GRAVITY: ONE SIXTH OF EARTH'S", 1380, 330, PINK, s_at(st, 1) + 0.6, t, 40, rot=0)

def sc_distance(cr, t, st, dur, v):
    title_block(cr, "384,400 KM AWAY", 180, t, 90, AMBER)
    x0, gap, y = 170, 52, 560
    n = int(30 * ease(prog(t, 1.0, 4.5)) + 0.001)
    for i in range(max(1, n)):
        earth(cr, x0 + i * gap, y, 23, 1 if i == 0 else 0.75, 0, atmo=0.3 if i else 0.8)
    mx = x0 + 30 * gap + 20
    moon(cr, mx, y, 7, 1, 1.0)
    label(cr, "EARTH", x0, y + 70, 30, CYAN, ease(prog(t, 0.4, 0.4)))
    label(cr, "MOON", mx, y + 70, 30, SOFT, ease(prog(t, 0.6, 0.4)))
    if n >= 29: label(cr, "ABOUT 30 EARTHS FIT IN BETWEEN", 960, 400, 40, PINK, ease(prog(t, 5.5, 0.4)))
    k1 = on(t, st, 1)
    if k1 > 0:
        ph = ((t - s_at(st, 1)) / 1.3) % 1.4
        if ph <= 1:
            px = x0 + (mx - x0) * ph
            glow_circle(cr, px, y, 30, (1, 1, 0.7), k1); cr.new_path(); cr.move_to(max(x0, px - 160), y); cr.line_to(px, y)
            cr.set_source_rgba(1, 1, 0.7, 0.8 * k1); cr.set_line_width(5); cr.stroke()
        box(cr, "LIGHT: 1.3 SECONDS", 960, 780, 64, 700)

def sc_temps(cr, t, st, dur, v):
    k = step_of(t, st)
    if k < 2:
        surface(cr, 0, 700, W, 380, 1, seed=5)
        title_block(cr, "A WORLD WITHOUT AIR", 170, t, 84, AMBER)
        earth(cr, 1650, 330, 60, ease(prog(t, 0.4, 0.5)), t * 0.2)
        for i, s in enumerate(["NO AIR", "NO WIND", "NO WEATHER"]):
            label(cr, s, 500 + i * 460, 280, 40, CYAN, ease(prog(t, 1.0 + i * 0.8, 0.4)))
        k1 = on(t, st, 1)
        if k1 > 0:
            thermometer(cr, 700, 650, 200, 0.92, (1, 0.45, 0.2), k1, value="ABOUT 120°C", size=40)
            thermometer(cr, 1220, 650, 200, 0.1, CYAN, k1, value="AROUND -130°C", size=40)
            text(cr, "DAY", 700, 760, 44, WHITE, HEAD, alpha=k1, spacing=3); text(cr, "NIGHT", 1220, 760, 44, WHITE, HEAD, alpha=k1, spacing=3)
    else:
        title_block(cr, "THE MOON MAKES NO LIGHT", 170, t - s_at(st, 2), 84, AMBER)
        lt = t - s_at(st, 2)
        sun(cr, 230, 560, 130, ease(prog(lt, 0, 0.4)), t)
        moon(cr, 960, 470, 150, ease(prog(lt, 0.2, 0.5)), 0.5, lit_right=False)
        eye(cr, 1620, 660, 2.0, ease(prog(lt, 0.4, 0.4)))
        a1 = ease(prog(lt, 0.8, 0.5)); a2 = ease(prog(lt, 1.6, 0.5))
        arrow2(cr, 390, 520, 780, 480, SUNC, a1, 8, 26); arrow2(cr, 1060, 560, 1530, 650, (0.85, 0.88, 1), a2, 8, 26)
        label(cr, "SUNLIGHT", 590, 420, 34, SUNC, a1); label(cr, "REFLECTED", 1300, 530, 34, SOFT, a2)

# ---------------- 2: birth ----------------
def sc_impact(cr, t, st, dur, v):
    title_block(cr, "THE GIANT IMPACT", 170, t, 84, AMBER)
    cx, cy = 960, 580
    t_hit = s_at(st, 1) + 2.5
    if t < t_hit:
        molten(cr, cx, cy, 200, ease(prog(t, 0.2, 0.5)), t)
        p = ease_io(prog(t, 0.6, t_hit - 0.6))
        tx, ty = cx - 900 + 640 * p, cy - 380 + 300 * p
        molten(cr, tx, ty, 105, ease(prog(t, 0.6, 0.5)), t, seed=7, col=(0.9, 0.5, 0.3))
        label(cr, "YOUNG EARTH", cx, cy + 270, 36, AMBER, ease(prog(t, 0.6, 0.4)))
        label(cr, "THEIA (ABOUT MARS-SIZED)", tx + 60, ty - 150, 32, PINK, on(t, st, 1))
        label(cr, "ABOUT 4.5 BILLION YEARS AGO", 960, 900 - 40, 34, CYAN, on(t, st, 1))
    else:
        lt = t - t_hit
        fl = 1 - prog(lt, 0, 1.2)
        if fl > 0: glow_circle(cr, cx - 120, cy - 60, 600 * (1 - fl * 0.5), (1, 0.9, 0.6), fl)
        rnd = random.Random(4); form = on(t, st, 3, 3.0)
        mang = t * 0.35
        for i in range(260):
            r0 = rnd.uniform(260, 420); ang0 = rnd.uniform(0, 6.283); sp = 0.35 * (320 / r0) ** 1.5
            ang = ang0 + t * sp
            spread = ease(prog(lt, 0, 2.0))
            rr = 200 + (r0 - 200) * spread
            # coalesce towards the forming moon
            mxp, myp = cx + 360 * math.cos(mang), cy + 360 * 0.42 * math.sin(mang)
            px, py = cx + rr * math.cos(ang), cy + rr * 0.42 * math.sin(ang)
            px += (mxp - px) * form; py += (myp - py) * form
            behind = math.sin(ang) < 0 and form < 0.5
            cr.new_path(); cr.arc(px, py, rnd.uniform(2, 5), 0, 6.283)
            cr.set_source_rgba(1, 0.65 + 0.3 * rnd.random(), 0.35, (0.5 if behind else 0.9) * (1 - 0.6 * form)); cr.fill()
        molten(cr, cx, cy, 200, 1, t, col=LAVA)
        if form > 0.2:
            moon(cr, cx + 360 * math.cos(mang), cy + 360 * 0.42 * math.sin(mang), 50 * form, form, 1.0)
        label(cr, "A RING OF HOT DEBRIS", 960, 870, 38, AMBER, on(t, st, 2))
        if form > 0.5: banner(cr, "THE MOON IS BORN", 960, 310, CYAN, s_at(st, 3) + 1.5, t, 56, rot=0)

# ---------------- 3: phases ----------------
def sc_halflit(cr, t, st, dur, v):
    title_block(cr, "HALF IS ALWAYS LIT", 170, t, 84, AMBER)
    sun(cr, 40, 560, 170, ease(prog(t, 0.2, 0.5)), t)
    sun_rays(cr, 230, 560, 560, 420, ease(prog(t, 0.4, 0.5)), t, n=5)
    moon(cr, 900, 560, 260 * ease(prog(t, 0.3, 0.6)), 1, 0.5, lit_right=False)
    k1 = on(t, st, 1)
    if k1 > 0:
        cr.new_path(); cr.arc(900, 560, 280, math.pi / 2, 3 * math.pi / 2); cr.set_source_rgba(*AMBER, k1); cr.set_line_width(8); cr.set_dash([20, 12]); cr.stroke(); cr.set_dash([])
        label(cr, "DAY SIDE", 700, 300, 36, AMBER, k1); label(cr, "NIGHT SIDE", 1110, 300, 36, SOFT, k1)
    k2 = on(t, st, 2)
    if k2 > 0:
        earth(cr, 1650, 560, 110, k2, t * 0.3, lit_from=(-1, 0)); eye(cr, 1650, 760, 1.4, k2)
        label(cr, "WHAT CHANGES: HOW MUCH WE SEE", 960, 880, 36, CYAN, k2)

def sc_orbit(cr, t, st, dur, v):
    title_block(cr, "ONE TRIP AROUND EARTH", 170, t, 84, AMBER)
    glow_circle(cr, -80, 570, 330, SUNC, 0.6)
    sun_rays(cr, 30, 570, 150, 600, 1, t, n=6)
    label(cr, "SUNLIGHT", 120, 250, 30, SUNC, ease(prog(t, 0.3, 0.4)))
    ex, ey, R = 720, 570, 290
    dashed_circle(cr, ex, ey, R)
    earth(cr, ex, ey, 80, 1, t * 0.3, lit_from=(-1, 0))
    k = step_of(t, st)
    if k >= 1:
        for i in range(8):
            th_ = i * math.pi / 4; moon_top(cr, ex - R * math.cos(th_), ey + R * math.sin(th_), 22, math.pi, 0.25)
    s1, s2, s3, s4 = s_at(st, 1), s_at(st, 2), s_at(st, 3), s_at(st, 4)
    if t < s1: th = 0.5 + (6.283 - 0.5) * ease_io(prog(t, 0.5, max(1, s1 - 1.0)))
    elif t < s2: th = 0.0
    elif t < s3: th = (math.pi / 2) * ease_io(prog(t, s2, 1.5))
    elif t < s4: th = math.pi / 2 + (math.pi / 2) * ease_io(prog(t, s3, 1.5))
    else: th = math.pi + math.pi * ease_io(prog(t, s4 + 0.2, max(1, dur - (s4 + 0.2) - 0.6)))
    mx, my = ex - R * math.cos(th), ey + R * math.sin(th)
    cr.new_path(); cr.move_to(ex, ey); cr.line_to(mx, my); cr.set_source_rgba(*CYAN, 0.5); cr.set_line_width(3); cr.set_dash([8, 8]); cr.stroke(); cr.set_dash([])
    moon_top(cr, mx, my, 42, math.pi)
    bx, by = 1500, 570
    cr.new_path(); rrect(cr, bx - 230, by - 310, 460, 620, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill_preserve()
    cr.set_source_rgba(*CYAN, 0.6); cr.set_line_width(3); cr.stroke()
    text(cr, "WHAT WE SEE FROM EARTH", bx, by - 250, 34, CYAN, HEAD, spacing=2)
    f, lr = phase_of(th)
    moon(cr, bx, by - 20, 160, 1, f, lit_right=lr, earthshine=0.5)
    n1, n2 = phase_name(th)
    text(cr, n1 + " " + n2, bx, by + 240, 44, WHITE, HEAD, spacing=3)

def sc_wheel(cr, t, st, dur, v):
    title_block(cr, "THE EIGHT PHASES", 170, t, 84, AMBER)
    for i, (n1, n2) in enumerate(PHASES):
        th = i * math.pi / 4; f, lr = phase_of(th)
        x = 190 + i * 220; y = 470
        a = ease(prog(t, (s_at(st, 1) if i < 4 else s_at(st, 2)) + (i % 4) * 1.0, 0.4))
        if a <= 0: a = 0.18
        moon(cr, x, y, 85, a, f, lit_right=lr, glow=False, earthshine=0.4)
        text(cr, n1, x, y + 140, 32, WHITE, HEAD, alpha=a, spacing=2); text(cr, n2, x, y + 180, 32, SOFT, HEAD, alpha=a, spacing=2)
    label(cr, "WAXING = GROWING", 520, 880, 40, CYAN, on(t, st, 1))
    label(cr, "WANING = SHRINKING", 1400, 880, 40, PINK, on(t, st, 2))
    if on(t, st, 3) > 0: box(cr, "29.5 DAYS", 960, 775, 60, 460, AMBER)

def sc_month(cr, t, st, dur, v):
    title_block(cr, "27.3 DAYS VS 29.5 DAYS", 170, t, 84, AMBER)
    sx, sy, RE = 160, 580, 1050
    sun(cr, sx, sy, 100, 1, t)
    cr.new_path(); cr.arc(sx, sy, RE, -0.4, 0.4); cr.set_source_rgba(1, 1, 1, 0.25); cr.set_line_width(3); cr.set_dash([10, 10]); cr.stroke(); cr.set_dash([])
    a1, a2 = -0.2, 0.14
    lt = t; p = ease_io(prog(lt, 0.8, 4.0))
    ang = a1 + (a2 - a1) * p
    ex, ey = sx + RE * math.cos(ang), sy + RE * math.sin(ang)
    dir0 = a1 + math.pi
    extra = (a2 - a1) * ease_io(prog(lt, 5.2, 2.0))
    md = dir0 + 6.283 * p + extra
    mx, my = ex + 130 * math.cos(md), ey + 130 * math.sin(md)
    gx, gy = sx + RE * math.cos(a1), sy + RE * math.sin(a1)
    earth(cr, gx, gy, 40, 0.35, 0, atmo=0.2, lit_from=(-1, 0)); moon_top(cr, gx + 130 * math.cos(dir0), gy + 130 * math.sin(dir0), 20, math.atan2(sy - gy, sx - gx), 0.35)
    dashed_circle(cr, ex, ey, 130, 0.2)
    earth(cr, ex, ey, 48, 1, t * 0.3, lit_from=(-1, 0))
    if p > 0.98:
        cr.new_path(); cr.move_to(ex, ey); cr.line_to(ex + 160 * math.cos(dir0), ey + 160 * math.sin(dir0)); cr.set_source_rgba(1, 1, 1, 0.3); cr.set_line_width(2); cr.stroke()
    moon_top(cr, mx, my, 24, math.atan2(sy - my, sx - mx))
    if p >= 1: label(cr, "27.3 DAYS: ONE FULL ORBIT", 1620, 420, 34, CYAN, ease(prog(lt, 4.8, 0.3)))
    if lt >= 5.2: label(cr, "29.5 DAYS: NEW MOON AGAIN", 1620, 520, 34, AMBER, ease(prog(lt, 6.8, 0.4)))
    label(cr, "EARTH MOVES AROUND THE SUN TOO", 700, 880, 36, PINK, on(t, st, 1))

def sc_earthshine(cr, t, st, dur, v):
    title_block(cr, "EARTHSHINE", 170, t, 84, AMBER)
    moon(cr, 620, 570, 280 * ease(prog(t, 0.2, 0.6)), 1, 0.15, lit_right=True, earthshine=1.0 * ease(prog(t, 1.0, 1.5)))
    earth(cr, 1620, 570, 120, ease(prog(t, 0.5, 0.5)), t * 0.3, lit_from=(1, 0))
    a = ease(prog(t, 1.8, 0.6))
    arrow2(cr, 1490, 570, 800, 570, (0.6, 0.75, 1), a, 8, 28)
    label(cr, "SUNLIGHT BOUNCED OFF EARTH", 1180, 470, 32, SKY, a)
    if on(t, st, 1) > 0:
        L.bust(cr, 1620, 300 - 30, 70, on(t, st, 1), AMBER)
        label(cr, "LEONARDO DA VINCI, EARLY 1500s", 1350, 860, 36, AMBER, on(t, st, 1))

def sc_myth(cr, t, st, dur, v):
    title_block(cr, "MYTH: IT'S EARTH'S SHADOW", 170, t, 84, PINK)
    ex, ey, R = 760, 580, 110
    glow_circle(cr, -60, ey, 300, SUNC, 0.6)
    cr.new_path(); cr.move_to(ex, ey - R); cr.line_to(1900, ey - R * 0.5); cr.line_to(1900, ey + R * 0.5); cr.line_to(ex, ey + R); cr.close_path()
    cr.set_source_rgba(0, 0, 0, 0.55); cr.fill()
    earth(cr, ex, ey, R, 1, t * 0.3, lit_from=(-1, 0))
    label(cr, "EARTH'S SHADOW", 1350, ey + 130, 32, SOFT, ease(prog(t, 0.6, 0.4)))
    p = ease_io(prog(t, s_at(st, 1) + 0.5, 2.0))
    mx, my = 1350, ey - 250 * (1 - p)
    moon(cr, mx, my, 75, 1, 1.0, red=p, glow=p < 0.5)
    if p < 0.05:
        label(cr, "PHASES: NOT THE SHADOW", 960, 880, 38, CYAN, ease(prog(t, 1.2, 0.4)))
        cross(cr, mx, my, 95, ease(prog(t, 1.6, 0.3)))
    else:
        banner(cr, "ONLY IN A LUNAR ECLIPSE", 960, 880, COPPER, s_at(st, 1) + 2.0, t, 50, rot=0)

# ---------------- 4: same face ----------------
def sc_locked(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE FACE WE ALWAYS SEE", 170, t, 84, AMBER)
    if k == 0:
        moon(cr, 960, 570, 280 * ease(prog(t, 0.2, 0.6)), 1, 1.0)
    elif k == 1:
        lt = t - s_at(st, 1)
        for side, (cx, lab, locked) in enumerate(((560, "IF IT DIDN'T SPIN", False), (1360, "THE REAL MOON", True))):
            a = ease(prog(lt, side * 1.5, 0.5))
            dashed_circle(cr, cx, 560, 250, 0.25 * a)
            earth(cr, cx, 560, 70, a, t * 0.3)
            th = lt * 0.8; mx, my = cx + 250 * math.cos(th), 560 + 250 * math.sin(th)
            face = math.atan2(560 - my, cx - mx) if locked else math.pi
            moon(cr, mx, my, 50, a, 1.0, glow=False)
            cr.new_path(); cr.arc(mx + 34 * math.cos(face), my + 34 * math.sin(face), 14, 0, 6.283); cr.set_source_rgba(*PINK, a); cr.fill()
            label(cr, lab, cx, 880, 36, CYAN if locked else SOFT, a)
        banner(cr, "TIDAL LOCKING", 960, 300, PINK, s_at(st, 1) + 4.0, t, 50, rot=0)
    elif k == 2:
        lt = t - s_at(st, 2)
        earth(cr, 560, 570, 150, 1, t * 0.3)
        st_ = ease(prog(lt, 0.5, 1.5))
        cr.save(); cr.translate(1350, 570); cr.scale(1 + 0.18 * st_, 1 - 0.08 * st_); moon(cr, 0, 0, 150, 1, 1.0, glow=False); cr.restore()
        arrow2(cr, 1120, 570, 760, 570, CYAN, st_, 7, 24)
        label(cr, "EARTH'S GRAVITY STRETCHED IT", 960, 330, 36, CYAN, st_)
        label(cr, "ITS SPIN SLOWED DOWN", 1350, 840, 36, AMBER, ease(prog(lt, 2.5, 0.4)))
    else:
        lt = t - s_at(st, 3)
        cr.save(); cr.translate(960 + 14 * math.sin(lt * 1.5), 570); cr.rotate(0.06 * math.sin(lt * 1.1)); moon(cr, 0, 0, 280, 1, 1.0); cr.restore()
        label(cr, "IT SEEMS TO ROCK GENTLY", 960, 320, 36, CYAN, ease(prog(lt, 0.5, 0.4)))
        box(cr, "WE SEE ABOUT 59%", 960, 900 - 20, 56, 600, AMBER) if lt > 3.5 else None

def sc_farside(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE 'DARK SIDE' MYTH", 170, t, 84, PINK)
    if k == 0:
        moon(cr, 620, 570, 230, ease(prog(t, 0.2, 0.5)), 1.0)
        mercury(cr, 1300, 570, 230, ease(prog(t, 0.6, 0.5)))
        label(cr, "NEAR SIDE", 620, 860, 36, CYAN, ease(prog(t, 0.6, 0.4))); label(cr, "FAR SIDE", 1300, 860, 36, SOFT, ease(prog(t, 1.0, 0.4)))
        if t > 2.2: banner(cr, "DARK SIDE?", 1300, 570, PINK, 2.2, t, 60)
    elif k == 1:
        lt = t - s_at(st, 1)
        glow_circle(cr, -80, 570, 330, SUNC, 0.6); sun_rays(cr, 30, 570, 200, 560, 1, t, n=6)
        earth(cr, 1300, 570, 110, 1, t * 0.3, lit_from=(-1, 0))
        moon_top(cr, 800, 570, 80, math.pi)
        label(cr, "FAR SIDE: DAYTIME", 640, 400, 34, AMBER, ease(prog(lt, 0.8, 0.4)))
        label(cr, "NEAR SIDE: NIGHT", 980, 760, 34, SOFT, ease(prog(lt, 1.6, 0.4)))
        label(cr, "NEW MOON", 800, 870, 34, CYAN, ease(prog(lt, 2.4, 0.4)))
    else:
        mercury(cr, 960, 560, 230, 1)
        label(cr, "1959: LUNA 3 SENDS THE FIRST PHOTOS", 960, 300, 36, CYAN, on(t, st, 2))
        label(cr, "2019: CHANG'E 4 LANDS ON THE FAR SIDE", 960, 880, 36, AMBER, ease(prog(t, s_at(st, 2) + 4.5, 0.4)))
        if t > s_at(st, 2) + 4.5:
            lander(cr, 1010, 560, 0.5, ease(prog(t, s_at(st, 2) + 4.5, 0.5)))

# ---------------- 5: tides ----------------
def sc_tides(cr, t, st, dur, v):
    title_block(cr, "HOW THE MOON MAKES TIDES", 170, t, 84, AMBER)
    ex, ey, R = 700, 570, 200
    bulge = 0.32 * on(t, st, 2, 1.5)
    spin = t * 0.5
    tide_earth(cr, ex, ey, R, 0, bulge, 1, t, spin=spin)
    moon(cr, 1650, 570, 70, 1, 0.5, lit_right=False)
    label(cr, "MOON", 1650, 690, 30, SOFT, ease(prog(t, 0.5, 0.4)))
    k1 = on(t, st, 1)
    if k1 > 0:
        for x, L_, lab in ((ex + R + 20, 190, "STRONGEST"), (ex, 130, ""), (ex - R - 20, 70, "WEAKEST")):
            arrow2(cr, x, ey - 280 + 20, x + L_, ey - 280 + 20, CYAN, k1, 7, 22)
            if lab: text(cr, lab, x + L_ / 2, ey - 300, 28, CYAN, alpha=k1)
        label(cr, "PULL TOWARDS THE MOON", 700, 860, 34, CYAN, k1)
    if on(t, st, 2) > 0.5 and step_of(t, st) == 2:
        label(cr, "TWO OCEAN BULGES", 1200, 860, 36, SKY, on(t, st, 2))
    k3 = on(t, st, 3)
    if k3 > 0:
        pa = spin * 0.6 - 1.2
        rb = R * (1.0 + 0.0)
        px, py = ex + rb * math.cos(pa), ey + rb * math.sin(pa)
        cr.save(); cr.translate(px, py); cr.rotate(pa + math.pi / 2); person_dot(cr, 0, -18, 1.3, k3, AMBER); cr.restore()
        hi = abs(math.cos(pa)) > 0.7
        label(cr, "HIGH TIDE" if hi else "LOW TIDE", 1200, 860, 38, SKY if hi else SOFT, k3)
        label(cr, "2 HIGH + 2 LOW TIDES A DAY", 700, 860, 34, AMBER, k3)

def sc_tideclock(cr, t, st, dur, v):
    title_block(cr, "WHY NOT EXACTLY 12 HOURS?", 170, t, 84, AMBER)
    clock(cr, 560, 540, 190, (12 + 25 / 60) * ease_io(prog(t, 0.6, 3.0)), ease(prog(t, 0.2, 0.5)))
    label(cr, "HIGH TIDE EVERY 12 H 25 MIN", 560, 830, 36, SKY, ease(prog(t, 1.0, 0.4)))
    k1 = on(t, st, 1)
    if k1 > 0:
        lt = t - s_at(st, 1)
        cr.new_path(); rrect(cr, 1060, 330, 700, 420, 30); cr.set_source_rgba(0.03, 0.05, 0.16, k1); cr.fill()
        y = 700 - 260 * ease(prog(lt, 0.3, 3.0))
        cr.save(); cr.new_path(); rrect(cr, 1060, 330, 700, 420, 30); cr.clip()
        moon(cr, 1410, y, 60, k1, 0.75, lit_right=False)
        cr.new_path(); cr.rectangle(1060, 660, 700, 100); cr.set_source_rgba(0.04, 0.06, 0.1, k1); cr.fill(); cr.restore()
        label(cr, "MOONRISE: ABOUT 50 MIN LATER EACH DAY", 1410, 830, 32, AMBER, k1)

def sc_springneap(cr, t, st, dur, v):
    title_block(cr, "SPRING TIDES AND NEAP TIDES", 170, t, 84, AMBER)
    k = step_of(t, st)
    if k == 0:
        sun(cr, 200, 560, 120, 1, t); earth(cr, 960, 560, 110, 1, t * 0.3); moon(cr, 1600, 560, 45, 1, 0.5, lit_right=False)
        a = ease(prog(t, 0.6, 0.5))
        arrow2(cr, 1540, 470, 1080, 470, CYAN, a, 8, 26); label(cr, "MOON'S TIDES", 1310, 400, 32, CYAN, a)
        arrow2(cr, 360, 470, 560, 470, SUNC, a, 8, 26); label(cr, "SUN'S: LESS THAN HALF", 470, 400, 32, SUNC, a)
        return
    for side, (cx, lab, neap) in enumerate(((520, "SPRING TIDES", False), (1400, "NEAP TIDES", True))):
        a = on(t, st, 1 + side)
        if a <= 0: continue
        sun(cr, cx - 350, 560, 50, a, t, rays=False)
        tide_earth(cr, cx, 560, 90, 0, 0.42 if not neap else 0.18, a, t, spin=t * 0.3)
        if neap:
            cr.new_path(); cr.save(); cr.translate(cx, 560); cr.scale(1 - 0.03, 1 + 0.16); cr.arc(0, 0, 97, 0, 6.283); cr.restore(); cr.set_source_rgba(0.25, 0.6, 1.0, 0.35 * a); cr.fill()
            earth(cr, cx, 560, 90, a, t * 0.3, atmo=0)
            moon(cr, cx, 560 - 260, 30, a, 0.5, lit_right=False)
        else:
            moon(cr, cx + 260, 560, 30, a, 0.0)
        label(cr, lab, cx, 820, 40, CYAN if not neap else PINK, a)
        label(cr, "NEW AND FULL MOON" if not neap else "QUARTER MOONS", cx, 890, 30, SOFT, a)

# ---------------- 6: eclipses ----------------
def sc_solar(cr, t, st, dur, v):
    title_block(cr, "A SOLAR ECLIPSE", 170, t, 84, AMBER)
    k = step_of(t, st)
    if k < 2:
        sun(cr, 150, 560, 140, 1, t)
        ex, ey, ER = 1600, 560, 170; mx, my, mr = 980, 560, 36
        a = on(t, st, 1)
        cr.new_path(); cr.move_to(mx, my - mr * 1.6); cr.line_to(ex - ER * 0.2, ey - 90); cr.line_to(ex - ER * 0.2, ey + 90); cr.line_to(mx, my + mr * 1.6); cr.close_path()
        cr.set_source_rgba(0, 0, 0, 0.35 * a); cr.fill()
        cr.new_path(); cr.move_to(mx, my - mr); cr.line_to(ex - ER * 0.97, ey - 8); cr.line_to(ex - ER * 0.97, ey + 8); cr.line_to(mx, my + mr); cr.close_path()
        cr.set_source_rgba(0, 0, 0, 0.85 * a); cr.fill()
        earth(cr, ex, ey, ER, 1, t * 0.3, lit_from=(-1, 0))
        moon(cr, mx, my, mr, 1, 0.0, dark=0.35)
        cr.new_path(); cr.arc(ex - ER * 0.97, ey, 14, 0, 6.283); cr.set_source_rgba(0, 0, 0, 0.9 * a); cr.fill()
        label(cr, "NEW MOON", mx, my - 100, 32, CYAN, ease(prog(t, 0.6, 0.4)))
        label(cr, "THE MOON'S SHADOW FALLS ON EARTH", 960, 860, 36, AMBER, a)
    else:
        lt = t - s_at(st, 2)
        p = ease_io(prog(lt, 0.2, 3.5))
        dark = p ** 3
        cr.new_path(); rrect(cr, 360, 260, 1200, 640, 30)
        cr.set_source_rgba(0.35 * (1 - dark) + 0.02, 0.55 * (1 - dark) + 0.02, 0.9 * (1 - dark) + 0.08, 1); cr.fill()
        cr.save(); cr.new_path(); rrect(cr, 360, 260, 1200, 640, 30); cr.clip()
        if p > 0.97: corona(cr, 960, 560, 150, ease(prog(lt, 3.7, 1.0)), t)
        sun_disc(cr, 960, 560, 150, 1, t, glow=p < 0.97)
        cr.new_path(); cr.arc(960 + 330 * (1 - p), 560 - 60 * (1 - p), 153, 0, 6.283); cr.set_source_rgb(0.03, 0.03, 0.05); cr.fill()
        if p > 0.97:
            for i in range(25):
                rnd = random.Random(i); star(cr, 380 + rnd.random() * 1160, 280 + rnd.random() * 600, 3, WHITE, ease(prog(lt, 3.9, 1.0)), t, spikes=False)
        cr.restore()
        if p > 0.97: label(cr, "THE CORONA", 960, 820, 36, CYAN, ease(prog(lt, 4.2, 0.4)))
        if step_of(t, st) >= 3: banner(cr, "ALWAYS USE ECLIPSE GLASSES", 960, 330, PINK, s_at(st, 3) + 0.3, t, 48, rot=0)

def sc_coincidence(cr, t, st, dur, v):
    title_block(cr, "A PERFECT COINCIDENCE", 170, t, 84, AMBER)
    k = step_of(t, st)
    if k == 0:
        sun_disc(cr, 660, 560, 150, ease(prog(t, 0.3, 0.5)), t)
        moon(cr, 1260, 560, 150, ease(prog(t, 0.7, 0.5)), 1.0)
        label(cr, "SAME SIZE IN OUR SKY", 960, 860, 38, CYAN, ease(prog(t, 1.2, 0.4)))
    elif k == 1:
        lt = t - s_at(st, 1)
        ex, ey = 130, 600
        eye(cr, ex, ey, 1.4, 1)
        a = ease(prog(lt, 0.3, 0.8))
        mxp, mr = 400, 14; sxp, sr = 1700, 14 * (1700 - ex) / (mxp - ex)
        for sgn in (-1, 1):
            cr.new_path(); cr.move_to(ex + 40, ey); cr.line_to(sxp, ey + sgn * sr); cr.set_source_rgba(1, 1, 1, 0.35 * a); cr.set_line_width(2); cr.stroke()
        sun_disc(cr, sxp, ey, sr, a, t, glow=False)
        moon(cr, mxp, ey, mr, 1, 1.0, glow=False)
        label(cr, "MOON", mxp, ey - 70, 28, SOFT, a)
        label(cr, "SUN: ABOUT 400 TIMES WIDER", 1500, 330, 34, SUNC, ease(prog(lt, 0.8, 0.4)))
        label(cr, "...AND ABOUT 400 TIMES FARTHER AWAY", 960, 860, 34, CYAN, ease(prog(lt, 3.6, 0.4)))
    else:
        lt = t - s_at(st, 2)
        cr.new_path(); rrect(cr, 560, 260, 800, 600, 30); cr.set_source_rgb(0.05, 0.06, 0.14); cr.fill()
        sun_disc(cr, 960, 560, 150, 1, t, glow=False)
        p = ease_io(prog(lt, 0.5, 3.0))
        cr.new_path(); cr.arc(960 + 300 * (1 - p), 560, 132, 0, 6.283); cr.set_source_rgb(0.03, 0.03, 0.05); cr.fill()
        label(cr, "ANNULAR ECLIPSE: A RING OF FIRE", 960, 920 - 30, 36, AMBER, ease(prog(lt, 3.0, 0.4)))
        label(cr, "MOON A LITTLE FARTHER AWAY", 960, 330 - 40, 30, SOFT, ease(prog(lt, 1.0, 0.4)))

def sc_lunar(cr, t, st, dur, v):
    title_block(cr, "A LUNAR ECLIPSE", 170, t, 84, AMBER)
    ex, ey, R = 800, 580, 130
    glow_circle(cr, -60, ey, 300, SUNC, 0.6)
    cr.new_path(); cr.move_to(ex, ey - R); cr.line_to(1900, ey - R * 0.45); cr.line_to(1900, ey + R * 0.45); cr.line_to(ex, ey + R); cr.close_path()
    cr.set_source_rgba(0, 0, 0, 0.55); cr.fill()
    k2 = on(t, st, 2, 1.0)
    if k2 > 0:
        glow_circle(cr, ex, ey, R * 1.25, (1, 0.45, 0.15), 0.8 * k2)
        for sgn in (-1, 1):
            cr.new_path(); cr.move_to(300, ey + sgn * (R + 8)); cr.line_to(ex, ey + sgn * (R + 8))
            cr.curve_to(ex + 300, ey + sgn * (R + 4), 1200, ey + sgn * 40, 1450, ey + sgn * 10)
            cr.set_source_rgba(1, 0.4, 0.15, 0.8 * k2); cr.set_line_width(5); cr.stroke()
        label(cr, "AIR BENDS RED LIGHT INTO THE SHADOW", 960, 880, 34, COPPER, k2)
    earth(cr, ex, ey, R, 1, t * 0.3, lit_from=(-1, 0))
    p = ease_io(prog(t, 0.5, max(2, s_at(st, 1) + 1.5)))
    mx, my = 1450, ey - 300 * (1 - p)
    red = ease(prog(t, s_at(st, 1) + 0.8, 2.0))
    moon(cr, mx, my, 80, 1, 1.0, red=red)
    label(cr, "FULL MOON", mx, 300 if p < 0.5 else ey - 130, 32, SOFT, ease(prog(t, 0.6, 0.4)) * (1 - k2))
    if on(t, st, 1) > 0 and k2 <= 0: label(cr, "THE MOON TURNS RED", 960, 880, 36, COPPER, on(t, st, 1))

def sc_tilt(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "WHY NOT EVERY MONTH?" if k < 3 else "2 AUGUST 2027", 170, t if k < 3 else t - s_at(st, 3), 84, AMBER)
    if k < 3:
        sun(cr, 160, 560, 110, 1, t)
        cr.new_path(); cr.move_to(270, 560); cr.line_to(1850, 560); cr.set_source_rgba(1, 1, 1, 0.35); cr.set_line_width(3); cr.stroke()
        label(cr, "EARTH'S ORBIT PLANE", 560, 600, 26, SOFT, ease(prog(t, 0.6, 0.4)))
        ex, ey = 1300, 560; tilt = -0.2 * on(t, st, 1, 1.0)
        cr.save(); cr.translate(ex, ey); cr.rotate(tilt); cr.scale(1, 0.22); cr.new_path(); cr.arc(0, 0, 400, 0, 6.283); cr.restore()
        cr.set_source_rgba(*CYAN, 0.7); cr.set_line_width(4); cr.stroke()
        th = t * 0.9
        lx, ly = 400 * math.cos(th), 88 * math.sin(th)
        mx, my = ex + lx * math.cos(tilt) - ly * math.sin(tilt), ey + lx * math.sin(tilt) + ly * math.cos(tilt)
        behind = math.sin(th) < 0
        if behind: moon(cr, mx, my, 30, 1, 1.0, glow=False)
        earth(cr, ex, ey, 70, 1, t * 0.3, lit_from=(-1, 0))
        if not behind: moon(cr, mx, my, 30, 1, 1.0, glow=False)
        if on(t, st, 1) > 0: label(cr, "MOON'S ORBIT: TILTED ABOUT 5 DEGREES", 1300, 330, 34, CYAN, on(t, st, 1))
        k2 = on(t, st, 2)
        if k2 > 0:
            for sgn in (-1, 1):
                nx, ny = ex + sgn * 400 * math.cos(tilt), ey + sgn * 400 * math.sin(tilt)
                glow_circle(cr, nx, ny, 50, AMBER, k2)
            label(cr, "ECLIPSES ONLY NEAR THE CROSSING POINTS", 960, 870, 34, AMBER, k2)
    else:
        lt = t - s_at(st, 3)
        p = ease_io(prog(lt, 0.5, 3.0))
        sun_disc(cr, 560, 560, 160, 1, t, glow=p < 0.97)
        if p > 0.97: corona(cr, 560, 560, 160, ease(prog(lt, 3.5, 0.8)), t)
        cr.new_path(); cr.arc(560 + 340 * (1 - p), 560, 163, 0, 6.283); cr.set_source_rgb(0.03, 0.03, 0.05); cr.fill()
        for i, (s, col) in enumerate([("TOTAL SOLAR ECLIPSE", AMBER), ("SPAIN, NORTH AFRICA, MIDDLE EAST", CYAN), ("NEAR LUXOR: ABOUT 6 MIN 23 S", PINK)]):
            label(cr, s, 1350, 380 + i * 150, 38, col, ease(prog(lt, 1.0 + i * 2.0, 0.4)))

# ---------------- 7: drifting away ----------------
def sc_drift(cr, t, st, dur, v):
    title_block(cr, "THE MOON IS DRIFTING AWAY", 170, t, 84, AMBER)
    ex, ey = 330, 580
    earth(cr, ex, ey, 160, 1, t * 0.3)
    mx = 1450 + 120 * ease_io(prog(t, 0.5, max(2, dur - 1)))
    moon(cr, mx, ey, 80, 1, 1.0)
    k1 = on(t, st, 1)
    if k1 > 0:
        reflector(cr, mx - 20, ey - 76, 0.45, k1)
        ph = ((t - s_at(st, 1)) / 2.6) % 1.2
        if ph < 1:
            d = ph * 2; x = ex + 160 + (mx - 110 - ex - 160) * (d if d < 1 else 2 - d)
            cr.new_path(); cr.move_to(ex + 160, ey - 40); cr.line_to(mx - 110, ey - 60); cr.set_source_rgba(1, 0.2, 0.2, 0.3 * k1); cr.set_line_width(3); cr.stroke()
            glow_circle(cr, x, ey - 40 - 20 * (x - ex - 160) / (mx - 110 - ex - 160), 26, (1, 0.25, 0.2), k1)
        label(cr, "LASER TO APOLLO MIRRORS", 900, 380, 34, (1, 0.45, 0.4), k1)
    k2 = on(t, st, 2)
    if k2 > 0:
        arrow2(cr, mx + 100, ey, mx + 250, ey, AMBER, k2, 8, 26)
        box(cr, "3.8 CM A YEAR", 900, 830, 64, 620, AMBER)
        label(cr, "ABOUT AS FAST AS FINGERNAILS GROW", 900, 920, 30, SOFT, ease(prog(t, s_at(st, 2) + 3.0, 0.4)))

def sc_daylength(cr, t, st, dur, v):
    title_block(cr, "TIDES AS A BRAKE", 170, t, 84, AMBER)
    k = step_of(t, st)
    ex, ey, R = 640, 520, 170
    lead = 0.35
    tide_earth(cr, ex, ey, R, -lead, 0.3, 1, t, spin=t * 0.8)
    cr.new_path(); cr.arc(ex, ey, R + 60, math.pi * 0.7, math.pi * 1.2); cr.set_source_rgba(*GREEN, 0.9); cr.set_line_width(6); cr.stroke()
    moon(cr, 1550, 520, 60, 1, 0.5, lit_right=False)
    bx, by = ex + (R * 1.3) * math.cos(-lead), ey + (R * 1.3) * math.sin(-lead)
    a = ease(prog(t, 0.8, 0.5))
    cr.new_path(); cr.move_to(bx, by); cr.line_to(1500, 510); cr.set_source_rgba(*CYAN, 0.6 * a); cr.set_line_width(4); cr.set_dash([10, 8]); cr.stroke(); cr.set_dash([])
    arrow2(cr, 1550, 440, 1550, 340, CYAN, a, 7, 24)
    label(cr, "BULGE TUGS THE MOON FORWARD", 1400, 290, 32, CYAN, a)
    label(cr, "EARTH'S SPIN", ex - 300, ey - 240, 30, GREEN, a)
    if k >= 1:
        clock(cr, 1650, 760, 70, t * 0.3, on(t, st, 1))
        label(cr, "DAYS GROW ABOUT 2 MS LONGER PER CENTURY", 960, 930 - 20, 32, AMBER, on(t, st, 1))
    if k >= 2: banner(cr, "LONG AGO: DAYS OF ABOUT 22 HOURS", 800, 810, PINK, s_at(st, 2) + 1.5, t, 44, rot=0)

def sc_wobble(cr, t, st, dur, v):
    title_block(cr, "A STEADY TILT", 170, t, 84, AMBER)
    ex, ey = 800, 580; tilt = math.radians(23.4)
    cr.new_path(); cr.move_to(ex - 280 * math.sin(tilt), ey - 280 * math.cos(tilt)); cr.line_to(ex + 280 * math.sin(tilt), ey + 280 * math.cos(tilt))
    cr.set_source_rgba(*AMBER, 0.9); cr.set_line_width(6); cr.stroke()
    earth(cr, ex, ey, 180, 1, t * 0.3)
    th = t * 0.8; mx, my = ex + 480 * math.cos(th), ey + 110 * math.sin(th)
    moon(cr, mx, my, 40, 1, 1.0, glow=False)
    label(cr, "ABOUT 23.4 DEGREES", ex + 250, ey - 280, 30, AMBER, ease(prog(t, 0.8, 0.4)))
    label(cr, "THE MOON HELPS KEEP IT STEADY", 1450, 450, 34, CYAN, ease(prog(t, 2.0, 0.4)))
    label(cr, "STABLE SEASONS", 1450, 560, 34, GREEN, ease(prog(t, 4.0, 0.4)))

# ---------------- 8: humans ----------------
def sc_calendar(cr, t, st, dur, v):
    title_block(cr, "KEEPING TIME BY THE MOON", 170, t, 84, AMBER)
    x0, y0, c = 250, 300, 95
    cr.new_path(); rrect(cr, x0 - 30, y0 - 30, 7 * c + 60, 5 * c + 60, 24); cr.set_source_rgba(1, 1, 1, 0.06); cr.fill()
    k2 = on(t, st, 2)
    for d in range(30):
        a = ease(prog(t, 0.3 + d * 0.08, 0.3))
        th = 2 * math.pi * d / 29.5; f, lr = phase_of(th)
        x = x0 + (d % 7) * c + c / 2; y = y0 + (d // 7) * c + c / 2
        if d == 15 and k2 > 0: glow_circle(cr, x, y, 70, AMBER, k2)
        moon(cr, x, y, 32, a, f, lit_right=lr, glow=False)
        text(cr, str(d + 1), x - 38, y - 26, 18, SOFT, alpha=a * 0.8, align="l")
    k1 = on(t, st, 1)
    if k1 > 0:
        text(cr, "MOON", 1440, 400, 90, WHITE, HEAD, alpha=k1, spacing=6)
        arrow2(cr, 1440, 430, 1440, 520, AMBER, k1, 6, 22)
        text(cr, "MONTH", 1440, 610, 90, AMBER, HEAD, alpha=k1, spacing=6)
        label(cr, "ISLAMIC CALENDAR", 1300, 720, 30, CYAN, ease(prog(t, s_at(st, 1) + 3.5, 0.4)))
        label(cr, "CHINESE CALENDAR", 1600, 790, 30, PINK, ease(prog(t, s_at(st, 1) + 4.2, 0.4)))
    if k2 > 0: banner(cr, "SRI LANKA: POYA, A FULL MOON HOLIDAY", 960, 880, AMBER, s_at(st, 2) + 0.2, t, 40, rot=0)

def sc_galileo(cr, t, st, dur, v):
    title_block(cr, "A WORLD, NOT A PERFECT GLOBE", 170, t, 80, AMBER)
    telescope(cr, 420, 640, 1.3, ease(prog(t, 0.2, 0.5)), ang=-0.45)
    moon(cr, 1300, 560, 260, ease(prog(t, 0.4, 0.6)), 0.55, lit_right=True)
    # mountain peaks catching light beyond the terminator
    a = ease(prog(t, 2.0, 0.5))
    for (dy, r) in ((-120, 9), (-40, 7), (60, 10), (150, 6)):
        glow_circle(cr, 1300 - 50, 560 + dy, 20, (1, 1, 0.9), 0.7 * a)
    label(cr, "1610: GALILEO", 420, 330, 40, AMBER, ease(prog(t, 0.8, 0.4)))
    label(cr, "MOUNTAINS AND CRATERS", 1300, 880, 36, CYAN, a)

def sc_footprint(cr, t, st, dur, v):
    surface(cr, 0, 620, W, 460, 1, seed=8)
    title_block(cr, "FOOTPRINTS THAT LAST", 170, t, 84, AMBER)
    earth(cr, 1650, 330, 70, 1, t * 0.2)
    lander(cr, 1350, 700, 1.1, ease(prog(t, 0.3, 0.5)))
    flag(cr, 1080, 720, 190, ease(prog(t, 0.6, 0.5)), col=SOFT)
    for i in range(5):
        footprint(cr, 300 + i * 150, 840 - (i % 2) * 50, 0.35, ease(prog(t, 1.0 + i * 0.35, 0.3)), rot=1.35)
    label(cr, "NO WIND, NO RAIN", 560, 330, 38, CYAN, ease(prog(t, 2.5, 0.4)))
    label(cr, "COULD LAST MILLIONS OF YEARS", 560, 420, 38, AMBER, ease(prog(t, 4.0, 0.4)))

def sc_recap(cr, t, st, dur, v):
    title_block(cr, "THE MOON, EXPLAINED", 170, t, 84, AMBER)
    f = 0.1 + 0.9 * ease_io(prog(t, 0.3, 5.0))
    moon(cr, 960, 570, 230, 1, f, lit_right=True, earthshine=0.6)
    items = [("PHASES: OUR VIEW OF THE SUNLIT HALF", CYAN, -1), ("TIDES: THE MOON'S PULL", SKY, -1), ("ECLIPSES: PERFECT LINE-UPS", COPPER, 1), ("DRIFTING 3.8 CM A YEAR", AMBER, 1)]
    for i, (s, col, side) in enumerate(items):
        a = ease(prog(t, s_at(st, 0) + 0.5 + i * 1.6, 0.4)) if i < 1 else ease(prog(t, s_at(st, 1) + (i - 1) * 1.8, 0.4))
        x = 960 + side * 600; y = 430 + (i % 2) * 250
        label(cr, s, x, y, 30, col, a)

L.SCENES.update(title=sc_title, timeline=sc_timeline, meet=sc_meet, distance=sc_distance, temps=sc_temps, impact=sc_impact,
                halflit=sc_halflit, orbit=sc_orbit, wheel=sc_wheel, month=sc_month, earthshine=sc_earthshine, myth=sc_myth,
                locked=sc_locked, farside=sc_farside, tides=sc_tides, tideclock=sc_tideclock, springneap=sc_springneap,
                solar=sc_solar, coincidence=sc_coincidence, lunar=sc_lunar, tilt=sc_tilt, drift=sc_drift, daylength=sc_daylength,
                wobble=sc_wobble, calendar=sc_calendar, galileo=sc_galileo, footprint=sc_footprint, recap=sc_recap)
