"""Long #11 (Black holes explained) scene types. Import alone after long: overrides title (icon "blackhole") and wraps
timeline (an intro line before the first item is skipped). Adds: escape, compress, darkstar, warp, schwarz, starlife, sizes,
anatomy, nosuck, spaghetti, timewarp, xray, orbits, ligo, eht, hawking, recap. Drawings live in blackhole_parts.py (+ space_parts.py)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
import cairocffi as cairo
from space_parts import star, starfield, sun, earth, astronaut, arrow2, galaxy, SUNC, SKY
from blackhole_parts import (black_hole, bare_hole, spacetime_grid, bent_ray, clock, eht_ring, collapse_star, marble,
                             stretch_body, gw_rings, binary, jets, pair, DISK, DISK_HOT, RING, VIOLET)

def s_at(st, i): return st[i] if i < len(st) else 1e9
def on(t, st, i, d=0.45): return ease(prog(t, s_at(st, i) - 0.1, d))
def label(cr, s, x, y, size, col, a):
    if a > 0: pill(cr, s, x, y, size, NAVY, col, a)
def box(cr, s, x, y, size=80, w=520, col=WHITE):
    cr.new_path(); rrect(cr, x - w / 2, y - size * 0.95, w, size * 1.35, 26); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
    text(cr, s, x, y, size, col, HEAD, spacing=3)

# ---------------- title ----------------
_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "blackhole": return _old_title(cr, t, st, dur, v)
    a = ease(prog(t, 0, 1.0))
    starfield(cr, 0, 120, 1000, 860, 50, a, t, seed=12, rmax=3)
    black_hole(cr, 480, 540, 140 * back(prog(t, 0.1, 1.0)), a, t, tilt=0.22)
    a1 = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1400, 440); cr.scale(a1, a1); text(cr, v["t"], 0, 0, 150, WHITE, HEAD, spacing=8); cr.restore()
    a2 = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1400, 540); cr.scale(a2, a2); text(cr, v["t2"], 0, 0, 54, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1400, 640, 32, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))
    for i, (s, col) in enumerate([("BENT SPACE", CYAN), ("SLOW TIME", AMBER), ("NO ESCAPE", PINK)]):
        label(cr, s, 1100 + i * 300, 790, 32, col, ease(prog(t, s_at(st, 1) + 1.0 + i * 0.8, 0.4)))

_old_tl = L.SCENES["timeline"]
def sc_timeline(cr, t, st, dur, v):
    if len(st) == len(v["items"]) + 1: st = st[1:]
    elif len(st) == len(v["items"]) - 1 and len(st) >= 3:   # intro + one line holding three items + one line each
        d = st[2] - st[1]; st = [st[1], st[1] + 0.36 * d, st[1] + 0.64 * d] + st[2:]
    return _old_tl(cr, t, st, dur, v)

# ---------------- 1 ----------------
def planet_top(cr, cx, cy, R, col=(0.1, 0.35, 0.75)):
    """Large planet with its top edge at cy."""
    earth(cr, cx, cy + R, R, 1, 0.3)

def sc_escape(cr, t, st, dur, v):
    title_block(cr, "ESCAPE SPEED", 180, t, 84, AMBER)
    k = step_of(t, st)
    if k < 2:
        R = 900; cy = 860
        earth(cr, 960, cy + R, R, 1, 0.3)
        # three balls: slow, faster, escape
        specs = [(620, 0.45, s_at(st, 0) + 0.8, SOFT), (960, 0.8, s_at(st, 1) + 0.3, AMBER), (1300, 1.0, s_at(st, 1) + 2.8, PINK)]
        for i, (x, sp, t0, col) in enumerate(specs):
            lt = t - t0
            if lt < 0: continue
            if sp < 1:
                hmax = 560 * sp * sp; T = 2.6 * sp
                ph = (lt % (T + 0.6)) / T; h = hmax * 4 * ph * (1 - ph) if ph <= 1 else 0
            else:
                h = min(900, lt * 320)
            y = cy - 14 - h
            glow_circle(cr, x, y, 30, col, 0.6); cr.new_path(); cr.arc(x, y, 14, 0, 6.283); cr.set_source_rgb(*col); cr.fill()
            if sp >= 1 and h > 100: label(cr, "11.2 KM/S: ESCAPES!", x + 230, max(300, y), 32, PINK, 1)
        label(cr, "SLOW: FALLS BACK", 620, 920, 30, SOFT, on(t, st, 0))
        label(cr, "FASTER: HIGHER", 960, 920, 30, AMBER, on(t, st, 1))
    else:
        lt = t - s_at(st, 2)
        black_hole(cr, 960, 560, 120, ease(prog(lt, 0, 0.6)), t, tilt=0.22)
        for i in range(5):
            ang = -math.pi / 2 + (i - 2) * 0.5; p = ((lt * 0.4 + i * 0.2) % 1.2)
            d = 150 + 260 * (p if p < 0.6 else 1.2 - p)
            x, y = 960 + d * math.cos(ang), 560 + d * math.sin(ang)
            glow_circle(cr, x, y, 22, (1, 1, 0.8), 0.8)
        box(cr, "ESCAPE SPEED  >  LIGHT SPEED", 960, 900, 56, 1060, AMBER)

def sc_compress(cr, t, st, dur, v):
    title_block(cr, "SQUEEZE IT SMALL", 180, t, 84, AMBER)
    k = step_of(t, st)
    if k < 2:
        p = ease_io(prog(t, s_at(st, 1) + 0.5, 3.0)); r = 260 * (1 - p) + 14 * p
        earth(cr, 700, 560, r, 1, t * 0.3)
        if 0 < p < 1:
            for j in range(8):
                ang = j * math.pi / 4; arrow2(cr, 700 + (r + 140) * math.cos(ang), 560 + (r + 140) * math.sin(ang), 700 + (r + 30) * math.cos(ang), 560 + (r + 30) * math.sin(ang), PINK, 1, 6, 22)
        if p >= 1:
            q = prog(t, s_at(st, 1) + 3.6, 0.8); black_hole(cr, 700, 560, 40 * back(q), ease(q), t, tilt=0.22)
        label(cr, "EARTH", 700, 880, 36, CYAN, ease(prog(t, 0.4, 0.4)))
        marble(cr, 1300, 560, 60, on(t, st, 1)); label(cr, "A MARBLE: UNDER 2 CM", 1300, 680, 34, SOFT, on(t, st, 1))
    else:
        lt = t - s_at(st, 2)
        p = ease_io(prog(lt, 1.0, 3.0)); r = 330 * (1 - p) + 10 * p
        sun(cr, 700, 560, r, 1, t, rays=p < 0.5)
        if p >= 1:
            q = prog(lt, 4.2, 0.6); black_hole(cr, 700, 560, 36 * back(q), ease(q), t, tilt=0.22)
        label(cr, "THE SUN: 1,400,000 KM", 1350, 440, 36, SUNC, ease(prog(lt, 0.3, 0.4)))
        label(cr, "AS A BLACK HOLE: ABOUT 6 KM", 1350, 620, 36, PINK, ease(prog(lt, 3.0, 0.4)))

def sc_darkstar(cr, t, st, dur, v):
    k = step_of(t, st)
    if k < 2:
        bust(cr, 400, 520, 190 * back(prog(t, 0, 0.6)), 1.0)
        label(cr, "JOHN MICHELL, 1783", 400, 800, 36, CYAN, ease(prog(t, 0.6, 0.4)))
        title_block(cr, "DARK STARS", 200, t, 84, AMBER)
        cx, cy = 1250, 600
        sun(cr, cx, cy + 120, 150, 1, t, rays=False)
        cr.new_path(); cr.arc(cx, cy + 120, 150, 0, 6.283); cr.set_source_rgba(0.05, 0.03, 0.1, 0.8 * on(t, st, 1)); cr.fill()
        if t > s_at(st, 1):
            lt = t - s_at(st, 1)
            for j in range(5):
                ang = -math.pi / 2 + (j - 2) * 0.45; ph = (lt * 0.45 + j * 0.2) % 1
                d = 170 + 220 * 4 * ph * (1 - ph)
                glow_circle(cr, cx + d * math.cos(ang), cy + 120 + d * math.sin(ang), 20, (1, 1, 0.8), 0.85)
            label(cr, "LIGHT FALLS BACK", cx, 900, 36, PINK, ease(prog(lt, 1.0, 0.4)))
    else:
        title_block(cr, "A CURIOSITY", 200, t, 84, AMBER)
        bust(cr, 960, 520, 190 * back(prog(t - s_at(st, 2), 0, 0.6)), 1.0, AMBER)
        label(cr, "PIERRE-SIMON LAPLACE, 1796", 960, 800, 36, AMBER, on(t, st, 2))

def sc_warp(cr, t, st, dur, v):
    title_block(cr, "MASS BENDS SPACETIME", 170, t, 80, AMBER)
    d = 230 * ease_io(prog(t, s_at(st, 1), 2.5))
    proj = spacetime_grid(cr, 960, 580, 1400, 560, d, ease(prog(t, 0.2, 0.6)), width=0.28)
    px, py = proj(0, 0)
    if d > 1:
        g = cairo.RadialGradient(px - 25, py - 95, 10, px, py - 70, 80); g.add_color_stop_rgb(0, 1, 0.95, 0.7); g.add_color_stop_rgb(1, 1, 0.6, 0.15)
        cr.new_path(); cr.arc(px, py - 70, 75, 0, 6.283); cr.set_source(g); cr.fill()
    k2 = on(t, st, 2)
    if k2 > 0:   # a small ball rolling around the dip + light bending
        ang = t * 1.3; ux, vz = 0.42 * math.cos(ang), 0.42 * math.sin(ang)
        bx, by = proj(ux, vz); cr.new_path(); cr.arc(bx, by - 18, 18, 0, 6.283); cr.set_source_rgba(*CYAN, k2); cr.fill()
        bent_ray(cr, 250, 330, 1670, 330, 960, 640, (1, 1, 0.8), k2, t, 5)
        label(cr, "LIGHT FOLLOWS THE CURVE", 1500, 260, 32, SUNC, k2)
    label(cr, "ALBERT EINSTEIN, 1915", 960, 920, 34, CYAN, ease(prog(t, 0.6, 0.4)))

def sc_schwarz(cr, t, st, dur, v):
    title_block(cr, "THE SCHWARZSCHILD RADIUS", 170, t, 80, AMBER)
    bust(cr, 380, 520, 170 * back(prog(t, 0, 0.6)), 1.0, PINK)
    label(cr, "KARL SCHWARZSCHILD, 1916", 380, 780, 32, PINK, ease(prog(t, 0.5, 0.4)))
    cx, cy, R = 1250, 560, 210
    k1 = on(t, st, 1)
    glow_circle(cr, cx, cy, R * 1.6, CYAN, 0.12 * k1)
    cr.new_path(); cr.arc(cx, cy, R * ease(prog(t, s_at(st, 1), 0.8)), 0, 6.283); cr.set_source_rgba(*CYAN, 0.9 * k1); cr.set_line_width(5)
    cr.set_dash([16, 12], -t * 30); cr.stroke(); cr.set_dash([])
    cr.new_path(); cr.arc(cx, cy, 10, 0, 6.283); cr.set_source_rgba(1, 1, 1, ease(prog(t, 0.6, 0.4))); cr.fill()
    label(cr, "A POINT OF MASS", cx, cy + 50, 28, SOFT, ease(prog(t, 0.8, 0.4)))
    if k1 > 0:
        arrow2(cr, cx, cy, cx + R - 6, cy - 0.01, AMBER, k1, 5, 20)
        label(cr, "NO RETURN INSIDE THIS", cx, cy + R + 70, 34, CYAN, k1)

def sc_starlife(cr, t, st, dur, v):
    title_block(cr, "THE DEATH OF A GIANT STAR", 170, t, 80, AMBER)
    k = step_of(t, st)
    cx, cy = 960, 560
    if k <= 2:
        r = 230
        collapse_star(cr, cx, cy, r, 0.0 if k < 2 else 0.3 * ease(prog(t, s_at(st, 2) + 1, 3)), 1, t)
        if k >= 1:
            a = on(t, st, 1)
            for j in range(8):
                ang = j * math.pi / 4 + 0.2
                arrow2(cr, cx + (r + 150) * math.cos(ang), cy + (r + 150) * math.sin(ang), cx + (r + 30) * math.cos(ang), cy + (r + 30) * math.sin(ang), PINK, a, 7, 24)
                arrow2(cr, cx + 70 * math.cos(ang + 0.4), cy + 70 * math.sin(ang + 0.4), cx + 190 * math.cos(ang + 0.4), cy + 190 * math.sin(ang + 0.4), AMBER, a * (1 if k < 2 else 1 - prog(t, s_at(st, 2), 2)), 6, 20)
            label(cr, "GRAVITY: IN", 380, 450, 36, PINK, a); label(cr, "FUSION: OUT", 1540, 450, 36, AMBER, a)
        if k == 2: label(cr, "20 TIMES THE SUN OR MORE", 960, 900, 34, CYAN, on(t, st, 2))
    else:
        lt = t - s_at(st, 3)
        p = 0.45 + 0.55 * clamp(lt / 6.0)
        collapse_star(cr, cx, cy, 230, p, 1, t)
        label(cr, "SUPERNOVA!", 960, 880, 40, PINK, ease(prog(lt, 0.5, 0.4)))
        if k >= 4: label(cr, "A BLACK HOLE IS BORN", 960, 300, 40, CYAN, on(t, st, 4))

def sc_sizes(cr, t, st, dur, v):
    title_block(cr, "SMALL AND SUPERMASSIVE", 170, t, 80, AMBER)
    k = step_of(t, st)
    a0 = ease(prog(t, 0.3, 0.5))
    black_hole(cr, 480, 520, 60 * back(prog(t, 0.2, 0.6)), a0, t, tilt=0.24)
    label(cr, "STELLAR", 480, 720, 40, CYAN, a0)
    label(cr, "A FEW TO DOZENS OF SUNS", 480, 800, 30, SOFT, a0)
    if k >= 1:
        b = on(t, st, 1)
        rnd = random.Random(2)
        for j in range(40):
            x, y = 120 + rnd.random() * 720, 280 + rnd.random() * 340
            bare_hole(cr, x, y, 6, b * 0.9)
        label(cr, "~100 MILLION IN THE MILKY WAY", 480, 880, 30, AMBER, b)
    if k >= 2:
        c = on(t, st, 2)
        galaxy(cr, 1400, 540, 430, c * 0.8, t * 0.05, seed=4)
        black_hole(cr, 1400, 540, 120 * back(prog(t, s_at(st, 2), 0.8)), c, t, tilt=0.22)
        label(cr, "SUPERMASSIVE", 1400, 760, 40, PINK, c)
        label(cr, "MILLIONS TO BILLIONS OF SUNS", 1400, 840, 30, SOFT, c)
    if k >= 3: label(cr, "AT THE HEART OF GALAXIES", 1400, 300, 32, CYAN, on(t, st, 3))

def sc_anatomy(cr, t, st, dur, v):
    title_block(cr, "INSIDE A BLACK HOLE", 170, t, 80, AMBER)
    k = step_of(t, st)
    cx, cy, R = 820, 560, 130
    hl = [None, "disc", "photon", "horizon", "sing", "sing"][min(k, 5)]
    black_hole(cr, cx, cy, R, 1, t, tilt=0.2, disk=k >= 1)
    if hl == "photon" or k >= 2:
        a = on(t, st, 2)
        cr.new_path(); cr.arc(cx, cy, R * 1.5, 0, 6.283); cr.set_source_rgba(*SUNC, a * (1 if hl == "photon" else 0.5)); cr.set_line_width(4); cr.set_dash([10, 8], -t * 30); cr.stroke(); cr.set_dash([])
        ang = t * 2.0; glow_circle(cr, cx + R * 1.5 * math.cos(ang), cy + R * 1.5 * math.sin(ang), 20, (1, 1, 0.8), a)
    if k >= 3:
        a = on(t, st, 3)
        cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(*CYAN, a * (1 if hl == "horizon" else 0.6)); cr.set_line_width(6); cr.stroke()
    if k >= 4:
        a = on(t, st, 4); glow_circle(cr, cx, cy, 30, (1, 1, 1), a); cr.new_path(); cr.arc(cx, cy, 5, 0, 6.283); cr.set_source_rgba(1, 1, 1, a); cr.fill()
    items = [("ACCRETION DISC", DISK, 1, (cx + R * 3.3, cy + 40)), ("PHOTON SPHERE", SUNC, 2, (cx + R * 1.5 * 0.7, cy - R * 1.5 * 0.7)),
             ("EVENT HORIZON", CYAN, 3, (cx + R * 0.7, cy + R * 0.7)), ("SINGULARITY", WHITE, 4, (cx, cy))]
    for i, (s, col, idx, (px, py)) in enumerate(items):
        a = on(t, st, idx)
        if a <= 0: continue
        lx, ly = 1560, 330 + i * 140
        cr.new_path(); cr.move_to(px, py); cr.line_to(lx - 190, ly); cr.set_source_rgba(*col, 0.7 * a); cr.set_line_width(3); cr.stroke()
        label(cr, s, lx, ly, 34, col, a)
    if k >= 5: label(cr, "OUR THEORIES BREAK DOWN HERE", 820, 900, 32, PINK, on(t, st, 5))

def sc_nosuck(cr, t, st, dur, v):
    title_block(cr, "NOT A COSMIC VACUUM CLEANER", 170, t, 76, AMBER)
    k = step_of(t, st)
    cx, cy, R = 960, 570, 300
    swap = ease(prog(t, s_at(st, 1) + 1.5, 1.2))
    cr.new_path(); cr.save(); cr.translate(cx, cy); cr.scale(1, 0.5); cr.arc(0, 0, R, 0, 6.283); cr.restore(); cr.set_source_rgba(*SOFT, 0.4); cr.set_line_width(3); cr.set_dash([12, 10]); cr.stroke(); cr.set_dash([])
    if swap < 1: sun(cr, cx, cy, 90 * (1 - swap), 1 - swap, t)
    if swap > 0: bare_hole(cr, cx, cy, 22 * swap, swap)
    ang = t * 0.5
    ex, ey = cx + R * math.cos(ang), cy + R * 0.5 * math.sin(ang)
    earth(cr, ex, ey, 55, 1, t * 0.4, atmo=1 - 0.6 * swap)
    if swap > 0: cr.new_path(); cr.arc(ex, ey, 56, 0, 6.283); cr.set_source_rgba(0.01, 0.02, 0.06, 0.6 * swap); cr.fill()
    if k == 0: banner(cr, "MYTH!", 1600, 330, PINK, 1.0, t, 56)
    if k >= 1:
        label(cr, "SAME MASS  \u2192  SAME ORBIT", 960, 880, 36, CYAN, on(t, st, 1))
    if k >= 1 and swap > 0.5: label(cr, "JUST DARK AND COLD", 1500, 330, 32, SOFT, swap)
    if k >= 2: label(cr, "ONLY EXTREME UP CLOSE", 420, 330, 32, AMBER, on(t, st, 2))

def sc_spaghetti(cr, t, st, dur, v):
    title_block(cr, "FALLING IN", 170, t, 84, AMBER)
    k = step_of(t, st)
    if k < 3:
        black_hole(cr, 1450, 560, 90, 1, t, tilt=0.22)
        p = ease_io(prog(t, s_at(st, 1), max(1, s_at(st, 3) - s_at(st, 1) - 1))) if k >= 1 else 0
        x = 560 + 420 * p
        cr.save(); cr.translate(x, 560); cr.rotate(-math.pi / 2); stretch_body(cr, 0, 0, 0.7, 1 - 0.5 * p * (k >= 2), 1 + 1.0 * p * (k >= 2), 1, t); cr.restore()
        if k >= 1:
            a = on(t, st, 1)
            arrow2(cr, x + 150, 760, x + 150 + 160 * (1 + p), 760, PINK, a, 9, 28); label(cr, "FEET: STRONG PULL", x + 200, 840, 30, PINK, a)
            arrow2(cr, x - 150, 360, x - 90, 360, CYAN, a, 6, 20); label(cr, "HEAD: WEAKER", x - 150, 300, 30, CYAN, a)
        if k >= 2: banner(cr, "SPAGHETTIFICATION", 1200, 330, PINK, s_at(st, 2) + 3.0, t, 46, rot=0)
    else:
        lt = t - s_at(st, 3)
        black_hole(cr, 1050, 560, 260, 1, t * 0.5, tilt=0.2)
        stretch_body(cr, 600, 560, 0.6, 1, 1, 1, t)
        label(cr, "GIANT BLACK HOLES: GENTLER", 600, 860, 34, CYAN, ease(prog(lt, 0.5, 0.4)))

def sc_timewarp(cr, t, st, dur, v):
    title_block(cr, "TIME SLOWS DOWN", 170, t, 84, AMBER)
    k = step_of(t, st)
    black_hole(cr, 1400, 580, 120, 1, t, tilt=0.22)
    # far-away friend
    astronaut(cr, 300, 600, 0.6, 1, t); label(cr, "YOUR FRIEND", 300, 830, 30, CYAN, ease(prog(t, 0.4, 0.4)))
    clock(cr, 300, 330, 80, t * 0.5, ease(prog(t, 0.6, 0.4)))
    if k >= 1:
        lt = t - s_at(st, 1)
        p = 1 - math.exp(-lt / 6.0)
        x = 760 + 420 * p
        rate = 0.5 * (1 - p) + 0.02
        fade = 1 - 0.75 * on(t, st, 2) * p
        clock(cr, x, 330, 70, 0.5 * (6 * (1 - math.exp(-lt / 6))), 1, col=AMBER)
        cr.save(); cr.push_group()
        astronaut(cr, x, 600, 0.45, 1, t * rate)
        cr.pop_group_to_source(); cr.paint_with_alpha(fade); cr.restore()
        if k >= 2:
            g = on(t, st, 2) * p; cr.new_path(); cr.arc(x, 580, 120, 0, 6.283); cr.set_source_rgba(0.9, 0.15, 0.1, 0.35 * g); cr.fill()
            label(cr, "REDDER, DIMMER, FROZEN", x, 830, 30, PINK, on(t, st, 2))
        else: label(cr, "CLOCK SLOWS", x, 830, 30, AMBER, on(t, st, 1))
    if k == 3: label(cr, "FOR YOU: TIME FEELS NORMAL", 960, 900, 34, CYAN, on(t, st, 3))
    if k >= 4:
        a = on(t, st, 4)
        cr.new_path(); rrect(cr, 560, 850, 800, 100, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.92 * a); cr.fill()
        text(cr, "SAT-NAV SATELLITES CORRECT FOR IT", 960, 914, 38, WHITE, alpha=a)

def sc_xray(cr, t, st, dur, v):
    title_block(cr, "CYGNUS X-1", 170, t, 84, AMBER)
    k = step_of(t, st)
    cx, cy = 960, 570
    if k <= 1:
        starfield(cr, 200, 250, 1520, 600, 60, 1, t, seed=21, rmax=3)
        if k == 1:
            a = on(t, st, 1)
            for i in range(4): 
                ph = (t * 0.7 + i / 4) % 1
                cr.new_path(); cr.arc(cx, cy, 30 + ph * 250, 0, 6.283); cr.set_source_rgba(*VIOLET, a * (1 - ph)); cr.set_line_width(5); cr.stroke()
            glow_circle(cr, cx, cy, 60, VIOLET, a); label(cr, "X-RAYS!  1964", cx, 880, 38, VIOLET, a)
    else:
        ang = t * 0.6; bx, by = cx + 170 * math.cos(ang), cy + 60 * math.sin(ang)
        sx, sy = cx - 260 * math.cos(ang), cy - 90 * math.sin(ang)
        # gas stream from star to disc
        f = on(t, st, 3)
        if f > 0:
            for j in range(14):
                q = (t * 0.6 + j / 14) % 1
                mx, my = sx + (bx - sx) * q, sy + (by - sy) * q - 60 * math.sin(math.pi * q)
                glow_circle(cr, mx, my, 16, DISK, 0.7 * f)
        order = [(sy, "star"), (by, "bh")]
        for _, w in sorted(order):
            if w == "star":
                glow_circle(cr, sx, sy, 200, (0.6, 0.75, 1), 0.5); cr.new_path(); cr.arc(sx, sy, 120, 0, 6.283); cr.set_source_rgb(0.7, 0.82, 1); cr.fill()
            else:
                black_hole(cr, bx, by, 34, 1, t * 2, tilt=0.3, glow=0.4 + 0.6 * f)
        label(cr, "GIANT BLUE STAR", sx, sy - 170, 30, SKY, on(t, st, 2))
        if k >= 2: label(cr, "AN INVISIBLE PARTNER", bx + 40, by + 140, 30, PINK, on(t, st, 2, 0.6) * ease(prog(t, s_at(st, 2) + 3.5, 0.5)))
        if k >= 3: label(cr, "ABOUT 21 SUNS", 1600, 330, 34, AMBER, ease(prog(t, s_at(st, 3) + 4.0, 0.4)))

def sc_orbits(cr, t, st, dur, v):
    title_block(cr, "STARS AROUND AN INVISIBLE GIANT", 170, t, 76, AMBER)
    k = step_of(t, st)
    cx, cy = 900, 580
    orbs = [(300, 0.55, 0.6, 0.0, 0.88), (220, 0.8, 1.3, 1.0, 0.7), (360, 0.45, -0.5, 2.0, 0.6), (260, 0.65, 2.2, 3.0, 0.8)]
    for i, (a_, ecc, rot, ph, sp) in enumerate(orbs):
        cr.save(); cr.translate(cx, cy); cr.rotate(rot)
        b_ = a_ * math.sqrt(1 - ecc * ecc); c_ = a_ * ecc
        cr.new_path(); cr.save(); cr.translate(-c_, 0); cr.scale(a_, b_); cr.arc(0, 0, 1, 0, 6.283); cr.restore()
        cr.set_source_rgba(*(AMBER if i == 0 and k >= 2 else SOFT), 0.35 if not (i == 0 and k >= 2) else 0.8); cr.set_line_width(2.5); cr.stroke()
        # Kepler-ish motion: faster near the focus
        M = t * sp * 0.6 + ph; E = M
        for _ in range(5): E = M + ecc * math.sin(E)
        px = a_ * (math.cos(E)) - c_; py = b_ * math.sin(E)
        cr.restore()
        x = cx + px * math.cos(rot) - py * math.sin(rot); y = cy + px * math.sin(rot) + py * math.cos(rot)
        star(cr, x, y, 7 if i else 9, (1, 0.9, 0.7) if i else (0.8, 0.9, 1), 1, t)
        if i == 0 and k >= 2: label(cr, "S2: 16 YEARS", x, y - 50, 26, AMBER, on(t, st, 2))
    q = on(t, st, 2)
    if k >= 2: black_hole(cr, cx, cy, 30 * q, q, t, tilt=0.25, glow=0.5)
    else: cr.new_path(); cr.arc(cx, cy, 8, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.3); cr.fill()
    if k >= 1:
        label(cr, "REINHARD GENZEL", 1560, 330, 30, CYAN, on(t, st, 1)); label(cr, "ANDREA GHEZ", 1560, 410, 30, PINK, on(t, st, 1))
    if k >= 3:
        label(cr, "SAGITTARIUS A*", 1560, 540, 36, AMBER, on(t, st, 3)); label(cr, "4 MILLION SUNS", 1560, 610, 30, SOFT, on(t, st, 3))
        label(cr, "27,000 LIGHT-YEARS", 1560, 680, 30, SOFT, on(t, st, 3))
    if k >= 4: label(cr, "NOBEL PRIZE 2020", 1560, 800, 34, GREEN, on(t, st, 4))
    if k >= 5:
        a = on(t, st, 5); cr.new_path(); rrect(cr, 440, 820, 920, 110, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.92 * a); cr.fill()
        text(cr, "CLOSEST KNOWN: GAIA BH1, ~1,600 LIGHT-YEARS", 900, 890, 34, WHITE, alpha=a)

def sc_ligo(cr, t, st, dur, v):
    title_block(cr, "RIPPLES IN SPACETIME", 170, t, 80, AMBER)
    k = step_of(t, st)
    cx, cy = 820, 560
    merge = s_at(st, 3) + 0.5
    if t < merge:
        sep = 300 * (1 - 0.85 * ease_io(prog(t, s_at(st, 2), max(0.5, merge - s_at(st, 2)))))
        speed = 1.0 + 6.0 * (1 - sep / 300)
        binary(cr, cx, cy, sep, 50, 44, t * speed * 1.4, 1, t)
        gw_rings(cr, cx, cy, t * (1 + speed * 0.2), 0.4 + 0.6 * (1 - sep / 300), n=6, spacing=80)
        if k >= 2: label(cr, "36 SUNS + 29 SUNS", cx, 900, 34, CYAN, on(t, st, 2))
    else:
        lt = t - merge
        glow_circle(cr, cx, cy, 300 * (1 - prog(lt, 0, 1.0)) + 80, (0.8, 0.7, 1), 1 - prog(lt, 0, 1.0))
        bare_hole(cr, cx, cy, 70, 1)
        gw_rings(cr, cx, cy, t * 1.5, 1, n=7, spacing=95)
        label(cr, "62 SUNS", cx, cy + 140, 34, CYAN, ease(prog(lt, 0.3, 0.4)))
        label(cr, "3 SUNS OF ENERGY: AS WAVES", cx, 900, 34, VIOLET, ease(prog(lt, 0.6, 0.4)))
    # LIGO L-shaped detector
    if k >= 1:
        a = on(t, st, 1); dx, dy = 1500, 620
        strain = 12 * math.sin(t * 8) * (1 if k >= 4 else 0.3)
        cr.new_path(); cr.move_to(dx, dy); cr.line_to(dx + 300 + strain, dy); cr.move_to(dx, dy); cr.line_to(dx, dy - 300 - strain)
        cr.set_source_rgba(*SOFT, a); cr.set_line_width(14); cr.stroke()
        cr.new_path(); rrect(cr, dx - 30, dy - 30, 60, 60, 10); cr.set_source_rgba(*CYAN, a); cr.fill()
        label(cr, "LIGO, 2015", dx + 110, dy + 80, 32, CYAN, a)
        if k >= 4: label(cr, "< 1/1000 OF A PROTON", dx + 110, dy + 160, 28, PINK, on(t, st, 4))
    if k >= 5: banner(cr, "NOBEL PRIZE 2017", 1580, 290, GREEN, s_at(st, 5) + 0.2, t, 44, rot=0)

def sc_eht(cr, t, st, dur, v):
    title_block(cr, "A TELESCOPE AS BIG AS EARTH", 170, t, 80, AMBER)
    k = step_of(t, st)
    if k <= 1:
        R = 300; cx, cy = 960, 600
        earth(cr, cx, cy, R, 1, t * 0.15)
        dishes = [(-0.7, -0.35), (-0.2, -0.75), (0.45, -0.6), (0.8, 0.1), (0.1, 0.85), (-0.55, 0.5)]
        for i, (ox, oy) in enumerate(dishes):
            a = ease(prog(t, 0.5 + i * 0.3, 0.4)); x, y = cx + ox * R, cy + oy * R
            cr.new_path(); cr.arc(x, y, 14, 0, 6.283); cr.set_source_rgba(1, 1, 1, a); cr.fill()
            if k >= 1:
                for j in range(i + 1, len(dishes)):
                    x2, y2 = cx + dishes[j][0] * R, cy + dishes[j][1] * R
                    cr.new_path(); cr.move_to(x, y); cr.line_to(x2, y2); cr.set_source_rgba(*CYAN, 0.45 * on(t, st, 1)); cr.set_line_width(2); cr.stroke()
        if k >= 1: label(cr, "EVENT HORIZON TELESCOPE", 960, 960 - 40, 34, CYAN, on(t, st, 1))
    else:
        lt = t - s_at(st, 2)
        two = k >= 4
        for i, (x, name, yr, ba) in enumerate([(620, "M87*", "2019", math.pi / 2), (1300, "SAGITTARIUS A*", "2022", math.pi * 0.2)]):
            if i == 1 and not two: continue
            a = ease(prog(t, s_at(st, 4 if i else 2), 0.8))
            cr.new_path(); rrect(cr, x - 260, 290, 520, 520, 24); cr.set_source_rgba(1, 1, 1, 0.9 * a); cr.fill()
            cr.save(); cr.new_path(); rrect(cr, x - 240, 310, 480, 480, 16); cr.clip(); cr.set_source_rgba(0.05, 0.01, 0, a); cr.paint()
            eht_ring(cr, x, 550, 125, a, t, bright_angle=ba); cr.restore()
            label(cr, f"{name}  ({yr})", x, 870, 34, AMBER if i == 0 else CYAN, a)
        if k == 3:
            label(cr, "6.5 BILLION SUNS", 1350, 420, 36, AMBER, on(t, st, 3)); label(cr, "55 MILLION LIGHT-YEARS", 1350, 520, 32, SOFT, on(t, st, 3))
            label(cr, "DARK SHADOW + GLOWING RING", 1350, 640, 32, CYAN, ease(prog(t, s_at(st, 3) + 4, 0.4)))
        if k >= 5: banner(cr, "SO SIMILAR!", 960, 248, PINK, s_at(st, 5) + 1.0, t, 36, rot=0)

def sc_hawking(cr, t, st, dur, v):
    title_block(cr, "HAWKING RADIATION", 170, t, 80, AMBER)
    k = step_of(t, st)
    cx, cy = 820, 570
    shrink = 1 - 0.55 * ease_io(prog(t, s_at(st, 2), 6.0)) if k >= 2 else 1
    R = 170 * shrink
    glow_circle(cr, cx, cy, R * 2.2, (0.7, 0.8, 1.0), 0.25 * (on(t, st, 1) if k >= 1 else 0))
    bare_hole(cr, cx, cy, R, 1)
    if k >= 1:
        a = on(t, st, 1)
        for j in range(6):
            ang = j * math.pi / 3 + 0.4; ph = (t * 0.45 + j / 6) % 1
            px, py = cx + (R + 25) * math.cos(ang), cy + (R + 25) * math.sin(ang)
            # one falls in, one flies out
            out = R + 25 + 260 * ph; inn = R + 25 - 30 * ph
            glow_circle(cr, cx + out * math.cos(ang), cy + out * math.sin(ang), 14, CYAN, a * (1 - ph))
            glow_circle(cr, cx + inn * math.cos(ang), cy + inn * math.sin(ang), 12, PINK, a * (1 - ph) * (1 - ph))
        label(cr, "STEPHEN HAWKING, 1974", 1530, 330, 32, CYAN, ease(prog(t, 0.6, 0.4)))
        label(cr, "A FAINT GLOW", 1530, 420, 32, SOFT, a)
    if k >= 2: label(cr, "SLOWLY EVAPORATES", 1530, 520, 32, PINK, on(t, st, 2))
    if k >= 3: label(cr, "LONGER THAN 13.8 BILLION YEARS", 1530, 620, 30, AMBER, on(t, st, 3))
    if k >= 4: label(cr, "NEVER DETECTED (YET)", 1530, 720, 30, SOFT, on(t, st, 4))
    if k >= 5:
        a = on(t, st, 5); cr.new_path(); rrect(cr, 1200, 790, 660, 110, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.92 * a); cr.fill()
        text(cr, "WHERE DOES THE INFORMATION GO?", 1530, 860, 32, WHITE, alpha=a)

def sc_recap(cr, t, st, dur, v):
    title_block(cr, "WHERE SPACE AND TIME BREAK", 170, t, 76, AMBER)
    black_hole(cr, 960, 560, 120, 1, t, tilt=0.22)
    items = [("BENDS LIGHT", CYAN, -1), ("SLOWS TIME", AMBER, -1), ("RIPS APART STARS", PINK, -1), ("SHAKES SPACETIME", VIOLET, 1), ("SHAPES GALAXIES", GREEN, 1)]
    for i, (s, col, side) in enumerate(items):
        a = ease(prog(t, s_at(st, 1) + i * 1.1, 0.4))
        x = 960 + side * 620; y = 360 + (i if side < 0 else i - 3) * 140 + (0 if side < 0 else 70)
        label(cr, s, x, y, 36, col, a)

L.SCENES.update(title=sc_title, timeline=sc_timeline, escape=sc_escape, compress=sc_compress, darkstar=sc_darkstar, warp=sc_warp,
                schwarz=sc_schwarz, starlife=sc_starlife, sizes=sc_sizes, anatomy=sc_anatomy, nosuck=sc_nosuck, spaghetti=sc_spaghetti,
                timewarp=sc_timewarp, xray=sc_xray, orbits=sc_orbits, ligo=sc_ligo, eht=sc_eht, hawking=sc_hawking, recap=sc_recap)
