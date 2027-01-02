"""Long #13 (Saturn's rings) scene types. Import alone after long: overrides title (icon "saturn") and wraps timeline
(intro line before the first item is skipped). Adds: meet, float, year, galileo, huygens, division, maxwell, speeds, particles,
mass, wide, thin, edgeon, ringmap, enceladus, phoebe, shepherd, gap, resonance, propeller, roche, ideas, agedust, debate,
ringrain, finale, others, recap. Drawings live in saturn_parts.py (+ space_parts.py, moon_parts.py)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
import cairocffi as cairo
from space_parts import star, starfield, sun, earth, arrow2, SUNC, SKY
from moon_parts import moon, telescope
from saturn_parts import (saturn, globe, ice_chunk, rock_moon, enceladus, cassini_craft, comet, bathtub, blur_saturn, particle_field,
                          balance, RINGS, GOLD, TAN, CREAM, ICE, ICE2, DUSTY)

def s_at(st, i): return st[i] if i < len(st) else 1e9
def on(t, st, i, d=0.45): return ease(prog(t, s_at(st, i) - 0.1, d))
def label(cr, s, x, y, size, col, a):
    if a > 0: pill(cr, s, x, y, size, NAVY, col, a)
def box(cr, s, x, y, size=80, w=520, col=WHITE, a=1.0):
    if a <= 0: return
    cr.new_path(); rrect(cr, x - w / 2, y - size * 0.95, w, size * 1.35, 26); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85 * a); cr.fill()
    text(cr, s, x, y, size, col, HEAD, spacing=3, alpha=a)
def dashed_ellipse(cr, x, y, rx, ry, col=WHITE, a=0.3, w=3):
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, ry / rx); cr.arc(0, 0, rx, 0, 6.283); cr.restore()
    cr.set_source_rgba(*col, a); cr.set_line_width(w); cr.set_dash([10, 10]); cr.stroke(); cr.set_dash([])
def panel(cr, x, y, w, h, col=CYAN, a=1.0):
    cr.new_path(); rrect(cr, x, y, w, h, 24); cr.set_source_rgba(0.02, 0.03, 0.1, 0.8 * a); cr.fill_preserve()
    cr.set_source_rgba(*col, 0.7 * a); cr.set_line_width(4); cr.stroke()
def leader(cr, x0, y0, x1, y1, col, a):
    if a <= 0: return
    cr.new_path(); cr.move_to(x0, y0); cr.line_to(x1, y1); cr.set_source_rgba(*col, 0.8 * a); cr.set_line_width(3); cr.stroke()
    cr.new_path(); cr.arc(x0, y0, 6, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
def planet_ball(cr, x, y, r, c1, c2, a=1.0, bands=0):
    if a <= 0: return
    cr.new_path(); cr.arc(x, y, r, 0, 6.283)
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, *c1, a); g.add_color_stop_rgba(1, *c2, a); cr.set_source(g); cr.fill()
    if bands:
        cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
        for k in range(bands):
            yy = y - r + (k + 0.5) * 2 * r / bands; cr.new_path(); cr.rectangle(x - r, yy - r * 0.05, 2 * r, r * 0.1)
            cr.set_source_rgba(0.5, 0.3, 0.2, 0.25 * a); cr.fill()
        cr.restore()

# ---------------- title ----------------
_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "saturn": return _old_title(cr, t, st, dur, v)
    a = ease(prog(t, 0, 1.0))
    starfield(cr, 0, 120, 1000, 860, 50, a, t, seed=15, rmax=3)
    saturn(cr, 500, 560, 165 * back(prog(t, 0.1, 1.0)), a, t, open_=0.3 + 0.04 * math.sin(t * 0.3), rot=-0.3 + 0.05 * math.sin(t * 0.2))
    a1 = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1400, 440); cr.scale(a1, a1); text(cr, v["t"], 0, 0, 130, WHITE, HEAD, spacing=6); cr.restore()
    a2 = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1400, 540); cr.scale(a2, a2); text(cr, v["t2"], 0, 0, 64, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1400, 640, 32, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))
    for i, (s, col) in enumerate([("ICE", ICE), ("ORIGIN", PINK), ("AGE", AMBER), ("FUTURE", GREEN)]):
        label(cr, s, 1100 + i * 200, 790, 32, col, ease(prog(t, s_at(st, 2) + 1.0 + i * 0.8, 0.4)))

_old_tl = L.SCENES["timeline"]
def sc_timeline(cr, t, st, dur, v):
    if len(st) == len(v["items"]) + 1: st = st[1:]
    return _old_tl(cr, t, st, dur, v)

# ---------------- 1: meet Saturn ----------------
def sc_meet(cr, t, st, dur, v):
    title_block(cr, "THE RINGED GIANT", 180, t, 84, AMBER)
    k1 = on(t, st, 1)
    x = 620 - 160 * k1
    saturn(cr, x, 580, 220 * ease(prog(t, 0.2, 0.7)), 1, t, open_=0.25, rot=-0.15)
    earth(cr, x + 560 - 80 * k1, 580, 23 * ease(prog(t, 0.8, 0.5)), 1, t * 0.3)
    if k1 < 1:
        label(cr, "SATURN: 116,000 KM WIDE", x, 880, 36, AMBER, ease(prog(t, 1.0, 0.4)) * (1 - k1))
        label(cr, "EARTH", x + 560, 640, 30, SKY, ease(prog(t, 1.2, 0.4)) * (1 - k1))
        banner(cr, "ABOUT 9 EARTHS WIDE", 1380, 330, CYAN, 2.2, t, 48, rot=0)
        if t > 2.2 + 3.0: banner(cr, "764 EARTHS INSIDE", 1380, 760, PINK, 5.2, t, 48, rot=0)
    if k1 > 0:
        cx, cy, R = 1420, 560, 260
        layers = [(1.0, (0.93, 0.8, 0.55)), (0.82, (0.75, 0.6, 0.45)), (0.55, (0.45, 0.5, 0.7)), (0.22, (0.55, 0.45, 0.4))]
        for rr, col in layers:
            cr.new_path(); cr.arc(cx, cy, R * rr * k1, 0, 6.283); cr.set_source_rgba(*col, k1); cr.fill()
        for i, (s, y, col) in enumerate([("HYDROGEN + HELIUM GAS", 300, GOLD), ("LIQUID HYDROGEN", 480, TAN), ("METALLIC HYDROGEN", 640, SKY), ("CORE", 820, PINK)]):
            label(cr, s, cx, y if i != 3 else 560, 28, col, ease(prog(t, s_at(st, 1) + 0.6 + i * 0.6, 0.4)))
        banner(cr, "NO SOLID SURFACE", cx, 900, PINK, s_at(st, 1) + 3.5, t, 44, rot=0)

def sc_float(cr, t, st, dur, v):
    title_block(cr, "SATURN WOULD FLOAT!", 180, t, 90, AMBER)
    bathtub(cr, 960, 360, 1100, 460, ease(prog(t, 0.2, 0.5)), t, water=0.5)
    drop = ease(prog(t, 0.8, 1.2))
    y = 100 + (560 - 100) * drop + 10 * math.sin(t * 2.2) * drop
    saturn(cr, 960, y, 130, 1, t, open_=0.28, rot=-0.1 + 0.04 * math.sin(t * 1.5))
    bathtub(cr, 960, 360, 1100, 460, 0.7 * ease(prog(t, 0.2, 0.5)), t, water=0.5)
    label(cr, "SATURN: 0.69 g/cm³", 560, 900, 34, AMBER, ease(prog(t, 2.2, 0.4)))
    label(cr, "WATER: 1.00 g/cm³", 1360, 900, 34, SKY, ease(prog(t, 2.8, 0.4)))

def sc_year(cr, t, st, dur, v):
    k1 = s_at(st, 1)
    if t < k1 - 0.2:
        title_block(cr, "ONE SATURN YEAR", 180, t, 84, AMBER)
        sun(cr, 960, 580, 70, 1, t)
        dashed_ellipse(cr, 960, 580, 620, 250, WHITE, 0.3)
        earth(cr, 960 + 150 * math.cos(t * 2.0), 580 + 60 * math.sin(t * 2.0), 14, 1, t)
        th = 0.6 + t * 2.0 / 29.5 * 3
        saturn(cr, 960 + 620 * math.cos(th), 580 + 250 * math.sin(th), 48, 1, t, open_=0.3, rot=-0.3)
        box(cr, "29.5 EARTH YEARS", 960, 920, 70, 700, AMBER, ease(prog(t, 2.5, 0.5)))
        label(cr, "1.4 BILLION KM FROM THE SUN", 960, 300, 34, CYAN, ease(prog(t, 1.0, 0.4)))
    else:
        tt = t - k1
        title_block(cr, "THE MOON KING", 180, tt, 84, AMBER)
        saturn(cr, 700, 580, 150, 1, t, open_=0.3, rot=-0.2)
        rnd = random.Random(7); n = int(274 * ease(prog(tt, 1.0, 5.0)))
        for i in range(n):
            R = rnd.uniform(380, 620); ph = rnd.uniform(0, 6.283); sp = 0.6 * (400 / R) ** 1.5 * (1 if rnd.random() < 0.7 else -1)
            ang = ph + t * sp; x = 700 + R * math.cos(ang); y = 580 + R * 0.42 * math.sin(ang)
            cr.new_path(); cr.arc(x, y, rnd.choice([2, 2.5, 3, 4]), 0, 6.283); cr.set_source_rgba(*SOFT, 0.85); cr.fill()
        box(cr, f"{n} MOONS", 1500, 520, 90, 560, AMBER, ease(prog(tt, 0.8, 0.4)))
        label(cr, "128 NEW MOONS ANNOUNCED IN 2025", 1500, 680, 30, CYAN, ease(prog(tt, 3.0, 0.4)))

# ---------------- 2: Galileo / Huygens / Cassini ----------------
def sc_galileo(cr, t, st, dur, v):
    pill(cr, "1610", 380, 220, 50, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    telescope(cr, 480, 720, 1.6, ease(prog(t, 0.2, 0.5)), -0.5)
    bust(cr, 220, 420, 90, ease(prog(t, 0.3, 0.5)), PINK)
    text(cr, "GALILEO", 220, 560, 40, PINK, HEAD, alpha=ease(prog(t, 0.5, 0.4)), spacing=2)
    cx, cy, R = 1250, 540, 300
    a = ease(prog(t, 0.5, 0.6))
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(0.01, 0.01, 0.04, 0.95 * a); cr.fill()
    vanish = ease(prog(t, s_at(st, 2) + 0.4, 1.0)) * (1 - ease(prog(t, s_at(st, 2) + 4.8, 1.0)))
    blur_saturn(cr, cx, cy, 1.2, a, 1 - vanish)
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.set_line_width(10); cr.stroke()
    text(cr, "WHAT GALILEO SAW", cx, cy - R - 30, 40, SOFT, HEAD, alpha=a, spacing=2)
    if s_at(st, 1) < t < s_at(st, 2):
        for sx in (-1, 1): leader(cr, cx + sx * 140, cy + 40, cx + sx * 200, cy + 200, CYAN, on(t, st, 1))
        label(cr, "TWO BIG MOONS?", cx, cy + 250, 36, CYAN, on(t, st, 1))
    if t > s_at(st, 2):
        banner(cr, "1612: THE 'EARS' VANISH!", cx, cy + 250, PINK, s_at(st, 2) + 0.6, t, 44, rot=0)

def sc_huygens(cr, t, st, dur, v):
    bust(cr, 420, 520, 190 * back(prog(t, 0, 0.6)), 1.0, CYAN)
    text(cr, "CHRISTIAAN HUYGENS", 420, 790, 44, WHITE, HEAD, alpha=ease(prog(t, 0.3, 0.4)), spacing=2)
    label(cr, "1659", 420, 860, 36, AMBER, ease(prog(t, 0.5, 0.4)))
    k1 = on(t, st, 1); k2 = s_at(st, 2)
    op = 0.32 * (1 - ease_io(prog(t, k2 + 1.0, 2.0)))
    saturn(cr, 1320, 520, 150 * k1, k1, t, open_=op, rot=-0.12 if op > 0.02 else 0)
    if t < k2 + 1.0: label(cr, "A THIN, FLAT RING", 1320, 860, 38, CYAN, k1)
    else: banner(cr, "EDGE-ON: IT DISAPPEARS", 1320, 860, PINK, k2 + 2.6, t, 44, rot=0)

def sc_division(cr, t, st, dur, v):
    pill(cr, "1675", W / 2, 190, 50, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    saturn(cr, 900, 580, 200, 1, t, open_=0.33, rot=-0.12, hi="CD" if t > 1.8 else None)
    a = ease(prog(t, 2.0, 0.5))
    leader(cr, 900 + 1.99 * 200 * math.cos(-0.12), 580 + 1.99 * 200 * math.sin(-0.12) + 12, 1500, 330, AMBER, a)
    label(cr, "THE CASSINI DIVISION", 1550, 300, 36, AMBER, a)
    label(cr, "B RING", 760, 880, 32, CREAM, ease(prog(t, 3.5, 0.4)))
    label(cr, "A RING", 1120, 880, 32, CREAM, ease(prog(t, 3.9, 0.4)))

# ---------------- 3: made of ----------------
def sc_maxwell(cr, t, st, dur, v):
    cx, cy = 760, 560
    k1, k2 = s_at(st, 1), s_at(st, 2)
    title_block(cr, "SOLID, LIQUID... OR PIECES?", 180, t, 76, AMBER)
    globe(cr, cx, cy, 130, 1)
    if t < k2:
        brk = ease(prog(t, k1 + 2.5, 1.5))
        for i in range(12):
            a0 = i * 6.283 / 12 + t * 0.15; a1 = a0 + 6.283 / 12 - 0.01
            d = 40 * brk * (1 + (i % 3)); mid = (a0 + a1) / 2
            cr.save(); cr.translate(d * math.cos(mid), d * math.sin(mid) * 0.6)
            cr.new_path(); cr.arc(cx, cy, 340, a0, a1); cr.arc_negative(cx, cy, 200, a1, a0); cr.close_path()
            cr.set_source_rgba(0.75, 0.72, 0.68, ease(prog(t, 0.3, 0.5))); cr.fill_preserve(); cr.set_source_rgba(0.2, 0.2, 0.25, 0.8); cr.set_line_width(3 if t > k1 else 1); cr.stroke()
            cr.restore()
        if t > k1:
            bust(cr, 1520, 480, 120, on(t, st, 1), PINK)
            text(cr, "JAMES CLERK MAXWELL", 1520, 660, 38, WHITE, HEAD, alpha=on(t, st, 1), spacing=2); label(cr, "1859", 1520, 720, 32, AMBER, on(t, st, 1))
            if t > k1 + 2.5: banner(cr, "A SOLID RING WOULD BREAK", 760, 930, PINK, k1 + 2.5, t, 44, rot=0)
    else:
        rnd = random.Random(1)
        for i in range(260):
            rr = rnd.uniform(200, 340); ph = rnd.uniform(0, 6.283); w = 0.9 * (200 / rr) ** 1.5
            ang = ph + t * w
            ice_chunk(cr, cx + rr * math.cos(ang), cy + rr * math.sin(ang), rnd.uniform(3, 9), ease(prog(t, k2, 0.8)), seed=i, rot=t)
        bust(cr, 1520, 480, 120, 1, PINK); text(cr, "JAMES CLERK MAXWELL", 1520, 660, 38, WHITE, HEAD, spacing=2)
        banner(cr, "COUNTLESS TINY MOONS", 1520, 800, GREEN, k2 + 1.5, t, 44, rot=0)

def sc_speeds(cr, t, st, dur, v):
    title_block(cr, "INNER RINGS MOVE FASTER", 180, t, 80, AMBER)
    cx, cy, U = 700, 580, 150
    globe(cr, cx, cy, U, 1)
    rnd = random.Random(3); sc = 0.35
    for i in range(300):
        rr = rnd.uniform(1.24, 2.27); ph = rnd.uniform(0, 6.283); w = sc * 6.283 / (5.8 * (rr / 1.24) ** 1.5)
        ang = ph + t * w
        cr.new_path(); cr.arc(cx + rr * U * math.cos(ang), cy + rr * U * math.sin(ang), 2.5, 0, 6.283); cr.set_source_rgba(*CREAM, 0.6); cr.fill()
    for rr, col, lab, y in ((1.24, CYAN, "INNER EDGE: UNDER 6 HOURS", 440), (2.27, PINK, "OUTER EDGE: ABOUT 14 HOURS", 640)):
        w = sc * 6.283 / (5.8 * (rr / 1.24) ** 1.5); ang = t * w - 1.0
        for j in range(12):
            a2 = ang - j * 0.04; cr.new_path(); cr.arc(cx + rr * U * math.cos(a2), cy + rr * U * math.sin(a2), 14 - j, 0, 6.283); cr.set_source_rgba(*col, 0.9 - j * 0.07); cr.fill()
        a = on(t, st, 1) if rr < 2 else on(t, st, 1, 0.45) * ease(prog(t, s_at(st, 1) + 2.5, 0.4))
        label(cr, lab, 1480, y, 34, col, a)
    label(cr, "1895: JAMES KEELER", 1480, 300, 34, AMBER, ease(prog(t, 0.6, 0.4)))
    label(cr, "SEPARATE PIECES, DIFFERENT SPEEDS", 1480, 820, 30, GREEN, ease(prog(t, 4.0, 0.4)))

def sc_particles(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, ["MOSTLY WATER ICE", "ALL SIZES", "WHY THEY SHINE"][k], 180, t - (st[k] if k else 0), 84, AMBER)
    if k == 0:
        particle_field(cr, 0, 260, W, 700, 0.45, t, n=80, seed=2, rmin=4, rmax=36, drift=30)
        kk = ease(prog(t, 2.0, 1.4)); bx, by, bw = 360, 500, 1200
        cr.new_path(); rrect(cr, bx, by, bw, 100, 50); cr.set_source_rgba(0.02, 0.03, 0.1, 0.8); cr.fill()
        cr.new_path(); rrect(cr, bx, by, bw * 0.95 * kk + 1, 100, 50); cr.set_source_rgb(*ICE); cr.fill()
        cr.new_path(); rrect(cr, bx + bw * 0.95, by, bw * 0.05 * kk, 100, 24); cr.set_source_rgb(0.6, 0.45, 0.3); cr.fill()
        text(cr, "MORE THAN 95% WATER ICE", bx + 50, by + 68, 52, NAVY, HEAD, align="l", alpha=kk, spacing=2)
        label(cr, "+ A LITTLE ROCK AND DUST", bx + bw - 200, by + 170, 32, TAN, kk)
    elif k == 1:
        tt = t - st[1]
        sizes = [(230, 6, "DUST / SAND"), (560, 22, "SNOWBALL"), (900, 60, "CAR"), (1320, 130, "HOUSE"), (1720, 180, "MOUNTAIN?")]
        for i, (x, r, lab) in enumerate(sizes):
            a = back(prog(tt, 0.3 + i * 1.3, 0.5))
            if i == 4: r2 = r * a; cr.save(); cr.new_path(); cr.rectangle(0, 0, W, 900); cr.clip(); ice_chunk(cr, x + 80, 600, r2, 0.9, seed=31, rot=0.3); cr.restore()
            else: ice_chunk(cr, x, 600, r * a, 1, seed=i * 5 + 2, rot=t * 0.15)
            text(cr, lab, x if i < 4 else 1700, 880, 40, WHITE if i < 4 else PINK, HEAD, alpha=ease(prog(tt, 0.3 + i * 1.3, 0.4)), spacing=2)
    else:
        tt = t - st[2]
        sun(cr, 100, 300, 90, 1, t)
        particle_field(cr, 300, 380, 1620, 520, 1, t, n=70, seed=8, rmin=6, rmax=38, drift=25)
        for i in range(8):
            ph = (t * 0.7 + i * 0.37) % 1; x = 400 + i * 190; y = 450 + (i * 97) % 380
            glow_circle(cr, x, y, 40 * math.sin(ph * 3.14), WHITE, 0.8)
        label(cr, "CLEAN ICE REFLECTS SUNLIGHT", 1100, 320, 36, AMBER, ease(prog(tt, 0.5, 0.4)))

def sc_mass(cr, t, st, dur, v):
    title_block(cr, "SURPRISINGLY LIGHT", 180, t, 84, AMBER)
    tilt = 0.18 * ease(prog(t, 2.0, 1.5))
    (lx, ly), (rx, ry) = balance(cr, 960, 420, tilt, ease(prog(t, 0.2, 0.5)), 760)
    rock_moon(cr, lx, ly - 85, 80 * ease(prog(t, 0.6, 0.5)), 1, seed=5, col=(0.8, 0.8, 0.82), crater=True)
    rnd = random.Random(4)
    for i in range(40):
        ice_chunk(cr, rx + rnd.uniform(-70, 70), ry - 20 - rnd.uniform(0, 60) * (1 - abs(rnd.uniform(-1, 1))), rnd.uniform(6, 14) * ease(prog(t, 1.0, 0.5)), 1, seed=i)
    label(cr, "MIMAS (396 KM WIDE)", lx, ly + 110, 32, SOFT, ease(prog(t, 1.2, 0.4)))
    label(cr, "ALL THE RINGS", rx, ry + 110, 32, ICE, ease(prog(t, 1.4, 0.4)))
    banner(cr, "ABOUT 40% OF MIMAS'S MASS", 960, 900, PINK, 3.5, t, 48, rot=0)

# ---------------- 4: wide but thin ----------------
def sc_wide(cr, t, st, dur, v):
    title_block(cr, "270,000 KM ACROSS", 180, t, 90, AMBER)
    x0 = 200; full = 1520
    a = ease(prog(t, 0.5, 0.6)); k = ease(prog(t, 0.8, 1.6))
    earth(cr, x0, 420, 40, a, t); moon(cr, x0 + full, 420, 20, a, 1.0)
    cr.new_path(); cr.move_to(x0 + 45, 420); cr.line_to(x0 + 45 + (full - 70) * k, 420); cr.set_source_rgba(*SKY, a); cr.set_line_width(8); cr.stroke()
    label(cr, "EARTH TO MOON: 384,400 KM", 960, 340, 32, SKY, a)
    w2 = full * 270000 / 384400; k2 = ease(prog(t, 2.6, 1.6))
    saturn(cr, x0 + w2 / 2, 700, w2 / 2 / 2.27 * k2, 1, t, open_=0.18, rot=0)
    cr.new_path(); cr.move_to(x0, 860); cr.line_to(x0 + w2 * k2, 860); cr.set_source_rgba(*AMBER, k2); cr.set_line_width(8); cr.stroke()
    label(cr, "MAIN RINGS: ABOUT 270,000 KM", x0 + w2 / 2, 920, 32, AMBER, k2)
    label(cr, "OVER TWO THIRDS!", 1620, 700, 36, PINK, ease(prog(t, 5.0, 0.4)))

def building(cr, x, y, w, h, a=1.0):
    cr.new_path(); cr.rectangle(x - w / 2, y - h, w, h); cr.set_source_rgba(*SOFT, a); cr.fill()
    for r in range(3):
        for c in range(3):
            cr.new_path(); cr.rectangle(x - w / 2 + w * (0.12 + c * 0.3), y - h + h * (0.1 + r * 0.31), w * 0.18, h * 0.16); cr.set_source_rgba(*NAVY, a); cr.fill()

def sc_thin(cr, t, st, dur, v):
    k = step_of(t, st)
    if k == 0:
        title_block(cr, "ONLY ABOUT 10 METRES THICK", 180, t, 80, AMBER)
        saturn(cr, 500, 560, 140, 1, t, open_=0.0, rot=0)
        a = ease(prog(t, 1.2, 0.5))
        panel(cr, 1000, 330, 800, 480, AMBER, a)
        leader(cr, 500 + 2.0 * 140, 560, 1000, 570, AMBER, a)
        cr.new_path(); cr.rectangle(1020, 640, 480, 60); cr.set_source_rgba(*CREAM, a); cr.fill()
        particle_field(cr, 1020, 640, 480, 60, a, t, n=30, seed=3, rmin=3, rmax=12, drift=20)
        building(cr, 1650, 700, 90, 60, a)
        cr.new_path(); cr.move_to(1020, 700); cr.line_to(1780, 700); cr.set_source_rgba(1, 1, 1, 0.3 * a); cr.set_line_width(2); cr.stroke()
        text(cr, "RING: ABOUT 10 M", 1260, 770, 38, CREAM, HEAD, alpha=a, spacing=2); text(cr, "3-STOREY BUILDING", 1650, 770, 28, SOFT, HEAD, alpha=a, spacing=2)
    elif k == 1:
        tt = t - st[1]; title_block(cr, "THINNER THAN PAPER", 180, tt, 84, AMBER)
        a = ease(prog(tt, 0.2, 0.5))
        cr.new_path(); rrect(cr, 260, 360, 1400, 440, 20); cr.set_source_rgba(0.15, 0.5, 0.25, a); cr.fill()
        cr.new_path(); cr.move_to(960, 360); cr.line_to(960, 800); cr.set_source_rgba(1, 1, 1, 0.7 * a); cr.set_line_width(5); cr.stroke()
        cr.new_path(); cr.arc(960, 580, 80, 0, 6.283); cr.stroke()
        kk = ease(prog(tt, 1.2, 1.0))
        cr.new_path(); cr.save(); cr.translate(960, 580); cr.scale(1, 0.12); cr.arc(0, 0, 680 * kk, 0, 6.283); cr.restore(); cr.set_source_rgba(*CREAM, 0.8 * kk); cr.set_line_width(14); cr.stroke()
        label(cr, "RINGS SHRUNK TO A FOOTBALL FIELD", 960, 300, 34, CYAN, a)
        label(cr, "THINNER THAN A SHEET OF PAPER", 960, 880, 36, AMBER, ease(prog(tt, 3.0, 0.4)))
    else:
        tt = t - st[2]; title_block(cr, "RIPPLES AND PEAKS", 180, tt, 84, AMBER)
        a = ease(prog(tt, 0.2, 0.5))
        cr.new_path(); cr.move_to(100, 620)
        for i in range(0, 1721, 8):
            x = 100 + i; bump = 160 * math.exp(-((x - 1300) / 90) ** 2) * ease(prog(tt, 1.0, 1.0)) + 8 * math.sin(x * 0.05 + t)
            cr.line_to(x, 620 - bump)
        cr.line_to(1820, 660); cr.line_to(100, 660); cr.close_path(); cr.set_source_rgba(*CREAM, a); cr.fill()
        sun(cr, 80, 380, 60, a, t)
        cr.new_path(); cr.move_to(1300, 460); cr.line_to(1820, 700); cr.line_to(1820, 740); cr.line_to(1300, 660); cr.close_path(); cr.set_source_rgba(0, 0, 0, 0.3 * ease(prog(tt, 1.6, 0.5))); cr.fill()
        label(cr, "OVER 2 KM HIGH", 1300, 380, 36, PINK, ease(prog(tt, 1.5, 0.4)))
        label(cr, "SEEN BY CASSINI", 1300, 800, 32, CYAN, ease(prog(tt, 2.2, 0.4)))

def sc_edgeon(cr, t, st, dur, v):
    k1, k2 = s_at(st, 1), s_at(st, 2)
    title_block(cr, "WHY THE RINGS VANISH", 170, t, 80, AMBER)
    years = [("2017", 0.0), ("2025", 0.25), ("2032", 0.5), ("2039", 0.75), ("2047", 1.0)]
    if t < k1: ph = 0.0
    elif t < k2: ph = 0.75 * ease_io(prog(t, k1 + 0.3, max(1.0, k2 - k1 - 0.6)))
    else: ph = 0.75 - 0.5 * ease_io(prog(t, k2 + 0.3, 2.0))
    op = 0.42 * math.cos(ph * 2 * math.pi)
    saturn(cr, 960, 530, 150, 1, t, open_=abs(op), rot=0)
    if t < k1:
        a = ease(prog(t, 1.0, 0.5))
        cr.new_path(); cr.move_to(960 - 260 * math.sin(0.47), 530 - 260 * math.cos(0.47)); cr.line_to(960 + 260 * math.sin(0.47), 530 + 260 * math.cos(0.47))
        cr.set_source_rgba(*PINK, a); cr.set_line_width(5); cr.set_dash([12, 8]); cr.stroke(); cr.set_dash([])
        label(cr, "TILTED ABOUT 27°", 1400, 330, 36, PINK, a)
    # year strip
    x0, x1, y = 360, 1560, 870
    cr.new_path(); cr.move_to(x0, y); cr.line_to(x1, y); cr.set_source_rgba(*GREY, 0.8); cr.set_line_width(5); cr.stroke()
    for s, p in years:
        x = x0 + (x1 - x0) * p; edge = p in (0.25, 0.75)
        cr.new_path(); cr.arc(x, y, 10, 0, 6.283); cr.set_source_rgb(*(PINK if edge else CYAN)); cr.fill()
        text(cr, s, x, y + 55, 36, WHITE, HEAD, spacing=2)
        text(cr, "EDGE-ON" if edge else "WIDE OPEN", x, y - 25, 24, PINK if edge else CYAN, HEAD, spacing=1)
    mx = x0 + (x1 - x0) * ph
    cr.new_path(); cr.move_to(mx, y - 60); cr.line_to(mx - 14, y - 84); cr.line_to(mx + 14, y - 84); cr.close_path(); cr.set_source_rgb(*AMBER); cr.fill()
    label(cr, "FROM ABOVE" if op >= 0 else "FROM BELOW", 1560, 530, 32, CYAN if op >= 0 else GREEN, ease(prog(t, k1, 0.4)) if abs(op) > 0.06 else 0)
    if t > k2 + 2.4 and abs(op) < 0.03: banner(cr, "LAST TIME: MARCH 2025", 1440, 330, PINK, k2 + 2.4, t, 44, rot=0)

# ---------------- 5: family ----------------
def sc_ringmap(cr, t, st, dur, v):
    title_block(cr, "THE RINGS OF SATURN", 170, t, 84, AMBER)
    cx, cy, R = 560, 580, 165
    k2 = on(t, st, 2)
    saturn(cr, cx, cy, R, 1, t, open_=0.32, rot=0, extra=("G", "E") if k2 > 0.5 else ())
    names = [("D", "FAINT", 1.17, 1), ("C", "", 1.38, 1), ("B", "BIGGEST, BRIGHTEST", 1.74, 1), ("CD", "CASSINI DIVISION", 1.99, 2),
             ("A", "", 2.15, 2), ("F", "NARROW", 2.33, 2), ("G", "FAINT", 2.81, 2), ("E", "WIDE AND FAINT", 3.6, 2)]
    for i, (n, sub, rr, step) in enumerate(names):
        a = ease(prog(t, s_at(st, step) + (i - (0 if step == 1 else 3)) * 0.7, 0.4))
        if a <= 0: continue
        px, py = cx + rr * R, cy
        ly = 280 + i * 78
        leader(cr, px, py, 1380, ly - 10, CREAM if n != "B" else AMBER, a)
        nm = "CASSINI DIVISION" if n == "CD" else n + " RING"
        text(cr, nm, 1400, ly, 44, AMBER if n == "B" else WHITE, HEAD, align="l", alpha=a, spacing=2)
        if sub and n != "CD": text(cr, sub, 1600, ly, 28, SOFT, align="l", alpha=a)
    label(cr, "NAMED IN ORDER OF DISCOVERY", cx, 930, 32, CYAN, ease(prog(t, 1.5, 0.4)))

def sc_enceladus(cr, t, st, dur, v):
    title_block(cr, "ENCELADUS FEEDS THE E RING", 170, t, 80, AMBER)
    enceladus(cr, 620, 420, 120 * back(prog(t, 0.1, 0.6)), 1, t, jets=ease(prog(t, 2.0, 1.0)))
    # E ring band and particles flowing into it
    a = ease(prog(t, 3.5, 1.0))
    cr.new_path(); cr.save(); cr.translate(960, 1350); cr.scale(1, 0.45); cr.arc(0, 0, 1300, 0, 6.283); cr.restore()
    cr.set_source_rgba(*ICE, 0.18 * a); cr.set_line_width(160); cr.stroke()
    rnd = random.Random(5)
    for i in range(60):
        ph = (t * 0.15 + rnd.random()) % 1; x = 300 + ph * 1500; y = 1350 - 0.45 * math.sqrt(max(0, 1300 ** 2 - (x - 960) ** 2)) + rnd.uniform(-60, 60)
        cr.new_path(); cr.arc(x, y, rnd.uniform(2, 4), 0, 6.283); cr.set_source_rgba(*ICE, 0.8 * a); cr.fill()
    label(cr, "OCEAN UNDER THE ICE", 1350, 330, 34, SKY, ease(prog(t, 1.0, 0.4)))
    label(cr, "JETS FROM THE SOUTH POLE", 1350, 430, 34, ICE, ease(prog(t, 2.6, 0.4)))
    label(cr, "ICE GRAINS JOIN THE E RING", 1350, 530, 34, AMBER, ease(prog(t, 4.5, 0.4)))

def sc_phoebe(cr, t, st, dur, v):
    k1, k2 = s_at(st, 1), s_at(st, 2)
    title_block(cr, "THE BIGGEST RING", 170, t, 84, AMBER)
    ir = ease(prog(t, k2 + 1.0, 1.0))
    if ir > 0:
        cr.set_source_rgba(0.25, 0.05, 0.02, 0.5 * ir); cr.paint()
    a = ease(prog(t, 1.0, 1.5))
    col = tuple(c * (1 - ir) + d * ir for c, d in zip((0.45, 0.42, 0.45), (1.0, 0.45, 0.2)))
    cr.save(); cr.translate(960, 560); cr.rotate(-0.42); cr.scale(1, 0.32)
    for w, al in ((220, 0.08), (140, 0.12), (70, 0.18)):
        cr.new_path(); cr.arc(0, 0, 760, 0, 6.283); cr.set_source_rgba(*col, (al * 1.2 + al * 1.6 * ir) * a); cr.set_line_width(w); cr.stroke()
    cr.restore()
    saturn(cr, 960, 560, 16, 1, t, open_=0.3, rot=-0.1)
    rock_moon(cr, 960 + 760 * math.cos(2.6 + t * 0.02) * math.cos(-0.42) - 0.32 * 760 * math.sin(2.6 + t * 0.02) * math.sin(-0.42),
              560 + 760 * math.cos(2.6 + t * 0.02) * math.sin(-0.42) + 0.32 * 760 * math.sin(2.6 + t * 0.02) * math.cos(-0.42), 14, a, seed=2, col=(0.5, 0.45, 0.42))
    label(cr, "SATURN", 960, 620, 26, GOLD, a)
    label(cr, "2009: NASA'S SPITZER TELESCOPE", 960, 300, 32, CYAN, ease(prog(t, 0.6, 0.4)))
    if t > k1: banner(cr, "ABOUT 1 BILLION EARTHS COULD FIT INSIDE", 960, 900, PINK, k1 + 2.5, t, 42, rot=0)
    if t > k2: label(cr, "FOUND IN INFRARED LIGHT", 1500, 420, 32, AMBER, ease(prog(t, k2 + 1.2, 0.4)))
    label(cr, "PHOEBE", 330, 830, 28, SOFT, ease(prog(t, 3.0, 0.4)) * (1 - ease(prog(t, k1 + 2.0, 0.4))))

# ---------------- 6: moons shape the rings ----------------
def sc_shepherd(cr, t, st, dur, v):
    title_block(cr, "SHEPHERD MOONS", 170, t, 84, AMBER)
    cx, cy, Rr = 960, 2400, 1900
    rnd = random.Random(6)
    px = 960 + 600 * math.sin(t * 0.25)
    for i in range(1600):
        ang = -math.pi / 2 + rnd.uniform(-0.55, 0.55); dr = rnd.gauss(0, 6)
        x = cx + (Rr + dr) * math.cos(ang); y = cy + (Rr + dr) * math.sin(ang)
        kink = 30 * math.exp(-((x - px - 120) / 120) ** 2) * math.sin((x - px) * 0.05) * ease(prog(t, s_at(st, 1), 1.0))
        cr.new_path(); cr.arc(x, y + kink, rnd.uniform(1.5, 3.2), 0, 6.283); cr.set_source_rgba(*CREAM, 0.9 * ease(prog(t, 0.2, 0.6))); cr.fill()
    def ypos(x, off): return cy - math.sqrt(Rr ** 2 - (x - cx) ** 2) + off
    a1 = on(t, st, 1)
    rock_moon(cr, px, ypos(px, 110), 36 * a1, 1, seed=1, col=(0.85, 0.82, 0.76), stretch=1.5)
    qx = 960 - 500 * math.sin(t * 0.18 + 1.0)
    rock_moon(cr, qx, ypos(qx, -110), 32 * a1, 1, seed=4, col=(0.8, 0.8, 0.8), stretch=1.3)
    label(cr, "PROMETHEUS (INSIDE)", px, ypos(px, 190), 30, CYAN, a1)
    label(cr, "PANDORA (OUTSIDE)", qx, ypos(qx, -180), 30, PINK, a1)
    label(cr, "F RING", 240, ypos(240, -40), 32, CREAM, ease(prog(t, 0.8, 0.4)))
    if t > s_at(st, 2): banner(cr, "LIKE SHEEPDOGS HERDING SHEEP", 960, 900, GREEN, s_at(st, 2) + 1.2, t, 44, rot=0)

def ring_band(cr, x0, y0, w, h, a, t, seed=1, gap=None, gap_w=0, wave=None):
    rnd = random.Random(seed)
    cr.save(); cr.new_path(); cr.rectangle(x0, y0, w, h); cr.clip()
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgba(0, *CREAM, 0.55 * a); g.add_color_stop_rgba(1, *TAN, 0.55 * a)
    cr.set_source(g); cr.rectangle(x0, y0, w, h); cr.fill()
    for i in range(int(h / 6)):
        y = y0 + i * 6; cr.new_path(); cr.rectangle(x0, y, w, 3); cr.set_source_rgba(1, 1, 1, rnd.uniform(0, 0.12) * a); cr.fill()
    if gap is not None:
        cr.new_path(); cr.move_to(x0, gap - gap_w / 2)
        for i in range(0, int(w) + 1, 6):
            x = x0 + i; d = wave(x) if wave else 0
            cr.line_to(x, gap - gap_w / 2 - d)
        for i in range(int(w), -1, -6):
            x = x0 + i; d = wave(x) if wave else 0
            cr.line_to(x, gap + gap_w / 2 + d)
        cr.close_path(); cr.set_source_rgba(0.02, 0.03, 0.1, 0.95 * a); cr.fill()
    cr.restore()

def sc_gap(cr, t, st, dur, v):
    title_block(cr, "MOONS INSIDE THE RINGS", 170, t, 84, AMBER)
    a = ease(prog(t, 0.2, 0.5))
    ring_band(cr, 160, 270, 1600, 280, a, t, seed=2, gap=410, gap_w=70)
    px = 160 + (t * 160) % 1600
    rock_moon(cr, px, 410, 26 * a, 1, seed=7, col=(0.88, 0.84, 0.76), stretch=1.2)
    label(cr, "PAN CLEARS THE ENCKE GAP", 960, 590, 32, CYAN, ease(prog(t, 1.2, 0.4)))
    k1 = on(t, st, 1)
    if k1 > 0:
        dx = 160 + ((t - s_at(st, 1)) * 140) % 1600
        wv = lambda x: 14 * math.exp(-max(0, dx - x) / 260) * math.sin((dx - x) * 0.045) * (1 if x < dx else 0)
        ring_band(cr, 160, 650, 1600, 200, k1, t, seed=3, gap=750, gap_w=26, wave=wv)
        rock_moon(cr, dx, 750, 10 * k1, 1, seed=8, col=(0.9, 0.86, 0.8))
        label(cr, "DAPHNIS MAKES WAVES", 960, 900, 32, PINK, k1)

def sc_resonance(cr, t, st, dur, v):
    title_block(cr, "A RHYTHM IN THE RINGS", 170, t, 84, AMBER)
    cx, cy = 720, 580
    globe(cr, cx, cy, 90, 1)
    r1, r2 = 200, 200 * 2 ** (2 / 3)
    dashed_ellipse(cr, cx, cy, r1, r1 * 0.9, CREAM, 0.4); dashed_ellipse(cr, cx, cy, r2, r2 * 0.9, SOFT, 0.4)
    w = 0.55; tt = max(0, t - 0.8)
    a1 = -math.pi / 2 + 2 * w * tt; a2 = -math.pi / 2 + w * tt
    p1 = (cx + r1 * math.cos(a1), cy + r1 * 0.9 * math.sin(a1)); p2 = (cx + r2 * math.cos(a2), cy + r2 * 0.9 * math.sin(a2))
    lined = (tt * w / math.pi) % 2 < 0.08 and tt > 0.5
    if lined: glow_circle(cr, *p1, 60, AMBER, 0.8)
    ice_chunk(cr, *p1, 16, 1, seed=3)
    rock_moon(cr, *p2, 30, 1, seed=5, col=(0.8, 0.8, 0.82), crater=True)
    text(cr, "MIMAS", p2[0], p2[1] - 44, 28, SOFT, HEAD, spacing=2)
    n1 = int(2 * w * tt / 6.283); n2 = int(w * tt / 6.283)
    box(cr, f"PARTICLE: {n1} ORBITS", 1440, 380, 50, 620, CREAM, ease(prog(t, 0.6, 0.4)))
    box(cr, f"MIMAS: {n2} ORBITS", 1440, 500, 50, 620, SOFT, ease(prog(t, 0.6, 0.4)))
    if lined: label(cr, "TUG!", p1[0] + 70, p1[1], 30, AMBER, 1)
    k2 = on(t, st, 2)
    if k2 > 0:
        sx, sy = 1440, 640
        sw = 0.5 * math.sin((t - s_at(st, 2)) * 2.5) * min(1, (t - s_at(st, 2)) * 0.3 + 0.2)
        cr.new_path(); cr.move_to(sx - 160, sy); cr.line_to(sx + 160, sy); cr.set_source_rgba(*SOFT, k2); cr.set_line_width(8); cr.stroke()
        bx, by = sx + 200 * math.sin(sw), sy + 200 * math.cos(sw)
        for ox in (-40, 40):
            cr.new_path(); cr.move_to(sx + ox, sy); cr.line_to(bx + ox, by); cr.set_source_rgba(*SOFT, k2); cr.set_line_width(4); cr.stroke()
        cr.new_path(); rrect(cr, bx - 60, by - 8, 120, 18, 6); cr.set_source_rgba(*AMBER, k2); cr.fill()
        label(cr, "SMALL PUSHES, RIGHT ON TIME", 1440, 930, 30, GREEN, k2)

def sc_propeller(cr, t, st, dur, v):
    title_block(cr, "HIDDEN MOONLETS", 170, t, 84, AMBER)
    a = ease(prog(t, 0.2, 0.5))
    ring_band(cr, 160, 280, 1600, 600, a, t, seed=9)
    k = ease(prog(t, 1.5, 1.5)); cx, cy = 960, 580
    for sgn in (-1, 1):
        cr.new_path(); cr.save(); cr.translate(cx + sgn * 160 * k, cy + sgn * 40 * k); cr.rotate(0.15); cr.scale(1, 0.22)
        cr.arc(0, 0, 200 * k + 1, 0, 6.283); cr.restore(); cr.set_source_rgba(0.02, 0.03, 0.1, 0.75 * k); cr.fill()
        cr.new_path(); cr.save(); cr.translate(cx + sgn * 170 * k, cy + sgn * 40 * k - sgn * 20); cr.rotate(0.15); cr.scale(1, 0.08)
        cr.arc(0, 0, 190 * k + 1, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 1, 1, 0.35 * k); cr.fill()
    rock_moon(cr, cx, cy, 14 * a, 1, seed=6, col=(0.9, 0.88, 0.85))
    label(cr, "A MOONLET", cx, cy + 120, 32, CYAN, ease(prog(t, 2.2, 0.4)))
    label(cr, "'PROPELLER' MARKS", cx, 340, 34, PINK, ease(prog(t, 3.2, 0.4)))

# ---------------- 7: origin ----------------
def sc_roche(cr, t, st, dur, v):
    k1, k2 = s_at(st, 1), s_at(st, 2)
    title_block(cr, "THE ROCHE LIMIT", 170, t, 84, AMBER)
    cx, cy = 420, 580
    globe(cr, cx, cy, 190, 1)
    cr.new_path(); cr.arc(cx, cy, 480, -1.0, 1.0); cr.set_source_rgba(*PINK, 0.8 * ease(prog(t, 1.0, 0.5))); cr.set_line_width(5); cr.set_dash([14, 10]); cr.stroke(); cr.set_dash([])
    label(cr, "DANGER ZONE", cx + 480, 300, 30, PINK, ease(prog(t, 1.2, 0.4)))
    if t < k2:
        p = ease_io(prog(t, 2.0, max(1.5, k2 - 3.0)))
        mx = 1650 - (1650 - 800) * p; st_ = 1 + 0.6 * ease(prog(t, k1 + 1.5, 2.0))
        rock_moon(cr, mx, cy, 80, 1, seed=3, col=(0.82, 0.86, 0.92), stretch=st_)
        if t > k1:
            a = on(t, st, 1)
            arrow2(cr, mx - 60, cy - 130, mx - 60 - 170, cy - 130, CYAN, a, 10, 30)
            arrow2(cr, mx + 60, cy - 130, mx + 60 - 80, cy - 130, CYAN, a, 10, 30)
            label(cr, "STRONG PULL", mx - 140, cy - 190, 28, CYAN, a); label(cr, "WEAKER PULL", mx + 110, cy + 170, 28, SOFT, a)
            label(cr, "THE MOON IS STRETCHED", 1400, 900, 32, AMBER, ease(prog(t, k1 + 2.0, 0.4)))
    else:
        br = ease(prog(t, k2, 3.0)); rnd = random.Random(12)
        for i in range(120):
            ang = (rnd.random() - 0.5) * (0.3 + 5.6 * br) + t * 0.15
            rr = 380 + rnd.uniform(-40, 40)
            x = cx + rr * math.cos(ang); y = cy + rr * 0.35 * math.sin(ang)
            if x < cx and abs(y - cy) < 170 and math.sin(ang) < 0: continue
            ice_chunk(cr, x, y, rnd.uniform(4, 14), 1, seed=i, rot=t)
        banner(cr, "NO NEW MOON CAN FORM HERE", 1340, 900, GREEN, k2 + 2.5, t, 44, rot=0)

def sc_ideas(cr, t, st, dur, v):
    title_block(cr, "WHERE DID THEY COME FROM?", 170, t, 66, AMBER)
    cards = [(420, "A TORN-APART MOON", CYAN), (960, "A SHREDDED COMET", PINK), (1500, "LEFTOVERS FROM BIRTH", GREEN)]
    fav = on(t, st, 4)
    for i, (x, lab, col) in enumerate(cards):
        a = on(t, st, i + 1)
        if a <= 0: continue
        dim = 1 - 0.55 * fav if i > 0 else 1
        panel(cr, x - 240, 290, 480, 520, col, a * dim)
        if i == 0:
            br = prog(t, s_at(st, 1) + 1.0, 2.0); rnd = random.Random(2)
            for j in range(26):
                ang = rnd.uniform(0, 6.283); d = 60 * br * rnd.uniform(0.3, 1.2)
                ice_chunk(cr, x + d * math.cos(ang) + rnd.uniform(-40, 40) * (1 - br) * 0, 540 + d * math.sin(ang), rnd.uniform(10, 26) * (1 if br > 0 else 0), a * dim, seed=j)
            if br <= 0: rock_moon(cr, x, 540, 80, a * dim, seed=1, col=(0.85, 0.88, 0.92))
        elif i == 1:
            comet(cr, x + 60 - 80 * prog(t, s_at(st, 2), 4), 540, 40, a * dim, ang=-0.5, t=t)
        else:
            rnd = random.Random(4)
            for j in range(160):
                rr = rnd.uniform(40, 190); ang = rnd.uniform(0, 6.283) + t * 0.4 * (60 / rr)
                cr.new_path(); cr.arc(x + rr * math.cos(ang), 540 + rr * 0.35 * math.sin(ang), 3, 0, 6.283); cr.set_source_rgba(*DUSTY, 0.8 * a * dim); cr.fill()
            planet_ball(cr, x, 540, 40, GOLD, TAN, a * dim)
        text(cr, lab, x, 770, 34, col, HEAD, alpha=a * dim, spacing=2)
    if fav > 0:
        label(cr, "VERY PURE ICE", 420, 860, 32, CYAN, fav)
        banner(cr, "STILL A MYSTERY", 1230, 900, AMBER, s_at(st, 4) + 3.0, t, 44, rot=0)

# ---------------- 8: age ----------------
def sc_agedust(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "HOW OLD ARE THE RINGS?", 170, t, 80, AMBER)
    if k < 3:
        dark = 0.6 * ease(prog(t, s_at(st, 1) + 0.5, 4.0)) if k == 1 else 0
        a = ease(prog(t, 0.2, 0.5))
        cr.new_path(); rrect(cr, 260, 560, 1400, 220, 30)
        g = cairo.LinearGradient(0, 560, 0, 780); g.add_color_stop_rgba(0, 0.95 - dark * 0.5, 0.95 - dark * 0.55, 0.98 - dark * 0.6, a); g.add_color_stop_rgba(1, 0.75 - dark * 0.4, 0.8 - dark * 0.45, 0.9 - dark * 0.5, a)
        cr.set_source(g); cr.fill()
        if k >= 1:
            rnd = random.Random(1)
            for i in range(50):
                ph = (t * 0.4 + rnd.random()) % 1; x = 300 + rnd.random() * 1320
                cr.new_path(); cr.arc(x, 280 + ph * 280, 4, 0, 6.283); cr.set_source_rgba(*DUSTY, 0.9 * (1 - ph * 0.3)); cr.fill()
            label(cr, "SPACE DUST FALLS IN", 960, 300, 34, TAN, on(t, st, 1))
        if k == 0:
            label(cr, "YOUNG?", 700, 400, 44, CYAN, ease(prog(t, 1.0, 0.4))); label(cr, "OR OLD?", 1220, 400, 44, PINK, ease(prog(t, 1.8, 0.4)))
        if k == 1: label(cr, "LIKE SOOT ON FRESH SNOW", 960, 860, 34, SOFT, ease(prog(t, s_at(st, 1) + 2.0, 0.4)))
        if k == 2:
            cassini_craft(cr, 1650, 380, 0.7, on(t, st, 2), -0.3)
            label(cr, "CASSINI MEASURED THE DUST", 960, 860, 34, CYAN, on(t, st, 2))
            label(cr, "STILL BRIGHT AND CLEAN", 960, 470, 34, AMBER, ease(prog(t, s_at(st, 2) - 3.0, 0.4)) if t > s_at(st, 2) - 3 else 0)
    else:
        tt = t - st[3]; x0, w = 300, 1320
        for i, (lab, val, col, y) in enumerate((("SATURN: ABOUT 4.5 BILLION YEARS", 4.5, GOLD, 420), ("RINGS: NO MORE THAN ~400 MILLION?", 0.4, ICE, 680))):
            kk = ease(prog(tt, 0.3 + i * 1.5, 1.2))
            cr.new_path(); rrect(cr, x0, y, w, 90, 45); cr.set_source_rgba(1, 1, 1, 0.08); cr.fill()
            cr.new_path(); rrect(cr, x0, y, max(90, w * val / 4.5 * kk), 90, 45); cr.set_source_rgba(*col, 0.95); cr.fill()
            text(cr, lab, x0, y - 30, 40, col, HEAD, align="l", alpha=ease(prog(tt, 0.3 + i * 1.5, 0.4)), spacing=2)
        banner(cr, "YOUNG RINGS!", 1350, 880, AMBER, 4.0, tt, 48, rot=0)

def sc_debate(cr, t, st, dur, v):
    title_block(cr, "OR ARE THEY ANCIENT?", 170, t, 84, AMBER)
    label(cr, "2024: A NEW STUDY", 960, 280, 36, CYAN, ease(prog(t, 0.4, 0.4)))
    k1, k2 = s_at(st, 1), s_at(st, 2)
    if t < k2:
        a = ease(prog(t, 0.6, 0.5))
        ice_chunk(cr, 960, 650, 170, a, seed=21, rot=0.2)
        ph = ((t - k1) * 0.6) % 1 if t > k1 else 0
        if t > k1:
            x = 1700 - 700 * min(1, ph / 0.5); y = 300 + 280 * min(1, ph / 0.5)
            if ph < 0.5:
                cr.new_path(); cr.arc(x, y, 8, 0, 6.283); cr.set_source_rgb(*DUSTY); cr.fill()
                cr.new_path(); cr.move_to(x, y); cr.line_to(x + 80, y - 32); cr.set_source_rgba(*DUSTY, 0.5); cr.set_line_width(4); cr.stroke()
            else:
                q = (ph - 0.5) / 0.5
                glow_circle(cr, 1000, 580, 90 * (1 - q * 0.5), AMBER, 0.9 * (1 - q))
                for j in range(10):
                    ang = -math.pi / 2 + (j - 4.5) * 0.25; d = 40 + 200 * q
                    cr.new_path(); cr.arc(1000 + d * math.cos(ang), 580 + d * math.sin(ang), 6 * (1 - q), 0, 6.283); cr.set_source_rgba(1, 0.9, 0.7, 1 - q); cr.fill()
            label(cr, "FAST DUST VAPORISES ON IMPACT", 960, 900, 34, AMBER, on(t, st, 1))
    else:
        tt = t - k2; tilt = 0.2 * math.sin(tt * 1.3) * math.exp(-tt * 0.15)
        (lx, ly), (rx, ry) = balance(cr, 960, 400, tilt, ease(prog(tt, 0, 0.4)), 800)
        box(cr, "YOUNG?", lx, ly - 40, 60, 300, CYAN); box(cr, "OLD?", rx, ry - 40, 60, 260, PINK)
        banner(cr, "THE DEBATE GOES ON", 960, 900, AMBER, 1.2, tt, 48, rot=0)

# ---------------- 9: disappearing ----------------
def sc_ringrain(cr, t, st, dur, v):
    title_block(cr, "RING RAIN", 170, t, 90, AMBER)
    k2 = s_at(st, 2)
    fade = 1 - 0.7 * ease_io(prog(t, k2 + 1.0, 3.0))
    cx, cy, R = 960, 580, 190
    saturn(cr, cx, cy, R, 1, t, open_=0.22, rot=0, rings=fade)
    a = ease(prog(t, s_at(st, 1), 0.8))
    for side in (-1, 1):
        for j, rr in enumerate((1.6, 1.9, 2.2)):
            x0 = cx + side * rr * R
            for hem in (-1, 1):
                cr.new_path(); cr.move_to(x0, cy); cr.curve_to(x0, cy + hem * 180 * rr / 2, cx + side * R * 0.9, cy + hem * 220, cx + side * R * 0.45, cy + hem * R * 0.72)
                cr.set_source_rgba(*CYAN, 0.35 * a); cr.set_line_width(3); cr.stroke()
                for q in range(3):
                    ph = (t * 0.35 + q / 3 + j * 0.2 + (hem + 1) * 0.1) % 1
                    bx = (1 - ph) ** 3 * x0 + 3 * (1 - ph) ** 2 * ph * x0 + 3 * (1 - ph) * ph ** 2 * (cx + side * R * 0.9) + ph ** 3 * (cx + side * R * 0.45)
                    by = (1 - ph) ** 3 * cy + 3 * (1 - ph) ** 2 * ph * (cy + hem * 180 * rr / 2) + 3 * (1 - ph) * ph ** 2 * (cy + hem * 220) + ph ** 3 * (cy + hem * R * 0.72)
                    glow_circle(cr, bx, by, 12, ICE, a * (1 - ph * 0.5))
    label(cr, "CHARGED ICE GRAINS FALL INTO SATURN", 960, 300, 32, CYAN, a)
    if t > k2: box(cr, "GONE IN ~300 MILLION YEARS?", 960, 910, 56, 1000, AMBER, on(t, st, 2))

def sc_finale(cr, t, st, dur, v):
    k1, k2 = s_at(st, 1), s_at(st, 2)
    title_block(cr, "CASSINI'S GRAND FINALE", 170, t, 80, AMBER)
    cx, cy, R = 760, 600, 150
    saturn(cr, cx, cy, R, 1, t, open_=0.18, rot=0)
    if t < k1:
        p = ease_io(prog(t, 0.5, 4.0)); x = 1800 - 900 * p; y = 300 + 150 * p
        cassini_craft(cr, x, y, 0.45, 1, -0.6)
        label(cr, "2004: ARRIVES AT SATURN", 1450, 880, 34, CYAN, ease(prog(t, 1.0, 0.4)))
    elif t < k2:
        tt = t - k1; per = max(1.2, (k2 - k1 - 1.0) / 22 * 1.0)
        n = min(22, int(tt / per * 1) + 1)
        ang = (tt / per) * 6.283
        rx, ry = 560, 380; ox = cx + 380
        cr.new_path(); cr.save(); cr.translate(ox, cy); cr.scale(1, ry / rx); cr.arc(0, 0, rx, 0, 6.283); cr.restore(); cr.set_source_rgba(*CYAN, 0.35); cr.set_line_width(3); cr.stroke()
        x = ox + rx * math.cos(ang); y = cy + ry * math.sin(ang)
        cassini_craft(cr, x, y, 0.3, 1, ang)
        glow_circle(cr, cx - 180, cy, 30, AMBER, 0.5 + 0.5 * math.sin(t * 5))
        box(cr, f"DIVE {n} OF 22", 1500, 880, 56, 520, AMBER)
        label(cr, "BETWEEN THE PLANET AND THE RINGS", 1400, 300, 30, CYAN, on(t, st, 1))
    else:
        tt = t - k2; p = ease_io(prog(tt, 0.5, 3.0))
        x = cx + 400 - 400 * p; y = cy - 300 + 280 * p
        if p < 1: cassini_craft(cr, x, y, 0.35 * (1 - 0.6 * p), 1, 2.4)
        else: glow_circle(cr, cx, cy - 20, 120, AMBER, 0.8 * (1 - prog(tt, 3.5, 1.5)))
        box(cr, "15 SEPTEMBER 2017", 1450, 880, 56, 620, PINK, ease(prog(tt, 0.5, 0.4)))

def sc_others(cr, t, st, dur, v):
    title_block(cr, "OTHER RINGED PLANETS", 170, t, 84, AMBER)
    xs = [330, 760, 1200, 1620]
    specs = [("JUPITER", (0.9, 0.75, 0.6), (0.55, 0.38, 0.28), 120, 0.12), ("SATURN", None, None, 110, 1), ("URANUS", (0.7, 0.92, 0.95), (0.3, 0.55, 0.65), 85, 0.2), ("NEPTUNE", (0.45, 0.6, 1.0), (0.15, 0.25, 0.6), 80, 0.12)]
    for i, (name, c1, c2, r, ra) in enumerate(specs):
        a = ease(prog(t, 0.3 + i * 0.7, 0.5))
        x = xs[i]
        if name == "SATURN":
            saturn(cr, x, 560, r * a, 1, t, open_=0.3, rot=-0.2)
        else:
            rot = 1.3 if name == "URANUS" else 0
            cr.save(); cr.translate(x, 560); cr.rotate(rot); cr.scale(1, 0.25); cr.new_path(); cr.arc(0, 0, r * 1.8 * a + 0.1, 0, 6.283); cr.restore()
            cr.set_source_rgba(0.6, 0.6, 0.65, ra * a); cr.set_line_width(4); cr.stroke()
            planet_ball(cr, x, 560, r * a, c1, c2, 1, bands=6 if name == "JUPITER" else 0)
        text(cr, name, x, 800, 40, GOLD if name == "SATURN" else SOFT, HEAD, alpha=a, spacing=2)
    label(cr, "THIN, DARK AND FAINT", 1200, 880, 32, SOFT, ease(prog(t, 3.5, 0.4)) * (1 - on(t, st, 1)))
    if t > s_at(st, 1): banner(cr, "WE'RE LUCKY!", 760, 900, AMBER, s_at(st, 1) + 0.8, t, 52, rot=0)

def sc_recap(cr, t, st, dur, v):
    title_block(cr, "SATURN'S RINGS, EXPLAINED", 170, t, 74, AMBER)
    saturn(cr, 960, 570, 150, 1, t, open_=0.3, rot=-0.2)
    items = [("COUNTLESS PIECES OF ICE", ICE, -1, 420), ("ABOUT 10 M THICK", CREAM, -1, 720), ("SHAPED BY MOONS", PINK, 1, 420), ("RAINING ONTO SATURN", CYAN, 1, 720), ("ORIGIN AND AGE: A MYSTERY", AMBER, 0, 900)]
    for i, (s, col, side, y) in enumerate(items):
        t0 = s_at(st, 0) + 1.0 if i == 0 else (s_at(st, 1) + (i - 1) * 1.8 if i < 4 else s_at(st, 2) + 0.5)
        label(cr, s, 960 + side * 580, y, 32, col, ease(prog(t, t0, 0.4)))

L.SCENES.update(title=sc_title, timeline=sc_timeline, meet=sc_meet, float=sc_float, year=sc_year, galileo=sc_galileo, huygens=sc_huygens,
                division=sc_division, maxwell=sc_maxwell, speeds=sc_speeds, particles=sc_particles, mass=sc_mass, wide=sc_wide, thin=sc_thin,
                edgeon=sc_edgeon, ringmap=sc_ringmap, enceladus=sc_enceladus, phoebe=sc_phoebe, shepherd=sc_shepherd, gap=sc_gap,
                resonance=sc_resonance, propeller=sc_propeller, roche=sc_roche, ideas=sc_ideas, agedust=sc_agedust, debate=sc_debate,
                ringrain=sc_ringrain, finale=sc_finale, others=sc_others, recap=sc_recap)
