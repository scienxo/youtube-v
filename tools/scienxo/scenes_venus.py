"""Long #10 (Venus: the strangest planet next door) scene types. Import alone after long: overrides title (icon "venus")
and wraps timeline (an intro line before the first item is skipped). Adds: twins, closest, spin, dayyear, retro, sunpath,
whyspin, air, clouds, superrotation, hotter, greenhouse, pressure, runaway, deuterium, carbon, lander, volcanoes, craters,
vent, cloudlife, phosphine, phases, transit, recap. Drawings live in venus_parts.py (+ space_parts.py, sun_parts.py)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
import cairocffi as cairo
from space_parts import star, starfield, sun, earth, arrow2, photon_ray, wave, SUNC, SKY
from sun_parts import thermometer, sun_disc
from venus_parts import (venus, venus_radar, mercury, phase, spin_arrow, landscape, lander, orbiter, volcano, gauge, co2,
                         droplet, h_atom, submarine, crater, VEN, VEN_D, VEN_L, LAVA, ACID, OXY)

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
    if v.get("icon") != "venus": return _old_title(cr, t, st, dur, v)
    a = ease(prog(t, 0, 1.0))
    starfield(cr, 0, 120, 1000, 860, 50, a, t, seed=12, rmax=3)
    sun(cr, -60, 200, 120, a, t)
    venus(cr, 500, 560, 300 * back(prog(t, 0.1, 1.0)), a, t, night=0.5, lit_from=(-0.9, -0.5))
    a1 = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1400, 440); cr.scale(a1, a1); text(cr, v["t"], 0, 0, 170, WHITE, HEAD, spacing=10); cr.restore()
    a2 = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1400, 540); cr.scale(a2, a2); text(cr, v["t2"], 0, 0, 52, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1400, 640, 32, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))
    for i, (s, col) in enumerate([("SLOW SPIN", CYAN), ("ACID CLOUDS", ACID), ("460°C", LAVA), ("VOLCANOES", PINK)]):
        label(cr, s, 1010 + i * 255, 790, 30, col, ease(prog(t, s_at(st, 2) + 1.5 + i * 0.7, 0.4)))

_old_tl = L.SCENES["timeline"]
def sc_timeline(cr, t, st, dur, v):
    if len(st) == len(v["items"]) + 1: st = st[1:]
    return _old_tl(cr, t, st, dur, v)

# ---------------- 1: twin ----------------
def sc_twins(cr, t, st, dur, v):
    title_block(cr, "EARTH'S TWIN?", 190, t, 84, AMBER)
    r = 230
    earth(cr, 620, 560, r * ease(prog(t, 0.2, 0.6)), 1, t * 0.4)
    venus(cr, 1300, 560, r * 0.95 * ease(prog(t, 0.5, 0.6)), 1, t)
    label(cr, "EARTH", 620, 850, 40, CYAN, ease(prog(t, 0.6, 0.4))); label(cr, "VENUS", 1300, 850, 40, AMBER, ease(prog(t, 0.9, 0.4)))
    k1 = on(t, st, 1)
    if k1 > 0:
        for x, lab in ((620, "12,742 KM"), (1300, "12,104 KM")):
            arrow2(cr, x - 10, 290, x - 220, 290, WHITE, k1, 5, 18); arrow2(cr, x + 10, 290, x + 220, 290, WHITE, k1, 5, 18)
            label(cr, lab, x, 290, 32, SOFT, k1)
        banner(cr, "ALMOST THE SAME SIZE", 960, 560, PINK, s_at(st, 1) + 2.0, t, 46, rot=0)
    k2 = on(t, st, 2)
    if k2 > 0:
        cr.new_path(); rrect(cr, 760, 380, 400, 120, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.9 * k2); cr.fill()
        text(cr, "GRAVITY: 0.9 OF EARTH'S", 960, 455, 34, WHITE, alpha=k2)

def sc_closest(cr, t, st, dur, v):
    title_block(cr, "OUR CLOSEST PLANETARY VISITOR", 190, t, 72, AMBER)
    sun(cr, 230, 560, 80, 1, t)
    for f, name, col, ang in ((0.45, "VENUS", VEN, 0.0), (0.7, "EARTH", SKY, 0.0), (1.1, "MARS", (0.9, 0.4, 0.3), 0.6)):
        r = f * 1200
        cr.new_path(); cr.arc(230, 560, r, -0.45, 0.45); cr.set_source_rgba(*SOFT, 0.35); cr.set_line_width(3); cr.stroke()
    vx, ex = 230 + 0.45 * 1200, 230 + 0.7 * 1200
    venus(cr, vx, 560, 50, 1, t); earth(cr, ex, 560, 54, 1, t * 0.4)
    cr.new_path(); cr.arc(230 + 1.1 * 1200 * math.cos(0.3), 560 + 1.1 * 1200 * math.sin(0.3), 32, 0, 6.283); cr.set_source_rgb(0.9, 0.4, 0.3); cr.fill()
    a = ease(prog(t, 1.0, 0.5))
    arrow2(cr, vx + 60, 680, ex - 64, 680, WHITE, a, 5, 20); arrow2(cr, ex - 64, 680, vx + 60, 680, WHITE, a, 5, 20)
    label(cr, "ABOUT 38 MILLION KM", (vx + ex) / 2, 750, 36, CYAN, a)
    k1 = on(t, st, 1)
    if k1 > 0:
        for i, s in enumerate(["NO MOONS", "NO OCEANS", "NO EARTH-LIKE MAGNETIC FIELD"]):
            label(cr, s, 1500, 360 + i * 100, 34, PINK, ease(prog(t, s_at(st, 1) + 1.5 + i * 1.2, 0.4)))

# ---------------- 2: day longer than a year ----------------
def sc_spin(cr, t, st, dur, v):
    title_block(cr, "THE SLOWEST SPIN", 190, t, 84, AMBER)
    cx, cy, R = 700, 570, 280
    venus_radar(cr, cx, cy, R, ease(prog(t, 0, 0.5)), rot=-t * 0.04)
    spin_arrow(cr, cx, cy + 10, R + 70, 85, True, ease(prog(t, 0.5, 0.4)), AMBER)
    p = clamp((t - s_at(st, 1)) / max(1, dur - s_at(st, 1) - 0.5)) if t > s_at(st, 1) else 0
    lon = 1.2 - p * 2.4; mx = cx + R * math.sin(lon)
    glow_circle(cr, mx, cy, 40, CYAN, 0.6); cr.new_path(); cr.arc(mx, cy, 13, 0, 6.283); cr.set_source_rgb(*WHITE); cr.fill()
    box(cr, f"DAY {int(243 * p)}", 1420, 500, 96, 460)
    label(cr, "ONE TURN: 243 EARTH DAYS", 1420, 640, 36, CYAN, on(t, st, 1))
    label(cr, "EARTH: 1 DAY", 1420, 730, 32, SOFT, ease(prog(t, s_at(st, 1) + 2.5, 0.4)))

def sc_dayyear(cr, t, st, dur, v):
    title_block(cr, "A DAY LONGER THAN A YEAR", 190, t, 80, AMBER)
    cx, cy, R = 520, 580, 250
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(*SOFT, 0.4); cr.set_line_width(3); cr.set_dash([12, 10]); cr.stroke(); cr.set_dash([])
    sun(cr, cx, cy, 70, 1, t)
    p = clamp((t - 0.5) / max(1, s_at(st, 1) - 0.4)) if t < s_at(st, 1) else 1.0
    ang = -math.pi / 2 - p * 2 * math.pi; vx, vy = cx + R * math.cos(ang), cy + R * math.sin(ang)
    venus(cr, vx, vy, 44, 1, t); sp = p * 225 / 243; sa = -math.pi / 2 + sp * 2 * math.pi
    cr.new_path(); cr.move_to(vx, vy); cr.line_to(vx + 60 * math.cos(sa), vy + 60 * math.sin(sa)); cr.set_source_rgb(*CYAN); cr.set_line_width(6); cr.stroke()
    w = 900; fw = w * p * 225 / 243
    for i, (lab, full, col) in enumerate([("YEAR: 225 DAYS", 225, AMBER), ("ONE SPIN: 243 DAYS", 243, CYAN)]):
        y = 470 + i * 130; x0 = 920
        cr.new_path(); rrect(cr, x0, y - 34, w * full / 243, 68, 34); cr.set_source_rgba(1, 1, 1, 0.14); cr.fill()
        cr.new_path(); rrect(cr, x0, y - 34, max(68, fw), 68, 34); cr.set_source_rgba(*col, 0.9); cr.fill()
        text(cr, lab, x0 + 30, y + 15, 42, NAVY if fw > 440 else WHITE, align="l")
    if t > s_at(st, 1): banner(cr, "THE SPIN TAKES LONGER!", 1370, 790, PINK, s_at(st, 1) + 0.3, t, 54, rot=-0.03)

def sc_retro(cr, t, st, dur, v):
    title_block(cr, "VENUS SPINS BACKWARDS", 190, t, 80, AMBER)
    items = [("MERCURY", 0.55, None, False), ("EARTH", 0.9, "e", False), ("MARS", 0.6, None, False), ("VENUS", 0.95, "v", True), ("URANUS", 1.2, None, None)]
    for i, (name, s, kind, cw) in enumerate(items):
        x = 300 + i * 330; y = 560; r = 95 * s; a = ease(prog(t, 0.3 + i * 0.25, 0.4))
        if kind == "e": earth(cr, x, y, r, a, t * 0.4)
        elif kind == "v": venus(cr, x, y, r, a, t)
        elif name == "URANUS":
            cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.55, 0.85, 0.9, a); cr.fill()
        else:
            cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*((0.7, 0.68, 0.66) if name == "MERCURY" else (0.85, 0.45, 0.3)), a); cr.fill()
        hi = (name == "VENUS" and on(t, st, 1) > 0) or (name == "URANUS" and on(t, st, 2) > 0)
        if name == "URANUS":
            cr.save(); cr.translate(x, y); cr.rotate(1.45); spin_arrow(cr, 0, 0, r + 40, 30, False, a * on(t, st, 2), PINK if hi else SOFT); cr.restore()
        else:
            spin_arrow(cr, x, y + 6, r + 45, 32, cw, a, PINK if (cw and on(t, st, 1) > 0) else CYAN, width=6)
        text(cr, name, x, 760, 40, PINK if hi else WHITE, HEAD, alpha=a, spacing=2)
    label(cr, "SEEN FROM ABOVE THE NORTH POLE", 960, 850, 32, SOFT, on(t, st, 1))
    if on(t, st, 2) > 0: label(cr, "URANUS IS TIPPED ON ITS SIDE", 1590, 360, 30, PINK, on(t, st, 2))

def sc_sunpath(cr, t, st, dur, v):
    title_block(cr, "THE SUN RISES IN THE WEST", 180, t, 80, AMBER)
    x0, y0, w, h = 260, 250, 1400, 680
    cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 36); cr.clip()
    landscape(cr, x0, y0, w, h, 1, t, volcano_far=True)
    hy = y0 + h * 0.42; p = clamp(t / max(1, dur - 0.5))
    ang = math.pi - p * math.pi; sx = 960 + 560 * math.cos(ang); sy = hy + 50 - 230 * math.sin(ang)
    glow_circle(cr, sx, sy, 170, (1, 0.9, 0.6), 0.6); cr.new_path(); cr.arc(sx, sy, 48, 0, 6.283); cr.set_source_rgba(1, 0.97, 0.85, 0.95); cr.fill()
    cr.restore()
    label(cr, "WEST: SUNRISE", 470, 880, 36, AMBER, ease(prog(t, 0.5, 0.4))); label(cr, "EAST: SUNSET", 1450, 880, 36, CYAN, ease(prog(t, 1.2, 0.4)))
    k1 = on(t, st, 1)
    if k1 > 0: box(cr, f"{int(117 * clamp((t - s_at(st, 1)) / 5))} DAYS: SUNRISE TO SUNRISE", 960, 340, 44, 820)
    if on(t, st, 2) > 0: label(cr, "ONE AFTERNOON LASTS WEEKS", 960, 450, 34, PINK, on(t, st, 2))

def sc_whyspin(cr, t, st, dur, v):
    title_block(cr, "WHY SO STRANGE?", 180, t, 84, AMBER)
    venus(cr, 960, 560, 200, 1, t, night=0.3)
    text(cr, "?", 960, 640, 220, WHITE, HEAD, alpha=0.35 * (1 - on(t, st, 1)))
    k1 = on(t, st, 1)
    if k1 > 0:
        hit = s_at(st, 1) + 2.5
        if t < hit + 0.2:
            p = ease_io(prog(t, s_at(st, 1), 2.5)); ix, iy = 260 + (790 - 260) * p, 250 + (430 - 250) * p
            glow_circle(cr, ix, iy, 70, (1, 0.6, 0.3), 0.5); cr.new_path(); cr.arc(ix, iy, 40, 0, 6.283); cr.set_source_rgb(0.5, 0.42, 0.38); cr.fill()
        f = prog(t, hit, 1.0)
        if 0 < f < 1: glow_circle(cr, 800, 440, 300 * f + 40, (1, 0.85, 0.5), 1 - f)
        label(cr, "IDEA 1: A GIANT COLLISION", 480, 830, 34, PINK, ease(prog(t, s_at(st, 1) + 0.5, 0.4)))
    k2 = on(t, st, 2)
    if k2 > 0:
        sun(cr, 1780, 560, 70, k2, t)
        for i in range(3): arrow2(cr, 1690, 500 + i * 60, 1200, 520 + i * 40, AMBER, 0.6 * k2, 5, 20)
        cr.new_path(); cr.save(); cr.translate(960, 560); cr.scale(1.25, 1.1); cr.arc(0, 0, 200, 0, 6.283); cr.restore()
        cr.set_source_rgba(1, 0.85, 0.5, 0.25 * k2); cr.set_line_width(26); cr.stroke()
        label(cr, "IDEA 2: THE SUN TUGS ON ITS AIR", 1420, 830, 34, CYAN, k2)

# ---------------- 3: clouds ----------------
def sc_air(cr, t, st, dur, v):
    title_block(cr, "THE AIR ON VENUS", 180, t, 84, AMBER)
    cx, cy, R = 600, 560, 250; p = ease(prog(t, 0.3, 1.5))
    segs = [(0.965, OXY, "CARBON DIOXIDE"), (0.035, CYAN, "NITROGEN")]; a0 = -math.pi / 2
    for f, col, _ in segs:
        a1 = a0 + 2 * math.pi * f * p
        cr.new_path(); cr.arc(cx, cy, R, a0, a1); cr.arc_negative(cx, cy, R * 0.58, a1, a0); cr.close_path(); cr.set_source_rgb(*col); cr.fill(); a0 = a1
    text(cr, "96.5%", cx, cy + 10, 90, WHITE, HEAD, alpha=on(t, st, 1)); text(cr, "CO2", cx, cy + 70, 40, SOFT, HEAD, alpha=on(t, st, 1))
    rnd = random.Random(2)
    for i in range(14):
        x = 1100 + rnd.random() * 650; y = 330 + ((rnd.random() * 500 + t * 20 * (1 + rnd.random())) % 500)
        co2(cr, x, y, 1.1, ease(prog(t, 0.6 + i * 0.1, 0.4)), t * rnd.uniform(-1, 1))
    label(cr, "CARBON DIOXIDE: 96.5%", 1260, 290, 30, OXY, on(t, st, 1)); label(cr, "NITROGEN: 3.5%", 1650, 290, 30, CYAN, on(t, st, 1))
    if on(t, st, 2) > 0: banner(cr, "90 TIMES MORE AIR THAN EARTH", 960, 885, AMBER, s_at(st, 2) + 0.5, t, 44, rot=0)

def sc_clouds(cr, t, st, dur, v):
    title_block(cr, "CLOUDS OF ACID", 180, t, 84, AMBER)
    x0, x1, yg, ytop = 300, 1620, 900, 260; kmpx = (yg - ytop) / 100
    g = cairo.LinearGradient(0, ytop, 0, yg); g.add_color_stop_rgba(0, 0.3, 0.25, 0.3, 0.5); g.add_color_stop_rgba(1, 0.85, 0.5, 0.2, 0.7)
    cr.new_path(); cr.rectangle(x0, ytop, x1 - x0, yg - ytop); cr.set_source(g); cr.fill()
    cy0, cy1 = yg - 70 * kmpx, yg - 50 * kmpx; a = ease(prog(t, 0.5, 0.6))
    rnd = random.Random(5)
    for i in range(40):
        x = x0 + ((rnd.random() * (x1 - x0) - t * 25) % (x1 - x0)); y = cy0 + rnd.random() * (cy1 - cy0)
        glow_circle(cr, x, y, rnd.uniform(40, 80), (1, 0.95, 0.75), 0.4 * a)
    cr.new_path(); cr.rectangle(x0, yg, x1 - x0, 20); cr.set_source_rgb(0.3, 0.17, 0.08); cr.fill()
    for km in (0, 50, 70, 100):
        y = yg - km * kmpx; cr.new_path(); cr.move_to(x0 - 20, y); cr.line_to(x0, y); cr.set_source_rgba(1, 1, 1, 0.8); cr.set_line_width(3); cr.stroke()
        text(cr, f"{km} KM", x0 - 30, y + 10, 30, SOFT, align="r")
    label(cr, "CLOUD LAYER: 50 TO 70 KM UP", 960, (cy0 + cy1) / 2, 34, AMBER, a)
    k1 = on(t, st, 1)
    if k1 > 0:
        cr.new_path(); cr.arc(1450, 560, 120, 0, 6.283); cr.set_source_rgba(0.02, 0.03, 0.1, 0.9 * k1); cr.fill_preserve(); cr.set_source_rgba(*ACID, k1); cr.set_line_width(4); cr.stroke()
        for i in range(4): droplet(cr, 1400 + (i % 2) * 90, 520 + (i // 2) * 80, 20, k1)
        label(cr, "SULFURIC ACID DROPLETS", 1450, 720, 30, ACID, k1)
    k2 = on(t, st, 2)
    if k2 > 0:
        for i in range(5):
            photon_ray(cr, 700 + i * 90, ytop, 760 + i * 90, cy0 + 20, SUNC, k2, t, n=3, width=3)
            photon_ray(cr, 760 + i * 90, cy0 + 20, 820 + i * 90 + 100, ytop, SUNC, k2, t + 0.5, n=3, width=3)
        label(cr, "REFLECTS ABOUT 75% OF SUNLIGHT", 960, ytop + 50, 32, CYAN, k2)

def sc_superrotation(cr, t, st, dur, v):
    title_block(cr, "SUPER-FAST WINDS", 180, t, 84, AMBER)
    cx, cy = 700, 570
    venus(cr, cx, cy, 260, 1, t, flow=6.0)
    for i in range(5):
        y = cy - 160 + i * 80; ph = (t * 1.2 + i * 0.3) % 1
        arrow2(cr, cx + 200 - ph * 300, y, cx + 120 - ph * 300, y, WHITE, 0.7 * math.sin(ph * math.pi), 5, 18)
    box(cr, "360 KM/H", 1420, 460, 90, 520, AMBER)
    label(cr, "AROUND THE PLANET IN 4 DAYS", 1420, 560, 34, CYAN, on(t, st, 1))
    k2 = on(t, st, 2)
    if k2 > 0:
        label(cr, "CLOUDS: 4 DAYS", 1420, 660, 32, WHITE, k2); label(cr, "GROUND: 243 DAYS", 1420, 740, 32, SOFT, k2)
    if on(t, st, 3) > 0: banner(cr, "SUPERROTATION", 1420, 850, PINK, s_at(st, 3) + 0.2, t, 54, rot=0)
    if on(t, st, 4) > 0: label(cr, "SURFACE WINDS: A FEW KM/H", 700, 890, 32, GREEN, on(t, st, 4))

# ---------------- 4: hottest ----------------
def sc_hotter(cr, t, st, dur, v):
    title_block(cr, "THE HOTTEST PLANET", 180, t, 84, AMBER)
    sun(cr, 180, 560, 110, 1, t)
    mx, vx = 600, 1150
    mercury(cr, mx, 560, 70, ease(prog(t, 0.3, 0.4))); venus(cr, vx, 560, 140, ease(prog(t, 0.5, 0.4)), t)
    label(cr, "MERCURY", mx, 700, 34, SOFT, ease(prog(t, 0.3, 0.4))); label(cr, "VENUS", vx, 760, 34, AMBER, ease(prog(t, 0.5, 0.4)))
    fv = ease(prog(t, s_at(st, 1), 2.0)); fm = ease(prog(t, s_at(st, 2), 2.0))
    thermometer(cr, 1600, 790, 470, fv * 460 / 500, LAVA, on(t, st, 1), value=f"{int(460 * fv)}°C", size=40)
    thermometer(cr, 820, 790, 470, fm * 430 / 500, (1, 0.7, 0.3), on(t, st, 2), value=f"{int(430 * fm)}°C", size=34)
    if on(t, st, 1) > 0: label(cr, "DAY AND NIGHT", 1600, 880, 28, PINK, ease(prog(t, s_at(st, 1) + 2.5, 0.4)))
    if on(t, st, 2) > 0: label(cr, "DAYSIDE ONLY", 820, 880, 28, SOFT, ease(prog(t, s_at(st, 2) + 2.5, 0.4)))
    if on(t, st, 3) > 0:
        a = on(t, st, 3); arrow2(cr, 300, 330, mx - 80, 330, WHITE, a, 4, 16); arrow2(cr, 300, 270, vx - 150, 270, WHITE, a, 4, 16)
        label(cr, "1.8 TIMES FARTHER, YET HOTTER", 960, 270, 32, CYAN, a)

def sc_greenhouse(cr, t, st, dur, v):
    title_block(cr, "A RUNAWAY GREENHOUSE", 180, t, 80, AMBER)
    gy = 880; x0, x1 = 160, 1760
    cr.new_path(); cr.rectangle(x0, gy, x1 - x0, 40); cr.set_source_rgb(0.45, 0.25, 0.12); cr.fill()
    heat = ease(prog(t, s_at(st, 1), 8)) if t > s_at(st, 1) else 0
    glow_circle(cr, 960, gy, 900, LAVA, 0.15 + 0.35 * heat)
    cr.new_path(); cr.rectangle(x0, 330, x1 - x0, 120); cr.set_source_rgba(0.5, 0.4, 0.45, 0.35 + 0.25 * on(t, st, 2)); cr.fill()
    text(cr, "THICK CO2 ATMOSPHERE", 960, 400, 40, WHITE, HEAD, alpha=0.8, spacing=2)
    a = ease(prog(t, 0.4, 0.5))
    for i in range(4): photon_ray(cr, 400 + i * 120, 240, 520 + i * 120, gy - 10, SUNC, a, t + i * 0.2, n=4, width=4)
    label(cr, "SUNLIGHT IN", 520, 260, 30, AMBER, a)
    k1 = on(t, st, 1)
    if k1 > 0:
        for i in range(4):
            x = 1100 + i * 130; ph = (t * 0.5 + i * 0.25) % 1
            # infrared bounces between ground and the CO2 layer
            yy = gy - 20 - (gy - 470) * (ph * 2 if ph < 0.5 else 2 - ph * 2)
            wave(cr, x - 40, x + 40, yy, 30, 10, (1, 0.35, 0.25), k1, phase=t * 6, width=5)
        label(cr, "INFRARED HEAT", 1360, 830, 30, PINK, k1)
    if on(t, st, 2) > 0: label(cr, "TRAPPED!", 1360, 520, 40, PINK, on(t, st, 2))
    if on(t, st, 3) > 0: banner(cr, "HOTTER THAN A PIZZA OVEN", 960, 640, AMBER, s_at(st, 3) + 0.3, t, 54, rot=-0.03)

def sc_pressure(cr, t, st, dur, v):
    title_block(cr, "CRUSHING PRESSURE", 180, t, 84, AMBER)
    gauge(cr, 480, 560, 220, ease(prog(t, 0.4, 2.0)) * 0.92, 1, PINK, "SURFACE PRESSURE", f"{int(92 * ease(prog(t, 0.4, 2.0)))} BAR")
    label(cr, "EARTH: 1 BAR", 480, 900, 30, CYAN, on(t, st, 1) * (1 - on(t, st, 3)))
    x0, y0, w, h = 900, 270, 820, 620
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgb(0, 0.1, 0.45, 0.75); g.add_color_stop_rgb(1, 0.01, 0.05, 0.18)
    k2 = on(t, st, 2)
    cr.new_path(); rrect(cr, x0, y0, w, h, 30); cr.set_source(g); cr.fill()
    p = ease_io(prog(t, s_at(st, 2), 4.0)); sy = y0 + 80 + p * (h - 200)
    submarine(cr, x0 + 330, sy, 0.8, 1, crush=0)
    for kk in range(6):
        ang = kk * math.pi / 3; L_ = 50 + 40 * p
        arrow2(cr, x0 + 330 + math.cos(ang) * (L_ + 170), sy + math.sin(ang) * (L_ + 90), x0 + 330 + math.cos(ang) * 160, sy + math.sin(ang) * 80, PINK, p, 5, 18)
    label(cr, f"{int(900 * p)} M UNDER THE SEA", x0 + w / 2, y0 + h - 40, 32, CYAN, max(k2, 0.001) if k2 > 0 else 0)
    if on(t, st, 3) > 0: label(cr, "AIR THAT ACTS LIKE A HOT, HEAVY FLUID", 480, 900, 26, AMBER, on(t, st, 3))

# ---------------- 5: how venus went wrong ----------------
def sc_runaway(cr, t, st, dur, v):
    title_block(cr, "WHAT WENT WRONG?", 180, t, 84, AMBER)
    k = step_of(t, st)
    cx, cy, R = 700, 570, 230
    ocean = 1 - ease(prog(t, s_at(st, 2), 4.0)) if k < 4 else 0
    if k >= 1 and ocean > 0:
        cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgb(0.45, 0.32, 0.2); cr.fill()
        cr.save(); cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.clip()
        for (ox, oy, rr) in [(-0.3, -0.2, 0.55), (0.35, 0.3, 0.5), (0.1, -0.5, 0.35)]:
            cr.new_path(); cr.arc(cx + ox * R, cy + oy * R, rr * R * ocean, 0, 6.283); cr.set_source_rgba(0.15, 0.4, 0.8, 0.95); cr.fill()
        cr.restore()
        label(cr, "SHALLOW OCEANS?", cx, cy + R + 60, 34, CYAN, on(t, st, 1))
    else:
        venus(cr, cx, cy, R, 1, t, night=0.2)
    steam = ease(prog(t, s_at(st, 2), 3.0)) * (1 - ease(prog(t, s_at(st, 4) + 3, 2.0)))
    if steam > 0:
        rnd = random.Random(4)
        for i in range(30):
            ang = rnd.uniform(0, 6.283); d = R + 20 + ((t * 30 + rnd.random() * 120) % 120)
            glow_circle(cr, cx + d * math.cos(ang), cy + d * math.sin(ang), 30, (0.9, 0.95, 1), 0.3 * steam)
    sun(cr, 1650, 330, 70 * (1 + 0.25 * on(t, st, 2)), 1, t)
    if k >= 2: label(cr, "THE SUN GROWS BRIGHTER", 1500, 460, 30, AMBER, on(t, st, 2))
    if k >= 3:
        cyc = ["MORE HEAT", "MORE WATER VAPOUR", "MORE HEAT TRAPPED"]
        for i, s in enumerate(cyc):
            ang = -math.pi / 2 + i * 2 * math.pi / 3 + t * 0.5; x, y = 1450 + 170 * math.cos(ang), 690 + 150 * math.sin(ang)
            label(cr, s, x, y, 26, PINK, on(t, st, 3))
    if k >= 4:
        a = on(t, st, 4)
        for i in range(6):
            ph = (t * 0.6 + i / 6) % 1; ang = -2.3 + i * 0.3
            h_atom(cr, cx + (R + 60 + ph * 300) * math.cos(ang), cy + (R + 60 + ph * 300) * math.sin(ang), 12, a * (1 - ph))
        label(cr, "HYDROGEN ESCAPES TO SPACE", cx, 900, 32, CYAN, a)

def sc_deuterium(cr, t, st, dur, v):
    title_block(cr, "A CLUE IN THE HYDROGEN", 180, t, 80, AMBER)
    orbiter(cr, 300, 330, 0.9, ease(prog(t, 0, 0.5)), t); label(cr, "PIONEER VENUS, 1978", 300, 460, 30, CYAN, ease(prog(t, 0.4, 0.4)))
    for j, (name, n_heavy, x) in enumerate([("EARTH'S WATER", 1, 820), ("VENUS", 100, 1420)]):
        a = ease(prog(t, 1.0 + j * 1.0, 0.5)); rnd = random.Random(j + 3)
        cr.new_path(); rrect(cr, x - 260, 300, 520, 460, 30); cr.set_source_rgba(1, 1, 1, 0.07 * a); cr.fill()
        heavy = 3 if j == 0 else 14
        for i in range(48):
            hx, hy = x - 220 + (i % 8) * 62, 340 + (i // 8) * 66
            h_atom(cr, hx, hy, 14, a, heavy=(j == 1 and i % 4 == 0) or (j == 0 and i == 21))
        text(cr, name, x, 830, 42, WHITE, HEAD, alpha=a, spacing=2)
    label(cr, "ABOUT 100 TIMES MORE HEAVY HYDROGEN", 1120, 900, 32, PINK, on(t, st, 0) * ease(prog(t, 3.0, 0.4)))
    if on(t, st, 2) > 0: banner(cr, "STILL DEBATED", 300, 640, AMBER, s_at(st, 2) + 0.3, t, 50, rot=-0.05)

def sc_carbon(cr, t, st, dur, v):
    title_block(cr, "WHERE DID THE CARBON GO?", 180, t, 80, AMBER)
    for j, (name, x) in enumerate([("EARTH", 600), ("VENUS", 1320)]):
        a = ease(prog(t, 0.3 + j * 0.4, 0.5))
        cr.new_path(); rrect(cr, x - 280, 290, 560, 540, 30); cr.set_source_rgba(1, 1, 1, 0.06 * a); cr.fill()
        text(cr, name, x, 350, 50, CYAN if j == 0 else AMBER, HEAD, alpha=a, spacing=3)
        air_frac = 0.08 if j == 0 else 0.92
        locked = on(t, st, 1) if j == 0 else 0
        air_frac = 0.92 - 0.84 * locked if j == 0 else 0.92
        rnd = random.Random(j)
        cr.new_path(); rrect(cr, x - 250, 700, 500, 110, 14); cr.set_source_rgba(0.75, 0.72, 0.62, a) if j == 0 else cr.set_source_rgba(0.4, 0.25, 0.15, a); cr.fill()
        if j == 0: text(cr, "LIMESTONE ROCK", x, 770, 32, NAVY, HEAD, alpha=a * locked)
        for i in range(24):
            in_air = i < int(24 * air_frac)
            px = x - 220 + (i % 6) * 88; py = (400 + (i // 6) * 70) if in_air else 730 + (i % 2) * 40
            if not in_air: px = x - 220 + (i % 12) * 40
            co2(cr, px, py, 0.8, a * (1 if in_air else 0.9), t * 0.5 + i)
    if on(t, st, 1) > 0: label(cr, "OCEANS AND LIFE LOCK IT IN ROCK", 600, 900, 28, GREEN, on(t, st, 1))
    if on(t, st, 2) > 0: label(cr, "IT STAYED IN THE AIR", 1320, 900, 28, PINK, on(t, st, 2))

# ---------------- 6: landers ----------------
def sc_lander(cr, t, st, dur, v):
    title_block(cr, "THE PLANET THAT DESTROYS MACHINES", 170, t, 72, AMBER)
    x0, y0, w, h = 160, 240, 1000, 680
    cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 30); cr.clip()
    landscape(cr, x0, y0, w, h, 1, t)
    heat = ease(prog(t, s_at(st, 1), 6))
    lander(cr, 660, 840, 1.0, 1, t, heat=heat)
    cr.restore()
    tt = clamp((t - s_at(st, 1)) / max(1, s_at(st, 3) - s_at(st, 1)))
    mins = int(127 * tt) if t > s_at(st, 1) else 0
    box(cr, f"{mins} MIN", 1500, 430, 110, 480, AMBER if mins < 127 else PINK)
    label(cr, "DESIGNED FOR ABOUT 30 MIN", 1500, 560, 32, SOFT, on(t, st, 1))
    if on(t, st, 2) > 0: label(cr, "VENERA 13 LASTED 127 MIN", 1500, 650, 34, GREEN, on(t, st, 2))
    if on(t, st, 3) > 0: banner(cr, "STILL THE RECORD", 1500, 790, PINK, s_at(st, 3) + 0.3, t, 54)

# ---------------- 7: volcanoes ----------------
def sc_volcanoes(cr, t, st, dur, v):
    title_block(cr, "A WORLD OF VOLCANOES", 170, t, 80, AMBER)
    x0, y0, w, h = 160, 240, 1600, 660
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgb(0, 0.85, 0.5, 0.2); g.add_color_stop_rgb(0.5, 0.95, 0.7, 0.35); g.add_color_stop_rgb(1, 0.45, 0.22, 0.08)
    cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 30); cr.clip(); cr.set_source(g); cr.paint()
    rnd = random.Random(8); n = int(14 * ease(prog(t, 0.5, 4.0)))
    spots = [(rnd.uniform(x0 + 100, x0 + w - 100), rnd.uniform(y0 + 420, y0 + 600), rnd.uniform(120, 360), rnd.uniform(40, 150)) for _ in range(14)]
    spots.sort(key=lambda s: s[1])
    for i, (x, y, ww, hh) in enumerate(spots[:n]): volcano(cr, x, y, ww, hh, 1, t, erupt=0.0)
    volcano(cr, 960, y0 + h - 40, 900, 330, ease(prog(t, 0.2, 0.8)), t, erupt=0.15)
    cr.new_path(); cr.rectangle(x0, y0 + h - 50, w, 50); cr.set_source_rgb(0.4, 0.2, 0.08); cr.fill()
    cr.restore()
    box(cr, "MORE THAN 1,600", 960, 330, 70, 640, AMBER)
    label(cr, "LARGE VOLCANOES", 960, 410, 32, WHITE, on(t, st, 1))
    if on(t, st, 2) > 0: label(cr, "PLAINS OF HARDENED LAVA", 960, 860, 32, CYAN, on(t, st, 2))

def sc_craters(cr, t, st, dur, v):
    title_block(cr, "A YOUNG SURFACE", 170, t, 84, AMBER)
    moon_x, ven_x = 600, 1320
    cr.new_path(); cr.arc(moon_x, 560, 230, 0, 6.283); cr.set_source_rgb(0.7, 0.7, 0.72); cr.fill()
    rnd = random.Random(1)
    cr.save(); cr.new_path(); cr.arc(moon_x, 560, 230, 0, 6.283); cr.clip()
    for i in range(45):
        cr.new_path(); cr.arc(moon_x + rnd.uniform(-220, 220), 560 + rnd.uniform(-220, 220), rnd.uniform(8, 32), 0, 6.283); cr.set_source_rgba(0.45, 0.45, 0.48, 0.8); cr.fill()
    cr.restore()
    venus_radar(cr, ven_x, 560, 230, 1, rot=t * 0.02)
    fill = ease(prog(t, s_at(st, 2), 4.0))
    rnd = random.Random(9)
    cr.save(); cr.new_path(); cr.arc(ven_x, 560, 230, 0, 6.283); cr.clip()
    for i in range(30):
        x, y = ven_x + rnd.uniform(-200, 200), 560 + rnd.uniform(-200, 200)
        crater(cr, x, y, rnd.uniform(10, 26), 1 - fill if i > 4 else 1)
    if fill > 0:
        cr.new_path(); cr.arc(ven_x - 100 + 200 * fill, 560, 260 * fill, 0, 6.283); cr.set_source_rgba(*LAVA, 0.25 * (1 - fill * 0.5)); cr.fill()
    cr.restore()
    label(cr, "THE MOON: CRATERS EVERYWHERE", moon_x, 850, 30, SOFT, ease(prog(t, 0.4, 0.4)))
    label(cr, "VENUS: FEW CRATERS", ven_x, 850, 30, AMBER, ease(prog(t, 0.8, 0.4)))
    if on(t, st, 1) > 0: label(cr, "SURFACE: A FEW HUNDRED MILLION YEARS OLD", 960, 920, 32, CYAN, on(t, st, 1))
    if on(t, st, 2) > 0: label(cr, "LAVA REPAVED IT", ven_x, 300, 32, PINK, on(t, st, 2))

def sc_vent(cr, t, st, dur, v):
    title_block(cr, "IS VENUS STILL ERUPTING?", 170, t, 80, AMBER)
    k1 = on(t, st, 1)
    orbiter(cr, 300, 320, 0.8, 1, t); label(cr, "MAGELLAN RADAR, 1991", 300, 450, 28, CYAN, k1)
    for j, (lab, size, sq) in enumerate([("FEBRUARY 1991", 1.0, 1.0), ("OCTOBER 1991", 2.0, 0.6)]):
        x = 900 + j * 560; a = on(t, st, 2) if j == 0 else ease(prog(t, s_at(st, 2) + 2.0, 0.5))
        if a <= 0: continue
        cr.new_path(); rrect(cr, x - 240, 290, 480, 480, 20); cr.set_source_rgba(0.6, 0.45, 0.3, a); cr.fill()
        rnd = random.Random(11)
        for i in range(160):
            cr.new_path(); cr.rectangle(x - 240 + rnd.random() * 470, 290 + rnd.random() * 470, 6, 6); cr.set_source_rgba(1, 0.9, 0.7, 0.3 * a); cr.fill()
        cr.new_path(); cr.save(); cr.translate(x, 530); cr.scale(size * 50, size * 50 * sq); cr.arc(0, 0, 1, 0, 6.283); cr.restore()
        cr.set_source_rgba(0.12, 0.08, 0.05, a); cr.fill()
        if j == 1:
            cr.new_path(); cr.save(); cr.translate(x - 20, 600); cr.scale(140, 60); cr.arc(0, 0, 1, 0, 6.283); cr.restore(); cr.set_source_rgba(0.25, 0.15, 0.08, 0.6 * a); cr.fill()
        label(cr, lab, x, 820, 32, WHITE, a)
    if on(t, st, 2) > 0: label(cr, "THE VENT GREW AND CHANGED SHAPE", 1180, 900, 30, PINK, ease(prog(t, s_at(st, 2) + 3.0, 0.4)))
    if on(t, st, 3) > 0: banner(cr, "A FRESH ERUPTION?", 300, 640, LAVA, s_at(st, 3) + 0.3, t, 48, rot=-0.05)
    if on(t, st, 4) > 0: banner(cr, "VOLCANICALLY ALIVE?", 960, 560, AMBER, s_at(st, 4) + 0.2, t, 64, rot=0)

# ---------------- 8: life in the clouds ----------------
def sc_cloudlife(cr, t, st, dur, v):
    title_block(cr, "LIFE IN THE CLOUDS?", 170, t, 84, AMBER)
    x0, x1, yg, ytop = 300, 1620, 900, 260
    g = cairo.LinearGradient(0, ytop, 0, yg); g.add_color_stop_rgba(0, 0.2, 0.2, 0.35, 0.6); g.add_color_stop_rgba(0.6, 0.9, 0.75, 0.45, 0.7); g.add_color_stop_rgba(1, 0.95, 0.4, 0.1, 0.9)
    cr.new_path(); cr.rectangle(x0, ytop, x1 - x0, yg - ytop); cr.set_source(g); cr.fill()
    label(cr, "SURFACE: 460°C, 92 BAR", 960, yg - 30, 30, PINK, ease(prog(t, 0.4, 0.4)))
    zy = ytop + 220; k1 = on(t, st, 1)
    if k1 > 0:
        cr.new_path(); cr.rectangle(x0, zy - 50, x1 - x0, 100); cr.set_source_rgba(*GREEN, 0.18 * k1); cr.fill()
        label(cr, "ABOUT 50 KM UP: EARTH-LIKE PRESSURE, MILD TEMPERATURE", 960, zy, 30, GREEN, k1)
    k2 = on(t, st, 2)
    if k2 > 0:
        for i in range(5):
            x = 460 + i * 250 + 20 * math.sin(t + i); y = zy + 130 + 10 * math.sin(t * 1.3 + i)
            droplet(cr, x, y, 34, k2)
            cr.new_path(); cr.save(); cr.translate(x, y + 8); cr.scale(1, 0.6); cr.arc(0, 0, 9, 0, 6.283); cr.restore(); cr.set_source_rgba(0.2, 0.6, 0.3, k2); cr.fill()
        label(cr, "MICROBES IN ACID DROPLETS? VERY TOUGH", 960, zy + 230, 28, ACID, k2)

def sc_phosphine(cr, t, st, dur, v):
    title_block(cr, "THE PHOSPHINE PUZZLE", 170, t, 84, AMBER)
    cx, cy = 560, 560
    venus(cr, cx, cy, 240, 1, t)
    # PH3 molecule
    a = ease(prog(t, 0.6, 0.5)); mx, my = 1280, 470
    cr.new_path(); cr.arc(mx, my, 55, 0, 6.283); cr.set_source_rgba(1, 0.6, 0.2, a); cr.fill()
    for ang in (0.8, 2.35, 1.57 + 0.0):
        hx, hy = mx + 110 * math.cos(ang), my + 110 * math.sin(ang)
        cr.new_path(); cr.move_to(mx, my); cr.line_to(hx, hy); cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(6); cr.stroke()
        cr.new_path(); cr.arc(hx, hy, 30, 0, 6.283); cr.set_source_rgba(0.85, 0.92, 1, a); cr.fill()
    text(cr, "P", mx, my + 18, 50, NAVY, HEAD, alpha=a)
    label(cr, "PHOSPHINE (PH3)", 1280, 290, 34, AMBER, a)
    label(cr, "2020: DETECTED?", 1280, 700, 36, CYAN, ease(prog(t, 1.2, 0.4)))
    if on(t, st, 1) > 0: label(cr, "ON EARTH: LINKED TO LIFE", 1280, 790, 32, GREEN, on(t, st, 1))
    if on(t, st, 2) > 0: banner(cr, "DISPUTED", 1280, 470, PINK, s_at(st, 2) + 0.5, t, 70)
    if on(t, st, 3) > 0: label(cr, "OR UNKNOWN CHEMISTRY? VOLCANOES?", 560, 880, 30, SOFT, on(t, st, 3))

# ---------------- 9: in our sky ----------------
def sc_phases(cr, t, st, dur, v):
    title_block(cr, "VENUS IN OUR SKY", 170, t, 84, AMBER)
    k = step_of(t, st)
    if k < 2:
        g = cairo.LinearGradient(0, 260, 0, 900); g.add_color_stop_rgb(0, 0.05, 0.08, 0.25); g.add_color_stop_rgb(0.8, 0.85, 0.45, 0.3); g.add_color_stop_rgb(1, 0.95, 0.65, 0.35)
        cr.new_path(); rrect(cr, 260, 260, 1400, 640, 30); cr.set_source(g); cr.fill()
        star(cr, 1250, 470, 10, (1, 1, 0.9), 1, t)
        cr.new_path(); cr.move_to(260, 820); cr.curve_to(700, 780, 1200, 830, 1660, 800); cr.line_to(1660, 900); cr.line_to(260, 900); cr.close_path(); cr.set_source_rgb(0.04, 0.05, 0.1); cr.fill()
        label(cr, "VENUS", 1250, 540, 30, AMBER, ease(prog(t, 0.6, 0.4)))
        label(cr, "THE EVENING STAR", 760, 380, 36, WHITE, on(t, st, 1))
    else:
        fr = [0.95, 0.75, 0.5, 0.25, 0.08]; sz = [60, 80, 110, 150, 190]
        for i, (f, s) in enumerate(zip(fr, sz)):
            a = ease(prog(t, s_at(st, 2) + i * 0.5, 0.4)); x = 330 + i * 320
            phase(cr, x, 560, s, f, a, lit_right=False)
        label(cr, "GALILEO, 1610", 960, 820, 36, CYAN, on(t, st, 2))
        if k >= 3: banner(cr, "VENUS ORBITS THE SUN!", 960, 330, AMBER, s_at(st, 3) + 0.3, t, 56, rot=0)

def sc_transit(cr, t, st, dur, v):
    title_block(cr, "A TRANSIT OF VENUS", 170, t, 84, AMBER)
    sun_disc(cr, 960, 570, 300, 1, t)
    p = clamp(t / max(1, dur - 0.5)); x = 690 + 540 * p; y = 470 + 90 * p
    cr.new_path(); cr.arc(x, y, 18, 0, 6.283); cr.set_source_rgb(0.02, 0.02, 0.04); cr.fill()
    label(cr, "VENUS", x, y - 50, 26, WHITE, ease(prog(t, 0.6, 0.4)))
    if on(t, st, 1) > 0: label(cr, "1769: TIMING IT TO MEASURE THE DISTANCE TO THE SUN", 960, 940 - 30, 30, CYAN, on(t, st, 1))
    if on(t, st, 2) > 0:
        for i, s in enumerate(["2004", "2012", "NEXT: DEC 2117"]):
            label(cr, s, 1600, 380 + i * 110, 36, PINK if i == 2 else SOFT, ease(prog(t, s_at(st, 2) + i * 1.2, 0.4)))

def sc_recap(cr, t, st, dur, v):
    title_block(cr, "THE STRANGEST PLANET NEXT DOOR", 170, t, 76, AMBER)
    venus(cr, 960, 560, 230, 1, t, night=0.3)
    items = [("SLOW, BACKWARDS SPIN", CYAN, -1), ("ACID CLOUDS", ACID, -1), ("CRUSHING PRESSURE", PINK, -1), ("OVER 460°C", LAVA, 1), ("ACTIVE VOLCANOES?", AMBER, 1)]
    for i, (s, col, side) in enumerate(items):
        a = ease(prog(t, s_at(st, 1) + i * 1.1, 0.4))
        x = 960 + side * 560; y = 360 + (i if side < 0 else i - 3) * 140 + (0 if side < 0 else 70)
        label(cr, s, x, y, 36, col, a)

L.SCENES.update(title=sc_title, timeline=sc_timeline, twins=sc_twins, closest=sc_closest, spin=sc_spin, dayyear=sc_dayyear, retro=sc_retro,
                sunpath=sc_sunpath, whyspin=sc_whyspin, air=sc_air, clouds=sc_clouds, superrotation=sc_superrotation, hotter=sc_hotter,
                greenhouse=sc_greenhouse, pressure=sc_pressure, runaway=sc_runaway, deuterium=sc_deuterium, carbon=sc_carbon,
                lander=sc_lander, volcanoes=sc_volcanoes, craters=sc_craters, vent=sc_vent, cloudlife=sc_cloudlife,
                phosphine=sc_phosphine, phases=sc_phases, transit=sc_transit, recap=sc_recap)
