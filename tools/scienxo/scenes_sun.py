"""Long #9 (the Sun: core to surface) scene types. Import alone after long: overrides title (icon "sun") and wraps timeline
(an intro line before the first item is skipped). Adds: scale, massbar, lighttime, nebula, composition, layers (v.hi),
fusion, emc2, randomwalk, convection, granules, sunspots, cycle, eclipse, coronaheat, flare, magneto, probe, lifecycle, sunrise.
Drawings live in sun_parts.py (+ space_parts.py)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
import cairocffi as cairo
from space_parts import star, starfield, earth, moon_ball, photon_ray, arrow2, wave, galaxy, SUNC, SKY, STAR_COLS
from sun_parts import (sun_disc, corona, sun_cutaway, granule_field, sunspot, prominence, proton, neutron, helium, gamma, probe,
                       red_giant, white_dwarf, planetary_nebula, field_lines, aurora, thermometer, nebula_cloud,
                       CORE, RADC, CONVC, CHROMO, PROTON, GIANT, AUR)

def s_at(st, i): return st[i] if i < len(st) else 1e9
def on(t, st, i, d=0.45): return ease(prog(t, s_at(st, i) - 0.1, d))
def label(cr, s, x, y, size, col, a):
    if a > 0: pill(cr, s, x, y, size, NAVY, col, a)

# ---------------- title ----------------
_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "sun": return _old_title(cr, t, st, dur, v)
    a = ease(prog(t, 0, 1.0)); r = 300 * back(prog(t, 0.1, 1.0))
    corona(cr, 500, 540, r, 0.7 * a, t); sun_disc(cr, 500, 540, r, a, t, spots=[(0.35, -0.5, 0.05), (-0.25, 0.2, 0.035), (0.2, 0.7, 0.03)], rot=t * 0.05)
    a1 = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1400, 450); cr.scale(a1, a1); text(cr, v["t"], 0, 0, 104, WHITE, HEAD, spacing=5); cr.restore()
    a2 = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1400, 550); cr.scale(a2, a2); text(cr, v["t2"], 0, 0, 56, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1400, 650, 30, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))
    for i, (s, col) in enumerate([("CORE", CORE), ("SURFACE", AMBER), ("STORMS", PINK), ("FUTURE", CYAN)]):
        label(cr, s, 1100 + i * 200, 790, 32, col, on(t, st, 2, 0.4) * ease(prog(t, s_at(st, 2) + 2 + i * 0.6, 0.4)))

# ---------------- 1: meet our star ----------------
def sc_scale(cr, t, st, dur, v):
    title_block(cr, "1.4 MILLION KM ACROSS", 190, t, 80, AMBER)
    R = 330; cx, cy = 700, 590
    sun_disc(cr, cx, cy, R * ease(prog(t, 0.2, 0.8)), 1, t)
    k = on(t, st, 1)
    n = 109; d = 2 * R / n; shown = int(n * ease(prog(t, s_at(st, 1), 3.0)))
    if k > 0:
        cr.new_path(); cr.rectangle(cx - R, cy - d, 2 * R, 2 * d); cr.set_source_rgba(0.02, 0.03, 0.1, 0.3); cr.fill()
        for i in range(shown): earth(cr, cx - R + d * (i + 0.5), cy, d / 2 * 0.92, 1, 0, atmo=0)
        text(cr, f"{shown}", 1420, 450, 150, WHITE, HEAD, spacing=5, alpha=k)
        text(cr, "EARTHS ACROSS", 1420, 520, 50, CYAN, HEAD, spacing=3, alpha=k)
    k2 = ease(prog(t, s_at(st, 1) + 4.0, 0.6))
    if k2 > 0:
        text(cr, "1.3 MILLION", 1420, 700, 90, AMBER, HEAD, spacing=4, alpha=k2)
        text(cr, "EARTHS WOULD FIT INSIDE", 1420, 760, 40, WHITE, HEAD, spacing=2, alpha=k2)

def sc_massbar(cr, t, st, dur, v):
    title_block(cr, "330,000 EARTHS OF MASS", 190, t, 80, AMBER)
    # balance: sun vs earths
    tilt = 0.18 * ease(prog(t, 0.6, 1.2)); px, py = 640, 480
    cr.new_path(); cr.move_to(px, py); cr.line_to(px - 50, 800); cr.line_to(px + 50, 800); cr.close_path(); cr.set_source_rgb(*SOFT); cr.fill()
    lx, ly = px - 380 * math.cos(tilt), py + 380 * math.sin(tilt); rx, ry = px + 380 * math.cos(tilt), py - 380 * math.sin(tilt)
    cr.new_path(); cr.move_to(lx, ly); cr.line_to(rx, ry); cr.set_source_rgb(*SOFT); cr.set_line_width(12); cr.stroke()
    for (x, y) in ((lx, ly), (rx, ry)):
        cr.new_path(); cr.move_to(x, y); cr.line_to(x - 100, y + 150); cr.move_to(x, y); cr.line_to(x + 100, y + 150); cr.set_source_rgba(*SOFT, 0.8); cr.set_line_width(4); cr.stroke()
        cr.new_path(); cr.move_to(x - 120, y + 150); cr.line_to(x + 120, y + 150); cr.set_line_width(10); cr.stroke()
    sun_disc(cr, lx, ly + 60, 90, 1, t)
    for i in range(12): earth(cr, rx - 90 + (i % 6) * 36, ry + 132 - (i // 6) * 34, 15, 1, 0, atmo=0)
    label(cr, "THE SUN", lx, ly + 220, 34, AMBER, ease(prog(t, 0.8, 0.4)))
    label(cr, "EARTHS", rx, ry + 220, 34, CYAN, ease(prog(t, 1.0, 0.4)))
    # 99.8% bar
    k = on(t, st, 1)
    if k > 0:
        x0, y0, w, h = 1180, 380, 560, 90
        text(cr, "MASS OF THE SOLAR SYSTEM", x0 + w / 2, y0 - 40, 40, WHITE, HEAD, spacing=2, alpha=k)
        cr.new_path(); rrect(cr, x0, y0, w, h, 20); cr.set_source_rgba(1, 1, 1, 0.12 * k); cr.fill()
        f = 0.998 * ease(prog(t, s_at(st, 1), 1.5))
        cr.new_path(); rrect(cr, x0, y0, w * f, h, 20); cr.set_source_rgba(*AMBER, k); cr.fill()
        cr.new_path(); cr.rectangle(x0 + w * 0.998 - 3, y0, 5, h); cr.set_source_rgba(*CYAN, k); cr.fill()
        text(cr, "SUN 99.8%", x0 + 30, y0 + 62, 44, NAVY, HEAD, align="l", alpha=k, spacing=2)
        arrow2(cr, x0 + w - 60, y0 + h + 110, x0 + w - 4, y0 + h + 8, CYAN, ease(prog(t, s_at(st, 1) + 1.6, 0.4)), w=5, head=20)
        text(cr, "EVERYTHING ELSE: 0.2%", x0 + w - 60, y0 + h + 150, 36, CYAN, alpha=ease(prog(t, s_at(st, 1) + 1.6, 0.4)), align="r")
    k3 = on(t, st, 2)
    if k3 > 0:   # orbits held by gravity
        cx, cy = 1460, 760
        for i, r in enumerate((50, 80, 110)):
            cr.new_path(); cr.save(); cr.translate(cx, cy); cr.scale(1, 0.35); cr.arc(0, 0, r * 2, 0, 6.283); cr.restore(); cr.set_source_rgba(*SOFT, 0.5 * k3); cr.set_line_width(2); cr.stroke()
            ang = t * (1.2 - i * 0.3) + i; cr.new_path(); cr.arc(cx + r * 2 * math.cos(ang), cy + r * 0.7 * math.sin(ang), 9, 0, 6.283); cr.set_source_rgba(*CYAN, k3); cr.fill()
        sun_disc(cr, cx, cy, 30, k3, t, gran=False)
        label(cr, "GRAVITY HOLDS THE PLANETS", cx, 900, 32, PINK, k3)

def sc_lighttime(cr, t, st, dur, v):
    title_block(cr, "150 MILLION KM AWAY", 190, t, 80, AMBER)
    sun_disc(cr, 230, 540, 160, 1, t); earth(cr, 1700, 540, 46, 1, t * 0.3, lit_from=(-1, 0))
    k = on(t, st, 1)
    if k > 0:
        T = s_at(st, 1); D = max(4, s_at(st, 2) - T if s_at(st, 2) < 1e8 else dur - T - 0.5)
        p = clamp((t - T) / D)
        for i in range(3):
            y = 520 + i * 20; xe = 400 + 1250 * p
            cr.new_path(); cr.move_to(400, y); cr.line_to(xe, y); cr.set_source_rgba(*SUNC, 0.5); cr.set_line_width(4); cr.stroke()
            glow_circle(cr, xe, y, 26, (1, 1, 0.85), 1)
        sec = int(500 * p); m, s = divmod(sec, 60)
        cr.new_path(); rrect(cr, W / 2 - 200, 650, 400, 140, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
        text(cr, f"{m}:{s:02d}", W / 2, 755, 110, WHITE, HEAD, spacing=6)
        label(cr, "300,000 KM EVERY SECOND", W / 2, 860, 36, CYAN, k)
    k2 = on(t, st, 2)
    if k2 > 0: banner(cr, "YOU SEE THE PAST!", W / 2, 360, PINK, s_at(st, 2) + 0.3, t, 60)

# ---------------- 2: born from a cloud ----------------
def sc_nebula(cr, t, st, dur, v):
    title_block(cr, "4.6 BILLION YEARS AGO", 190, t, 80, AMBER)
    cx, cy = 820, 560
    c = ease_io(prog(t, s_at(st, 1), max(1, s_at(st, 3) - s_at(st, 1) if s_at(st, 3) < 1e8 else 6)))
    nebula_cloud(cr, cx, cy, 330, ease(prog(t, 0, 1.0)), t, collapse=c)
    if on(t, st, 1) > 0 and c < 0.6:   # supernova shock
        p = ease(prog(t, s_at(st, 1), 2.0)); glow_circle(cr, 1650, 300, 60 + 30 * math.sin(t * 8), (1, 1, 0.8), (1 - p) * 0.9)
        for k in range(3):
            rr = 200 + p * 700 + k * 40; cr.new_path(); cr.arc(1650, 300, rr, 2.4, 3.6); cr.set_source_rgba(*CYAN, (1 - p) * (0.7 - k * 0.2)); cr.set_line_width(6); cr.stroke()
        label(cr, "SHOCK WAVE?", 1650, 450, 32, CYAN, (1 - p))
    if c > 0.4:
        k = ease((c - 0.4) / 0.6)
        cr.new_path(); cr.save(); cr.translate(cx, cy); cr.scale(1, 0.18); cr.arc(0, 0, 260, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 0.75, 0.45, 0.35 * k); cr.set_line_width(26); cr.stroke()
        label(cr, "SPINNING DISC", 1500, 560, 36, AMBER, k)
    k4 = on(t, st, 3)
    if k4 > 0:
        for i, (r, col) in enumerate([(140, (0.7, 0.6, 0.5)), (190, (0.9, 0.7, 0.5)), (240, (0.2, 0.5, 0.95)), (300, (0.85, 0.45, 0.3))]):
            ang = t * (1.0 - i * 0.18) + i * 1.7; x, y = cx + r * math.cos(ang), cy + r * 0.18 * math.sin(ang)
            cr.new_path(); cr.arc(x, y, 10 + i * 2, 0, 6.283); cr.set_source_rgba(*col, k4); cr.fill()
        label(cr, "PLANETS FORM FROM THE LEFTOVERS", 1500, 680, 32, CYAN, k4)

def sc_composition(cr, t, st, dur, v):
    title_block(cr, "WHAT IS THE SUN MADE OF?", 190, t, 80, AMBER)
    cx, cy, R = 640, 580, 280; parts = [(0.73, "HYDROGEN 73%", CYAN), (0.25, "HELIUM 25%", AMBER), (0.02, "OTHER 2%", PINK)]
    a0 = -math.pi / 2; total = ease(prog(t, 0.3, 1.5))
    for i, (f, lab, col) in enumerate(parts):
        k = on(t, st, 0 if i < 2 else 1) if i < 2 else on(t, st, 1)
        if i == 1: k = ease(prog(t, s_at(st, 0) + 3.0, 0.6))
        sweep = 2 * math.pi * f * total
        if k > 0:
            cr.new_path(); cr.move_to(cx, cy); cr.arc(cx, cy, R, a0, a0 + sweep); cr.close_path(); cr.set_source_rgba(*col, 0.9 * k); cr.fill()
            cr.new_path(); cr.move_to(cx, cy); cr.arc(cx, cy, R, a0, a0 + sweep); cr.close_path(); cr.set_source_rgba(*NAVY, k); cr.set_line_width(5); cr.stroke()
            pill(cr, lab, 1350, 420 + i * 130, 46, NAVY, col, k)
        a0 += sweep
    cr.new_path(); cr.arc(cx, cy, R * 0.42, 0, 6.283); cr.set_source_rgba(0.04, 0.06, 0.16, 1); cr.fill()
    proton(cr, cx, cy, 44, 1)
    k3 = on(t, st, 1)
    if k3 > 0: text(cr, "oxygen, carbon, neon, iron...", 1350, 760, 36, SOFT, alpha=k3)
    if on(t, st, 2) > 0: banner(cr, "HYDROGEN IS THE FUEL", 1350, 870, AMBER, s_at(st, 2) + 0.2, t, 50, rot=0)

# ---------------- 3: furnace ----------------
def sc_layers(cr, t, st, dur, v):
    hi = v.get("hi")
    heads = {"core": "THE CORE", "radiative": "THE RADIATIVE ZONE", "convective": "THE CONVECTION ZONE"}
    title_block(cr, heads.get(hi, "INSIDE THE SUN"), 180, t, 80, AMBER)
    cx, cy, R = 700, 600, 360
    sun_cutaway(cr, cx, cy, R * back(prog(t, 0, 0.7)), 1, t, hi=hi, cut=(-1.25, 0.35),
                labels={"core": (1350, 330), "radiative": (1350, 440), "convective": (1350, 550), "photosphere": (1350, 660)} if t > 0.8 else None)
    if hi == "core":
        k = on(t, st, 1)
        if k > 0:
            thermometer(cr, 1700, 820, 330, ease(prog(t, s_at(st, 1), 1.5)), (1, 0.45, 0.3), k)
            label(cr, "15 MILLION °C", 1450, 800, 40, PINK, k)
            label(cr, "150x DENSER THAN WATER", 1450, 880, 32, CYAN, ease(prog(t, s_at(st, 1) + 3.5, 0.4)))
    if hi == "radiative": label(cr, "ENERGY TRAVELS AS LIGHT", 1450, 800, 38, CYAN, on(t, st, 0) * ease(prog(t, 3, 0.5)))

def sc_fusion(cr, t, st, dur, v):
    title_block(cr, "NUCLEAR FUSION", 180, t, 84, AMBER)
    glow_circle(cr, W / 2, 560, 700, (1, 0.6, 0.2), 0.18)
    k1, k2, k3 = on(t, st, 1), on(t, st, 2), on(t, st, 3)
    rnd = random.Random(5)
    if k3 <= 0:
        # hot plasma: bare protons whizzing, electrons stripped away
        for i in range(26):
            x0, y0 = rnd.uniform(200, 1720), rnd.uniform(320, 860); vx, vy = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
            x = 200 + (x0 - 200 + vx * t * 160) % 1520; y = 320 + (y0 - 320 + vy * t * 100) % 540
            if k1 > 0 and i < 2: continue
            proton(cr, x, y, 18, 0.85 * (1 - 0.6 * k2))
            if i < 12 and k1 <= 0:
                ex, ey = x + 40 * math.cos(t * 5 + i), y + 40 * math.sin(t * 5 + i)
                cr.new_path(); cr.arc(ex, ey, 6, 0, 6.283); cr.set_source_rgba(*CYAN, 0.9 * (1 - ease(prog(t, 2.0, 2.0)))); cr.fill()
        if k1 <= 0: label(cr, "ELECTRONS STRIPPED AWAY", W / 2, 900, 36, CYAN, ease(prog(t, 1.5, 0.4)))
        if k1 > 0:
            # two protons approach; repel (k1) then fuse (k2)
            T = s_at(st, 1); p = prog(t, T, 3.0)
            if k2 <= 0:
                d = 380 - 260 * math.sin(p * math.pi) if p < 1 else 380
                proton(cr, W / 2 - d, 590, 44, 1); proton(cr, W / 2 + d, 590, 44, 1)
                if d < 200:
                    arrow2(cr, W / 2 - d - 60, 520, W / 2 - d - 160, 520, PINK, 1, w=6, head=20); arrow2(cr, W / 2 + d + 60, 520, W / 2 + d + 160, 520, PINK, 1, w=6, head=20)
                label(cr, "LIKE CHARGES REPEL", W / 2, 820, 40, PINK, k1)
            else:
                T2 = s_at(st, 2); p2 = prog(t, T2, 1.6); d = 380 * (1 - ease_io(p2))
                if p2 < 1: proton(cr, W / 2 - d - 20, 590, 44, 1); proton(cr, W / 2 + d + 20, 590, 44, 1)
                else:
                    f = ease(prog(t, T2 + 1.6, 0.8)); glow_circle(cr, W / 2, 590, 300 * f, (1, 1, 0.8), 0.9 * (1 - f))
                    proton(cr, W / 2 - 28, 590, 40, 1); neutron(cr, W / 2 + 28, 590, 40, 1)
                    label(cr, "FUSION!", W / 2, 820, 48, AMBER, f)
    else:
        # proton-proton chain: 4 protons -> helium
        T = s_at(st, 3); p = ease_io(prog(t, T, 3.0))
        pts = [(-1, -1), (1, -1), (-1, 1), (1, 1)]
        for i, (sx, sy) in enumerate(pts):
            x = 560 + sx * 170 * (1 - p); y = 570 + sy * 170 * (1 - p)
            if p < 1: proton(cr, x, y, 40, 1)
        text(cr, "4 HYDROGEN NUCLEI", 560, 860, 42, WHITE, HEAD, spacing=2, alpha=1)
        arrow2(cr, 820, 570, 1060, 570, AMBER, 1, w=10, head=34)
        f = ease(prog(t, T + 3.0, 0.8))
        if f > 0:
            helium(cr, 1340, 570, 70 * back(f), 1, t); text(cr, "1 HELIUM NUCLEUS", 1340, 860, 42, AMBER, HEAD, spacing=2, alpha=f)
            for k in range(3): gamma(cr, 1420, 520 - k * 40, 1760, 380 - k * 80, f, t + k)
        label(cr, "THE PROTON-PROTON CHAIN", W / 2, 320, 38, CYAN, ease(prog(t, T, 0.4)))

def sc_emc2(cr, t, st, dur, v):
    title_block(cr, "WHERE DOES THE ENERGY COME FROM?", 180, t, 72, AMBER)
    # scales: 4 protons vs helium, helium side lighter
    p = ease(prog(t, 0.8, 1.5)); tilt = 0.12 * p
    px, py = 560, 470
    cr.new_path(); cr.move_to(px, py); cr.line_to(px - 40, 760); cr.line_to(px + 40, 760); cr.close_path(); cr.set_source_rgb(*SOFT); cr.fill()
    lx, ly = px - 300 * math.cos(tilt), py + 300 * math.sin(tilt); rx, ry = px + 300 * math.cos(tilt), py - 300 * math.sin(tilt)
    cr.new_path(); cr.move_to(lx, ly); cr.line_to(rx, ry); cr.set_source_rgb(*SOFT); cr.set_line_width(10); cr.stroke()
    for (x, y) in ((lx, ly), (rx, ry)):
        cr.new_path(); cr.move_to(x - 100, y + 120); cr.line_to(x + 100, y + 120); cr.set_line_width(8); cr.stroke()
        cr.new_path(); cr.move_to(x, y); cr.line_to(x - 90, y + 120); cr.move_to(x, y); cr.line_to(x + 90, y + 120); cr.set_line_width(3); cr.stroke()
    for i in range(4): proton(cr, lx - 66 + i * 44, ly + 92, 21, 1, sign=False)
    helium(cr, rx, ry + 80, 36, 1, t)
    label(cr, "4 PROTONS", lx, ly + 190, 32, PINK, 1); label(cr, "HELIUM", rx, ry + 190, 32, AMBER, 1)
    label(cr, "0.7% OF THE MASS IS MISSING", px, 880, 38, CYAN, ease(prog(t, 3.0, 0.5)))
    k = on(t, st, 1)
    if k > 0:
        b = back(prog(t, s_at(st, 1), 0.6)); cr.save(); cr.translate(1400, 520); cr.scale(b, b)
        cr.new_path(); rrect(cr, -330, -130, 660, 200, 40); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill_preserve(); cr.set_source_rgba(*AMBER, 0.9); cr.set_line_width(5); cr.stroke()
        cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(130)
        text(cr, "E = mc²", 0, 20, 130, WHITE, BODY); cr.restore()
    if on(t, st, 2) > 0:
        label(cr, "c = THE SPEED OF LIGHT (HUGE!)", 1400, 700, 34, CYAN, on(t, st, 2))
        glow_circle(cr, 1400, 520, 420 * on(t, st, 2), (1, 0.9, 0.5), 0.25)
    if on(t, st, 3) > 0:
        label(cr, "600 MILLION TONNES OF HYDROGEN / SECOND", 1400, 790, 30, AMBER, on(t, st, 3))
        label(cr, "4 MILLION TONNES BECOME ENERGY", 1400, 870, 30, PINK, ease(prog(t, s_at(st, 3) + 3.5, 0.4)))

_old_tl = L.SCENES["timeline"]
def sc_timeline(cr, t, st, dur, v):
    if len(st) == len(v["items"]) + 1: st = st[1:]
    return _old_tl(cr, t, st, dur, v)

# ---------------- 4: journey out ----------------
def _walk(seed, n, step, R):
    rnd = random.Random(seed); x = y = 0.0; pts = [(0, 0)]
    for i in range(n):
        ang = rnd.uniform(0, 6.283); x += step * math.cos(ang) + step * 0.18; y += step * math.sin(ang)
        y = max(-R, min(R, y)); pts.append((x, y))
    return pts

def sc_randomwalk(cr, t, st, dur, v):
    title_block(cr, "A RANDOM WALK", 180, t, 84, AMBER)
    x0, y0, w, h = 180, 300, 1560, 520
    g = cairo.LinearGradient(x0, 0, x0 + w, 0); g.add_color_stop_rgba(0, *CORE, 0.35); g.add_color_stop_rgba(1, *RADC, 0.2)
    cr.new_path(); rrect(cr, x0, y0, w, h, 30); cr.set_source(g); cr.fill()
    text(cr, "CORE", x0 + 60, y0 + h + 50, 36, CORE, HEAD, spacing=2); text(cr, "OUTWARDS", x0 + w - 60, y0 + h + 50, 36, RADC, HEAD, align="r", spacing=2)
    rnd = random.Random(1)
    for i in range(160):
        cr.new_path(); cr.arc(x0 + rnd.uniform(20, w - 20), y0 + rnd.uniform(20, h - 20), 5, 0, 6.283); cr.set_source_rgba(*PROTON, 0.45); cr.fill()
    pts = _walk(3, 900, 16, h / 2 - 30)
    T = s_at(st, 1); n = int(len(pts) * clamp((t - T + 0.5) / max(6, dur - T - 1))) if t > T - 0.5 else 0
    cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 30); cr.clip()
    if n > 1:
        cr.new_path(); cr.move_to(x0 + 30 + pts[0][0], y0 + h / 2 + pts[0][1])
        for (px, py) in pts[1:n]: cr.line_to(x0 + 30 + px * 1.0, y0 + h / 2 + py)
        cr.set_source_rgba(1, 1, 0.75, 0.75); cr.set_line_width(2.5); cr.stroke()
        hx, hy = pts[n - 1]; glow_circle(cr, x0 + 30 + hx, y0 + h / 2 + hy, 26, (1, 1, 0.8), 1)
    cr.restore()
    if t < T:
        for k in range(3): gamma(cr, x0 + 80, y0 + 140 + k * 120, x0 + 330, y0 + 140 + k * 120, ease(prog(t, 0.5, 0.5)), t + k)
        label(cr, "GAMMA RAYS AND X-RAYS", W / 2, 940 - 40, 36, CYAN, ease(prog(t, 0.8, 0.4)))
    if on(t, st, 2) > 0: banner(cr, "ABOUT 170,000 YEARS", W / 2, 900, PINK, s_at(st, 2) + 4.0, t, 50, rot=0)

def sc_convection(cr, t, st, dur, v):
    title_block(cr, "THE CONVECTION ZONE", 180, t, 84, AMBER)
    # left: cutaway highlight; right: boiling-soup cells
    sun_cutaway(cr, 470, 590, 300 * back(prog(t, 0, 0.7)), 1, t, hi="convective", cut=(-1.25, 0.35))
    label(cr, "70% OF THE WAY OUT", 470, 940 - 30, 34, CYAN, ease(prog(t, 0.8, 0.4)))
    k = on(t, st, 1)
    x0, y0, w, h = 940, 300, 860, 520
    if k > 0:
        cr.new_path(); rrect(cr, x0, y0, w, h, 30); cr.set_source_rgba(0.5, 0.18, 0.05, 0.6 * k); cr.fill()
        cr.new_path(); cr.rectangle(x0, y0 - 4, w, 12); cr.set_source_rgba(1, 0.85, 0.5, k); cr.fill()
        text(cr, "SURFACE", x0 + w / 2, y0 - 22, 30, (1, 0.85, 0.5), HEAD, spacing=2, alpha=k)
        for c in range(4):
            cx = x0 + w * (c + 0.5) / 4; cy = y0 + h / 2; rx, ry = w / 8 - 15, h / 2 - 40
            d = 1 if c % 2 == 0 else -1
            cr.new_path(); cr.save(); cr.translate(cx, cy); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 1, 1, 0.25 * k); cr.set_line_width(3); cr.stroke()
            for j in range(6):
                ph = (t * 0.25 * d + j / 6) % 1; ang = ph * 6.283
                px, py = cx + rx * math.sin(ang), cy - ry * math.cos(ang)
                hot = 0.5 + 0.5 * math.sin(ang * d)
                col = (1, 0.55 + 0.4 * (1 - (py - y0) / h) * 0 + 0.3 * (py - y0) / h, 0.2 + 0.4 * (py - y0) / h)
                hot = (py - y0) / h
                glow_circle(cr, px, py, 26, (1, 0.45 + 0.5 * hot, 0.15 + 0.6 * hot), k)
        arrow2(cr, x0 + w / 8, y0 + h - 60, x0 + w / 8, y0 + 90, (1, 0.95, 0.7), k, w=6)
        text(cr, "HOT RISES", x0 + w / 8, y0 + h + 50, 30, (1, 0.95, 0.7), HEAD, alpha=k)
        arrow2(cr, x0 + 3 * w / 8 + 0, y0 + 90, x0 + 3 * w / 8, y0 + h - 60, (0.95, 0.45, 0.15), k, w=6)
        text(cr, "COOL SINKS", x0 + 3 * w / 8, y0 + h + 50, 30, (0.95, 0.55, 0.25), HEAD, alpha=k)
    if on(t, st, 2) > 0: banner(cr, "MUCH FASTER!", 1590, 905, GREEN, s_at(st, 2) + 0.3, t, 50, rot=0)

# ---------------- 5: surface ----------------
def sc_granules(cr, t, st, dur, v):
    title_block(cr, "THE PHOTOSPHERE", 180, t, 84, AMBER)
    sun_disc(cr, 420, 590, 270, 1, t)
    k = on(t, st, 2)
    a0 = ease(prog(t, 0.6, 0.5))
    label(cr, "ONLY ABOUT 400 KM THICK", 420, 920, 34, CYAN, a0 * (1 - k))
    if on(t, st, 1) > 0 and k <= 0:
        thermometer(cr, 1300, 820, 380, 0.42 * ease(prog(t, s_at(st, 1), 1.2)), (1, 0.7, 0.2), on(t, st, 1))
        label(cr, "ABOUT 5,500 °C", 1300, 340, 46, AMBER, on(t, st, 1))
        for i in range(5): photon_ray(cr, 700, 450 + i * 70, 1150, 300 + i * 110, SUNC, on(t, st, 1) * 0.8, t + i * 0.2, n=3, width=3)
    if k > 0:
        # zoom box
        bx, by, bw, bh = 880, 290, 900, 560
        cr.new_path(); cr.move_to(470, 540); cr.line_to(bx, by); cr.move_to(470, 600); cr.line_to(bx, by + bh); cr.set_source_rgba(1, 1, 1, 0.5 * k); cr.set_line_width(2); cr.stroke()
        cr.new_path(); cr.rectangle(445, 545, 50, 50); cr.set_source_rgba(1, 1, 1, k); cr.set_line_width(3); cr.stroke()
        granule_field(cr, bx, by, bw, bh, k, t, cell=95)
        cr.new_path(); rrect(cr, bx, by, bw, bh, 30); cr.set_source_rgba(1, 1, 1, k); cr.set_line_width(4); cr.stroke()
        label(cr, "GRANULES: ~1,000 KM ACROSS", bx + bw / 2, by + bh + 50, 34, AMBER, ease(prog(t, s_at(st, 2) + 2.5, 0.4)))
    if on(t, st, 3) > 0: banner(cr, "EACH LASTS ~10 MINUTES", 1330, 240, PINK, s_at(st, 3) + 0.3, t, 44, rot=0)

def sc_sunspots(cr, t, st, dur, v):
    title_block(cr, "SUNSPOTS", 180, t, 84, AMBER)
    sp = [(0.3, -0.5, 0.045), (0.25, -0.38, 0.03), (-0.28, 0.25, 0.04), (-0.2, 0.4, 0.025)]
    sun_disc(cr, 560, 590, 330, 1, t, spots=sp if t > 0.6 else [], rot=0.008 * t)
    k = on(t, st, 1)
    if k > 0:
        thermometer(cr, 1250, 800, 380, 0.65, (1, 0.75, 0.25), k, label="SURFACE", value="5,500 °C", size=34)
        thermometer(cr, 1560, 800, 380, 0.45, (0.8, 0.35, 0.15), k, label="SUNSPOT", value="~4,000 °C", size=34)
    k2 = on(t, st, 2)
    if k2 > 0:
        # magnetic loops above a spot pair
        sx, sy = 560 - 330 * 0.42, 590 - 330 * 0.28
        for j in range(4):
            cr.new_path(); cr.move_to(sx - 40 - j * 10, sy); cr.curve_to(sx - 40 - j * 10, sy - 120 - j * 40, sx + 90 + j * 10, sy - 120 - j * 40, sx + 90 + j * 10, sy)
            cr.set_source_rgba(*CYAN, k2 * (0.9 - j * 0.15)); cr.set_line_width(4); cr.stroke()
        label(cr, "MAGNETIC FIELDS", sx + 30, sy - 230, 32, CYAN, k2)
        e = ease(prog(t, s_at(st, 2) + 4.0, 0.5))
        if e > 0:
            ex_, ey_ = 560 + 120, 590 + 200
            earth(cr, ex_, ey_, 330 / 109, e, 0, atmo=0)
            cr.new_path(); cr.arc(ex_, ey_, 22, 0, 6.283); cr.set_source_rgba(1, 1, 1, e); cr.set_line_width(3); cr.stroke()
            label(cr, "EARTH (TO SCALE)", ex_, ey_ + 60, 28, CYAN, e)

def sc_cycle(cr, t, st, dur, v):
    title_block(cr, "THE 11-YEAR CYCLE", 180, t, 84, AMBER)
    x0, y0, w, h = 160, 330, 980, 460
    cr.new_path(); cr.move_to(x0, y0); cr.line_to(x0, y0 + h); cr.line_to(x0 + w, y0 + h); cr.set_source_rgba(*SOFT, 0.8); cr.set_line_width(4); cr.stroke()
    text(cr, "SUNSPOTS", x0 - 20, y0 - 20, 28, SOFT, HEAD, align="l", spacing=2)
    yrs = 33; p = ease(prog(t, 0.3, 3.0)); cr.new_path()
    for i in range(int(w * p)):
        yr = i / w * yrs; val = abs(math.sin(math.pi * yr / 11)) ** 1.6 * (0.85 + 0.15 * math.sin(yr * 3.3))
        (cr.move_to if i == 0 else cr.line_to)(x0 + i, y0 + h - val * (h - 40))
    cr.set_source_rgba(*AMBER, 1); cr.set_line_width(5); cr.stroke()
    for c in range(4):
        x = x0 + c * 11 / yrs * w
        cr.new_path(); cr.move_to(x, y0 + h); cr.line_to(x, y0 + h + 15); cr.set_source_rgba(*SOFT, 1); cr.set_line_width(3); cr.stroke()
        text(cr, f"{c * 11} YRS", x, y0 + h + 50, 28, SOFT, alpha=p)
    k = on(t, st, 1)
    if k > 0:
        for c in range(3):
            x = x0 + (c + 0.5) * 11 / yrs * w; glow_circle(cr, x, y0 + 40, 50, AMBER, 0.6 * k)
        label(cr, "SOLAR MAXIMUM", x0 + 16.5 / yrs * w, y0 + h + 110, 30, PINK, k)
    k2 = on(t, st, 2)
    if k2 > 0:
        cx, cy, R = 1520, 560, 240
        sun_disc(cr, cx, cy, R, k2, t, spots=[(0.0, -1.0, 0.06), (0.75, -1.0, 0.05)], rot=(t - s_at(st, 2)) * 0.5, gran=True)
        cr.new_path(); cr.move_to(cx - R, cy); cr.line_to(cx + R, cy); cr.set_source_rgba(1, 1, 1, 0.3 * k2); cr.set_line_width(2); cr.stroke()
        label(cr, "EQUATOR: 25 DAYS", cx, cy + R + 60, 32, AMBER, k2)
        label(cr, "POLES: ABOUT 36 DAYS", cx, cy + R + 130, 32, CYAN, ease(prog(t, s_at(st, 2) + 4, 0.4)))

# ---------------- 6: atmosphere ----------------
def sc_eclipse(cr, t, st, dur, v):
    title_block(cr, "THE SUN'S ATMOSPHERE", 180, t, 84, AMBER)
    cx, cy, R = 960, 580, 220
    k2 = on(t, st, 2); cover = ease_io(prog(t, s_at(st, 2), 3.0))
    if k2 <= 0:
        corona(cr, cx, cy, R, on(t, st, 1), t)
        sun_disc(cr, cx, cy, R, 1, t, glow=True)
        cr.new_path(); cr.arc(cx, cy, R * 1.05, 0, 6.283); cr.set_source_rgba(*CHROMO, 0.9 * ease(prog(t, 0.5, 0.6))); cr.set_line_width(14); cr.stroke()
        label(cr, "CHROMOSPHERE", cx - 470, cy - 160, 34, PINK, ease(prog(t, 1.0, 0.4)))
        label(cr, "CORONA", cx + 460, cy - 200, 34, (0.95, 0.95, 1.0), on(t, st, 1))
    else:
        dark = cover
        cr.new_path(); cr.rectangle(0, 240, W, H - 240); cr.set_source_rgba(0, 0, 0.02, 0.75 * dark); cr.fill()
        corona(cr, cx, cy, R, 0.4 + 0.6 * dark, t)
        sun_disc(cr, cx, cy, R, 1 - 0.9 * dark, t, glow=False)
        if dark > 0.85:
            cr.new_path(); cr.arc(cx, cy, R * 1.02, 0, 6.283); cr.set_source_rgba(*CHROMO, 0.9); cr.set_line_width(8); cr.stroke()
            prominence(cr, cx - R * 0.7, cy - R * 0.72, 70, 30, 0.9, t, width=8)
        mx = cx + (1 - cover) * 520
        cr.new_path(); cr.arc(mx, cy, R * 1.01, 0, 6.283); cr.set_source_rgb(0.02, 0.02, 0.04); cr.fill()
        label(cr, "TOTAL SOLAR ECLIPSE", cx, 900, 40, AMBER, ease(prog(t, s_at(st, 2) + 3.0, 0.5)))

def sc_coronaheat(cr, t, st, dur, v):
    title_block(cr, "THE CORONA MYSTERY", 180, t, 84, AMBER)
    sun_disc(cr, 260, 560, 200, 1, t); corona(cr, 260, 560, 200, 0.6, t)
    k = on(t, st, 1)
    thermometer(cr, 950, 820, 420, 0.22 if k <= 0 else 0.22, (1, 0.7, 0.2), 1, label="SURFACE", value="5,500 °C", size=34)
    thermometer(cr, 1300, 820, 420, (0.15 if k <= 0 else 0.15 + 0.85 * ease(prog(t, s_at(st, 1), 1.6))), (1, 0.3, 0.4), 1, label="CORONA",
                value="1,000,000+ °C" if k > 0 else "?", size=34)
    if k <= 0: label(cr, "FARTHER FROM THE CORE...", 1125, 260 + 40, 34, CYAN, ease(prog(t, 2.5, 0.4)))
    k2 = on(t, st, 2)
    if k2 > 0:
        # campfire icon
        fx, fy = 1640, 760
        for i in range(3):
            fl = 1 + 0.1 * math.sin(t * 9 + i)
            cr.new_path(); cr.move_to(fx - 50 + i * 50, fy); cr.curve_to(fx - 80 + i * 50, fy - 80 * fl, fx - 20 + i * 50, fy - 120 * fl, fx - 50 + i * 50 + 10, fy - 160 * fl)
            cr.curve_to(fx + i * 50, fy - 90 * fl, fx - 10 + i * 50, fy - 50, fx - 50 + i * 50 + 30, fy); cr.close_path()
            cr.set_source_rgba(1, 0.5 + 0.2 * i, 0.15, k2); cr.fill()
        cr.new_path(); cr.move_to(fx - 110, fy + 10); cr.line_to(fx + 130, fy - 10); cr.move_to(fx - 110, fy - 10); cr.line_to(fx + 130, fy + 10)
        cr.set_source_rgba(0.45, 0.28, 0.15, k2); cr.set_line_width(16); cr.stroke()
        label(cr, "STILL BEING STUDIED", 1640, 880, 32, PINK, ease(prog(t, s_at(st, 2) + 4.5, 0.4)))

# ---------------- 7: storms ----------------
def sc_flare(cr, t, st, dur, v):
    title_block(cr, "SOLAR STORMS", 180, t, 84, AMBER)
    cx, cy, R = 420, 600, 300
    corona(cr, cx, cy, R, 0.5, t); sun_disc(cr, cx, cy, R, 1, t, spots=[(0.2, 0.6, 0.05)])
    # twisting field lines that snap
    ax, ay = cx + R * 0.82, cy - R * 0.45
    tw = ease(prog(t, 0.5, 3.0)); snap = on(t, st, 0) * prog(t, 5.0, 0.4)
    for j in range(4):
        h_ = 80 + j * 40 + 30 * tw * math.sin(t * 3 + j)
        cr.new_path(); cr.move_to(ax - 40 - j * 12, ay + 20); cr.curve_to(ax - 40 + 60 * tw, ay - h_, ax + 140, ay - h_ * (1 - 0.4 * tw), ax + 60 + j * 12, ay + 70)
        cr.set_source_rgba(*CYAN, 0.8 * (1 - snap)); cr.set_line_width(4); cr.stroke()
    k1 = on(t, st, 1)
    if k1 > 0 or snap > 0:
        f = max(snap, k1); fl = 0.5 + 0.5 * math.sin(t * 12)
        glow_circle(cr, ax + 40, ay - 40, 320 * f, (1, 1, 0.9), (0.7 + 0.3 * fl) * f); glow_circle(cr, ax + 40, ay - 40, 90 * f, (1, 1, 1), f)
        label(cr, "SOLAR FLARE", ax + 40, ay - 230, 40, AMBER, k1)
    k2 = on(t, st, 2)
    if k2 > 0:
        p = prog(t, s_at(st, 2), 5.0); x = ax + 60 + p * 1100; r = 80 + p * 280
        cr.new_path(); cr.save(); cr.translate(x, ay + 40); cr.scale(0.6, 1); cr.arc(0, 0, r, -1.3, 1.3); cr.restore()
        cr.set_source_rgba(1, 0.55, 0.3, 0.75 * (1 - 0.6 * p)); cr.set_line_width(26); cr.stroke()
        glow_circle(cr, x - 20, ay + 40, r, (1, 0.6, 0.35), 0.3 * (1 - p))
        label(cr, "CORONAL MASS EJECTION", 1350, 880, 38, PINK, k2)

def sc_magneto(cr, t, st, dur, v):
    title_block(cr, "THE SOLAR WIND", 180, t, 84, AMBER)
    sun_disc(cr, -60, 580, 300, 1, t, glow=True)
    ex, ey, er = 1250, 580, 80
    k1 = on(t, st, 1); k2 = on(t, st, 2)
    rnd = random.Random(8)
    for i in range(60):
        y0 = rnd.uniform(300, 860); ph = (t * 0.35 + rnd.random()) % 1; x = 260 + ph * 1650; y = y0
        if k1 > 0 and x > ex - 420:   # deflect around the shield
            dy = y0 - ey; s = 1 if dy >= 0 else -1; push = max(0, 300 - abs(dy)) * clamp((x - (ex - 420)) / 220) * k1
            y = y0 + s * push
        if k2 > 0 and i % 7 == 0 and x > ex - 420:  # funnel to poles
            q = clamp((x - (ex - 420)) / 380); y = y0 + (ey - 1.0 * er - y0) * q if y0 < ey else y0 + (ey + 1.0 * er - y0) * q
            x = ex - 420 + (x - (ex - 420)) * (1 - 0.6 * q)
        cr.new_path(); cr.arc(x, y, 5, 0, 6.283); cr.set_source_rgba(1, 0.8, 0.4, 0.85); cr.fill()
    label(cr, "ABOUT 400 KM PER SECOND", 620, 920, 34, AMBER, ease(prog(t, 2.0, 0.4)))
    if k1 > 0:
        field_lines(cr, ex, ey, er, k1, t, squash=0.6)
        label(cr, "EARTH'S MAGNETIC SHIELD", ex + 150, 260 + 30, 34, CYAN, k1)
    earth(cr, ex, ey, er, 1, t * 0.2, lit_from=(-1, 0))
    if k2 > 0:
        for s in (-1, 1):
            cr.save(); cr.translate(ex, ey + s * er * 0.92); cr.scale(1, 0.35)
            glow_circle(cr, 0, 0, 60, AUR, 0.9 * k2 * (0.7 + 0.3 * math.sin(t * 4))); cr.restore()
        aurora(cr, 1450, 880, 420, 140, k2, t)
        label(cr, "AURORAS", 1660, 690, 36, GREEN, k2)

def sc_probe(cr, t, st, dur, v):
    title_block(cr, "THE PARKER SOLAR PROBE", 180, t, 80, AMBER)
    corona(cr, -40, 580, 330, 0.8, t); sun_disc(cr, -40, 580, 330, 1, t)
    k3 = on(t, st, 2); px = 1400 - 600 * ease_io(prog(t, s_at(st, 2), 3.0))
    heat = ease(prog(t, s_at(st, 1), 1.0)) * (0.5 + 0.5 * k3)
    probe(cr, px, 560 + 10 * math.sin(t), 1.5, ease(prog(t, 0, 0.6)), t, heat=heat, facing=-1)
    label(cr, "LAUNCHED 2018", 1400, 860, 34, CYAN, ease(prog(t, 0.8, 0.4)) * (1 - on(t, st, 1)))
    if on(t, st, 1) > 0 and k3 <= 0:
        label(cr, "HEAT SHIELD", 1400 - 160, 330, 34, PINK, on(t, st, 1))
        label(cr, "INSTRUMENTS STAY COOL", 1400 + 120, 790, 30, GREEN, ease(prog(t, s_at(st, 1) + 2.5, 0.4)))
    if k3 > 0:
        label(cr, "24 DEC 2024: 6.1 MILLION KM", 1350, 860, 38, AMBER, k3)
    k4 = on(t, st, 3)
    if k4 > 0:
        for i in range(6):
            yy = 470 + i * 36; cr.new_path(); cr.move_to(px + 120, yy); cr.line_to(px + 300 + 120 * ((t * 3 + i) % 1), yy)
            cr.set_source_rgba(1, 1, 1, 0.5 * k4); cr.set_line_width(3); cr.stroke()
        banner(cr, "690,000 KM/H", 1450, 330, PINK, s_at(st, 3) + 0.3, t, 60, rot=0)
    if on(t, st, 4) > 0: label(cr, "FLYING THROUGH THE CORONA", 1350, 940 - 20, 32, CYAN, on(t, st, 4))

# ---------------- 9: future ----------------
def sc_lifecycle(cr, t, st, dur, v):
    title_block(cr, "THE SUN'S FUTURE", 180, t, 84, AMBER)
    k = step_of(t, st)
    cx, cy = 960, 580
    # orbits of Mercury, Venus, Earth
    for f, col in ((0.39, (0.75, 0.65, 0.55)), (0.72, (0.9, 0.75, 0.5)), (1.0, (0.2, 0.5, 0.95))):
        r = f * 330; cr.new_path(); cr.save(); cr.translate(cx, cy); cr.scale(1, 0.4); cr.arc(0, 0, r, 0, 6.283); cr.restore()
        cr.set_source_rgba(*SOFT, 0.35); cr.set_line_width(2); cr.stroke()
        ang = t * 0.4 / f + f * 5; cr.new_path(); cr.arc(cx + r * math.cos(ang), cy + r * 0.4 * math.sin(ang), 8 + 4 * f, 0, 6.283); cr.set_source_rgba(*col, 1); cr.fill()
    g = ease_io(prog(t, s_at(st, 2), 3.0)); shed = ease(prog(t, s_at(st, 3), 2.0)); wd = ease(prog(t, s_at(st, 4), 1.0))
    if shed > 0: planetary_nebula(cr, cx, cy, 250 + 200 * shed, shed * (1 - 0.3 * wd), t)
    if g > 0 and shed < 1: red_giant(cr, cx, cy, (40 + 320 * g) * (1 - shed), (1 - shed), t)
    if g < 1: sun_disc(cr, cx, cy, 40 * (1 + 0.15 * on(t, st, 1)), 1 - g, t, gran=False)
    if wd > 0: white_dwarf(cr, cx, cy, 10, wd)
    stages = ["NOW: 4.6 BILLION YEARS OLD", "GROWING BRIGHTER", "RED GIANT", "PLANETARY NEBULA", "WHITE DWARF"]
    if k < len(stages): label(cr, stages[k], cx, 900, 42, [AMBER, AMBER, (1, 0.55, 0.4), CYAN, WHITE][k], ease(prog(t, s_at(st, k), 0.4)))
    if k == 0: label(cr, "ABOUT 5 BILLION YEARS LEFT", cx, 300, 34, CYAN, ease(prog(t, 3.0, 0.4)))

def sc_sunrise(cr, t, st, dur, v):
    p = ease_io(prog(t, 0, dur * 0.8))
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.1, 0.15, 0.35, p * 0.9); g.add_color_stop_rgba(0.7, 1, 0.55, 0.3, p * 0.8); g.add_color_stop_rgba(1, 1, 0.75, 0.4, p)
    cr.new_path(); cr.rectangle(0, 0, W, H); cr.set_source(g); cr.fill()
    sy = 980 - 380 * p
    sun_disc(cr, W / 2, sy, 170, 1, t)
    cr.new_path(); cr.move_to(0, 820); cr.curve_to(500, 740, 1300, 800, W, 760); cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(0.05, 0.06, 0.12); cr.fill()
    cr.save(); cr.translate(700, 790); cr.set_source_rgb(0.05, 0.06, 0.12)
    cr.new_path(); cr.arc(0, -80, 28, 0, 6.283); cr.fill(); cr.new_path(); rrect(cr, -32, -55, 64, 120, 28); cr.fill(); cr.restore()
    for i in range(8): photon_ray(cr, W / 2, sy, 700 + (i - 4) * 30, 700, SUNC, 0.6 * p, t + i * 0.1, n=3, width=3, line=0.1)
    text(cr, "FROM THE HEART OF A STAR... TO YOU", W / 2, 230, 70, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 1.5, 0.8)))

L.SCENES.update(title=sc_title, timeline=sc_timeline, scale=sc_scale, massbar=sc_massbar, lighttime=sc_lighttime, nebula=sc_nebula,
                composition=sc_composition, layers=sc_layers, fusion=sc_fusion, emc2=sc_emc2, randomwalk=sc_randomwalk, convection=sc_convection,
                granules=sc_granules, sunspots=sc_sunspots, cycle=sc_cycle, eclipse=sc_eclipse, coronaheat=sc_coronaheat, flare=sc_flare,
                magneto=sc_magneto, probe=sc_probe, lifecycle=sc_lifecycle, sunrise=sc_sunrise)
