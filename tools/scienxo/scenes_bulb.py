"""Extra 16:9 scenes for Long #4 (the light bulb). Import after long. Reusable: darkness, arc, filament, heatcolor, vacuum,
materials, grid, rivals, tungsten, efficiency, led, centennial; title icon "bulb"; count override (LED bulb)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from engine import ease_io
import cairocffi as cairo
from bulb_parts import bulb, led_bulb, candle, gas_lamp, electrons_on_path, heat_rgb, OXY, METAL, METAL_D

RED = (0.95, 0.3, 0.25)

def k_of(t, st): return step_of(t, st)
def s_at(st, i): return st[i] if i < len(st) else 1e9

_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "bulb": return _old_title(cr, t, st, dur, v)
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1; cr.new_path(); cr.arc(520, 500, 220 + ph * 330, 0, 6.283)
        cr.set_source_rgba(*AMBER, 0.35 * (1 - ph)); cr.set_line_width(6); cr.stroke()
    s = back(prog(t, 0, 0.7)); bulb(cr, 520, 440, 2.2 * s, heat=0.15 + 0.85 * ease(prog(t, 0.6, 1.5)), t=t)
    a = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1300, 440); cr.scale(a, a)
    text(cr, v["t"], 0, 0, 100, WHITE, HEAD, spacing=4); cr.restore()
    a = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1300, 600); cr.scale(a, a)
    text(cr, v["t2"], 0, 0, 140, AMBER, HEAD, spacing=6); cr.restore()
    pill(cr, v["sub"].upper(), 1300, 700, 34, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))

def house(cr, x, y, w, h, lit=0.0, a=1.0, col=(0.12, 0.13, 0.22)):
    cr.new_path(); cr.rectangle(x, y - h, w, h); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(x - 12, y - h); cr.line_to(x + w / 2, y - h - w * 0.4); cr.line_to(x + w + 12, y - h); cr.close_path(); cr.fill()
    for r in range(2):
        for c in range(2):
            wx = x + w * (0.18 + 0.44 * c); wy = y - h + h * (0.18 + 0.42 * r)
            cr.new_path(); cr.rectangle(wx, wy, w * 0.22, h * 0.24)
            cr.set_source_rgba(1, 0.85 * (0.3 + 0.7 * lit) + 0.1, 0.4 + 0.4 * lit, (0.15 + 0.85 * lit) * a); cr.fill()
            if lit > 0.5: glow_circle(cr, wx + w * 0.11, wy + h * 0.12, w * 0.4, AMBER, 0.25 * lit * a)

def sc_darkness(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "A WORLD LIT BY FIRE", 190, t, 80, AMBER)
    gy = 800
    for i, (x, w, h) in enumerate([(120, 220, 260), (380, 260, 320), (1300, 240, 280), (1580, 220, 240)]):
        house(cr, x, gy, w, h, lit=0.15)
    cr.new_path(); cr.rectangle(0, gy, W, 6); cr.set_source_rgba(*SOFT, 0.4); cr.fill()
    if k < 2:
        for i, xx in enumerate((820, 960, 1100)):
            candle(cr, xx, 700, 1.5 if k == 1 and i == 1 else 1.1, t, ease(prog(t, 0.2 + i * 0.3, 0.4)), seed=i * 5)
        if k == 1: pill(cr, "SMOKY  •  DIM  •  EXPENSIVE", W / 2, 330, 42, NAVY, AMBER, ease(prog(t, st[1], 0.4)))
    else:
        ga = ease(prog(t, st[2], 0.5))
        for xx in (700, 960, 1220): gas_lamp(cr, xx, gy, 0.8, t, ga)
        pts = [(0, gy + 60), (W, gy + 60)]
        cr.new_path(); cr.move_to(0, gy + 60); cr.line_to(W, gy + 60); cr.set_source_rgba(0.5, 0.45, 0.35, ga); cr.set_line_width(18); cr.stroke()
        electrons_on_path(cr, pts, t, n=18, speed=0.08, a=ga, col=AMBER, r=6)
        if k == 2: pill(cr, "COAL GAS PIPED UNDER THE STREETS", W / 2, gy + 125, 34, NAVY, AMBER, ga)
        if k >= 3:
            for i, (lab, col) in enumerate([("SOOT", GREY), ("HEAT", AMBER), ("LEAKS", PINK), ("EXPLOSIONS", RED)]):
                pill(cr, lab, 560 + i * 270, 330, 40, NAVY, col, back(prog(t, st[3] + 0.3 + i * 0.4, 0.4)))

def volta_pile(cr, x, y, s, a):
    for i in range(9):
        cr.new_path(); cr.save(); cr.translate(x, y - i * 26 * s); cr.scale(1, 0.3); cr.arc(0, 0, 60 * s, 0, 6.283); cr.restore()
        cr.set_source_rgba(*([(0.8, 0.5, 0.3), (0.75, 0.77, 0.82), (0.5, 0.4, 0.3)][i % 3]), a); cr.fill()

def sc_arc(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE FIRST ELECTRIC LIGHT", 190, t, 80, AMBER)
    volta_pile(cr, 330, 760, 1.4, ease(prog(t, 0.2, 0.5)))
    pill(cr, "VOLTA'S BATTERY  •  1800", 330, 860, 34, NAVY, CYAN, ease(prog(t, 0.6, 0.4)))
    if k >= 1:
        a = ease(prog(t, st[1], 0.5))
        rx = 1150; ry = 560
        for sgn in (-1, 1):
            cr.new_path(); rrect(cr, rx + sgn * 60 - (180 if sgn < 0 else 0), ry - 18, 180, 36, 10); cr.set_source_rgba(0.15, 0.15, 0.18, a); cr.fill()
        cr.new_path(); cr.move_to(330, 520); cr.line_to(330, 420); cr.line_to(800, 420); cr.line_to(800, ry); cr.line_to(rx - 240, ry)
        cr.move_to(420, 760); cr.line_to(1600, 760); cr.line_to(1600, ry); cr.line_to(rx + 240, ry)
        cr.set_source_rgba(*SOFT, 0.7 * a); cr.set_line_width(6); cr.stroke()
        on = ease(prog(t, st[1] + 1.5, 0.4))
        if on > 0:
            fl = 1 + 0.15 * math.sin(t * 40) + 0.1 * math.sin(t * 23)
            glow_circle(cr, rx, ry - 20, 330 * fl * on, (0.8, 0.85, 1.0), 0.6 * on)
            glow_circle(cr, rx, ry - 20, 120 * on, WHITE, 0.9 * on)
            cr.new_path(); cr.move_to(rx - 60, ry); cr.curve_to(rx - 30, ry - 70 * fl, rx + 30, ry - 70 * fl, rx + 60, ry)
            cr.set_source_rgba(1, 1, 1, on); cr.set_line_width(10); cr.stroke()
        pill(cr, "HUMPHRY DAVY  •  CARBON RODS", rx, 690, 36, NAVY, AMBER, a)
    if k >= 2: banner(cr, "THE ARC LAMP", 1150, 330, AMBER, st[2] + 0.8, t, 60, rot=0)
    if k >= 3:
        for i, (lab, col) in enumerate([("TOO BRIGHT", PINK), ("TOO HOT", RED), ("TOO NOISY", CYAN)]):
            pill(cr, lab, 900 + i * 260, 860, 36, NAVY, col, back(prog(t, st[3] + 2.5 + i * 0.5, 0.4)))

def sc_filament(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "INSIDE A WIRE", 190, t, 80, AMBER)
    thin = ease(prog(t, s_at(st, 3), 1.0)); hh = 200 - 110 * thin
    heat = 0.15 + 0.35 * ease(prog(t, s_at(st, 2), 2)) + 0.5 * ease(prog(t, s_at(st, 3) + 1.5, 2.5))
    x0, x1, cy = 260, 1660, 560
    col = heat_rgb(heat)
    if heat > 0.5: glow_circle(cr, W / 2, cy, 700, (1, 0.6, 0.2), 0.3 * (heat - 0.5) * 2)
    cr.new_path(); rrect(cr, x0, cy - hh, x1 - x0, 2 * hh, min(hh, 40)); cr.set_source_rgba(*col, 0.35); cr.fill_preserve()
    cr.set_source_rgba(*col, 0.9); cr.set_line_width(5); cr.stroke()
    vib = 2 + 14 * heat
    rnd = random.Random(4); rows = max(2, int(hh / 45))
    for r in range(rows):
        for c in range(22):
            ax = x0 + 50 + c * 62; ay = cy - hh + (2 * hh) * (r + 0.5) / rows
            ax += vib * math.sin(t * 17 + c * 1.7 + r); ay += vib * math.cos(t * 19 + c * 2.3 + r * 1.1)
            cr.new_path(); cr.arc(ax, ay, 17 if hh > 120 else 13, 0, 6.283); cr.set_source_rgba(*GREY, 0.9); cr.fill()
    if k >= 1:
        ea = ease(prog(t, st[1], 0.5))
        for i in range(16):
            ex = x0 + ((i / 16 + t * 0.08) % 1) * (x1 - x0); ey = cy + (hh - 25) * math.sin(i * 2.1 + t * 3)
            glow_circle(cr, ex, ey, 18, CYAN, 0.6 * ea); cr.new_path(); cr.arc(ex, ey, 8, 0, 6.283); cr.set_source_rgba(*CYAN, ea); cr.fill()
        pill(cr, "ELECTRONS", 400, 830, 36, NAVY, CYAN, ea); pill(cr, "ATOMS", 640, 830, 36, NAVY, GREY, ea)
    if k >= 2: pill(cr, "RESISTANCE  →  HEAT", 1350, 830, 40, NAVY, AMBER, ease(prog(t, st[2], 0.4)))
    if k >= 3: banner(cr, "THIN FILAMENT = HIGH RESISTANCE", W / 2, 320, PINK, st[3] + 0.3, t, 48, rot=0)

def sc_heatcolor(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE COLOURS OF HEAT", 190, t, 80, AMBER)
    targets = [0.35, 0.7, 1.0]
    h0 = targets[k - 1] if k > 0 else 0.1
    heat = h0 + (targets[k] - h0) * ease(prog(t, st[k], 1.2))
    bulb(cr, 560, 470, 1.6, heat=heat, filament="coil", t=t)
    # temperature scale
    x0, x1, y = 1050, 1750, 620
    for i in range(70):
        u = i / 69; cr.new_path(); cr.rectangle(x0 + u * (x1 - x0), y - 25, (x1 - x0) / 69 + 1, 50); cr.set_source_rgb(*heat_rgb(0.2 + 0.8 * u)); cr.fill()
    mk = x0 + (x1 - x0) * clamp((heat - 0.2) / 0.8)
    cr.new_path(); cr.move_to(mk, y - 40); cr.line_to(mk - 18, y - 70); cr.line_to(mk + 18, y - 70); cr.close_path(); cr.set_source_rgb(*WHITE); cr.fill()
    for lab, u in [("500°C", 0.19), ("1,000°C", 0.5), ("2,000°C+", 1.0)]:
        text(cr, lab, x0 + (x1 - x0) * u, y + 75, 32, SOFT)
    names = ["DULL RED", "ORANGE → YELLOW", "YELLOWISH WHITE"]
    a = ease(prog(t, st[k], 0.4))
    text(cr, names[k], (x0 + x1) / 2, 440, 72, heat_rgb(max(0.45, heat)), HEAD, spacing=3, alpha=a)
    if k >= 2: pill(cr, "SAME PHYSICS AS A BLACKSMITH'S IRON AND THE SUN", W / 2, 880, 34, NAVY, CYAN, ease(prog(t, st[2] + 3, 0.4)))

def molecules_in_globe(cr, x, y, r, t, n, a, col=OXY, seed=2):
    rnd = random.Random(seed)
    for i in range(n):
        ang = rnd.uniform(0, 6.283) + t * rnd.uniform(-0.8, 0.8); rr = r * math.sqrt(rnd.uniform(0.1, 0.85))
        px, py = x + rr * math.cos(ang), y + rr * math.sin(ang)
        cr.new_path(); cr.arc(px - 8, py, 9, 0, 6.283); cr.arc(px + 8, py, 9, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()

def sc_vacuum(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "WHY THE GLASS BULB?", 190, t, 80, AMBER)
    cx, cy, s = 600, 460, 1.7
    if k == 0:
        burn = prog(t, 2.5, 1.5)
        flash = burn > 0 and burn < 0.6
        bulb(cr, cx, cy, s, heat=0.95 if flash else (0.4 if burn <= 0 else 0), t=t, broken=burn >= 0.6)
        molecules_in_globe(cr, cx, cy - 10, 150, t, 18, ease(prog(t, 0.3, 0.5)))
        if flash: glow_circle(cr, cx, cy - 40, 220, (1, 0.5, 0.1), 0.6)
        pill(cr, "OXYGEN + HEAT = BURNS UP", 1350, 450, 44, NAVY, RED, ease(prog(t, 1.2, 0.4)))
        if burn >= 0.6: banner(cr, "GONE IN SECONDS!", 1350, 600, PINK, 4.4, t, 56, rot=0)
    else:
        left = 1 - ease(prog(t, st[1] + 0.3, 3.0))
        heat = 0.95 if k >= 2 else 0.1
        bulb(cr, cx, cy, s, heat=heat, t=t, filament="loop")
        molecules_in_globe(cr, cx, cy - 10, 150, t, int(18 * left), 1)
        if k == 1:
            # pump
            cr.new_path(); cr.move_to(cx, cy + 410); cr.line_to(cx, cy + 450); cr.line_to(1200, cy + 450); cr.set_source_rgba(*SOFT, 0.8); cr.set_line_width(16); cr.stroke()
            cr.new_path(); rrect(cr, 1200, cy + 330, 200, 180, 20); cr.set_source_rgb(0.25, 0.28, 0.4); cr.fill()
            text(cr, "PUMP", 1300, cy + 435, 50, AMBER, HEAD, spacing=3)
            for i in range(5):
                u = (t * 0.7 + i / 5) % 1; px = cx + u * (1200 - cx)
                cr.new_path(); cr.arc(px - 8, cy + 450, 9, 0, 6.283); cr.arc(px + 8, cy + 450, 9, 0, 6.283); cr.set_source_rgba(*OXY, 1); cr.fill()
            pill(cr, "REMOVE THE OXYGEN", 1350, 380, 44, NAVY, CYAN, ease(prog(t, st[1], 0.4)))
        if k >= 2:
            hrs = 1000 * ease(prog(t, st[2], 4))
            if k == 2:
                text(cr, f"{hrs:,.0f} HOURS", 1350, 470, 96, WHITE, HEAD, spacing=3)
                pill(cr, "NO OXYGEN = NO BURNING", 1350, 560, 40, NAVY, GREEN, 1)
        if k >= 3:
            for i, lab in enumerate(["A FILAMENT THAT SURVIVES THE HEAT", "A VERY GOOD VACUUM", "CHEAP, RELIABLE ELECTRICITY"]):
                a = back(prog(t, st[3] + 1.2 + i * 1.3, 0.4))
                if a <= 0: continue
                y = 360 + i * 130
                cr.new_path(); cr.arc(1040, y, 32 * a, 0, 6.283); cr.set_source_rgb(*GREEN); cr.fill()
                text(cr, str(i + 1), 1040, y + 14, 40, NAVY, HEAD)
                text(cr, lab, 1095, y + 15, 42, WHITE, align="l", alpha=min(1, a))

def sc_materials(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE SEARCH FOR A FILAMENT", 190, t, 76, AMBER)
    mats = [("PLATINUM", GREY), ("PAPER", SOFT), ("COTTON THREAD", CYAN), ("FISHING LINE", GREEN), ("WOOD", (0.75, 0.55, 0.3)), ("CORK", (0.85, 0.65, 0.4))]
    if k == 0:
        for i, (m, col) in enumerate(mats):
            a = back(prog(t, 0.6 + i * 0.7, 0.4))
            if a <= 0: continue
            x = 420 + (i % 3) * 540; y = 400 + (i // 3) * 270
            cr.save(); cr.translate(x, y); cr.scale(a, a)
            cr.new_path(); rrect(cr, -230, -100, 460, 200, 28); cr.set_source_rgba(1, 1, 1, 0.08); cr.fill_preserve(); cr.set_source_rgba(*col, 0.9); cr.set_line_width(4); cr.stroke()
            bulb(cr, -150, -20, 0.55, heat=0.5, glow=False)
            text(cr, m, 50, 14, 38, WHITE, HEAD, spacing=1)
            cr.restore()
        return
    if k in (1, 4):
        bamboo = k == 4
        bulb(cr, 560, 450, 1.7, heat=0.95, filament="zig" if bamboo else "loop", t=t)
        hrs = (1200 if bamboo else 13.5) * ease(prog(t, st[k] + 1.0, 2.5))
        lab = f"{hrs:,.0f} HOURS" if bamboo else f"{hrs:.1f} HOURS"
        if bamboo and hrs > 1199: lab = "OVER 1,200 HOURS"
        if not bamboo and hrs > 13.4: lab = "OVER 13 HOURS"
        text(cr, lab, 1300, 470, 100, WHITE, HEAD, spacing=3)
        pill(cr, "CARBONIZED BAMBOO" if bamboo else "CARBONIZED COTTON THREAD  •  OCT 1879", 1300, 570, 38, NAVY, GREEN if bamboo else CYAN, 1)
    elif k == 2:
        a = back(prog(t, st[2], 0.6)); cr.save(); cr.translate(W / 2, 570); cr.scale(a, a)
        cr.new_path(); rrect(cr, -420, -300, 840, 560, 24); cr.set_source_rgb(0.95, 0.91, 0.8); cr.fill()
        text(cr, "PATENT", 0, -200, 76, (0.4, 0.25, 0.1), HEAD, spacing=8)
        text(cr, "\u201cELECTRIC LAMP\u201d", 0, -120, 46, (0.4, 0.25, 0.1), HEAD, spacing=2)
        bulb(cr, 0, -10, 0.75, heat=0.0, glow=False)
        text(cr, "FILED NOV 1879  •  GRANTED JAN 1880", 0, 220, 36, (0.4, 0.25, 0.1)); cr.restore()
    elif k == 3:
        gy = 760
        for i in range(7):
            x = 180 + i * 260; lit = ease(prog(t, st[3] + 0.4 + i * 0.35, 0.4))
            cr.new_path(); rrect(cr, x - 7, gy - 330, 14, 330, 5); cr.set_source_rgb(0.2, 0.22, 0.3); cr.fill()
            bulb(cr, x, gy - 400, 0.55, heat=0.1 + 0.85 * lit, t=t)
        cr.new_path(); cr.rectangle(0, gy, W, 6); cr.set_source_rgba(*SOFT, 0.4); cr.fill()
        pill(cr, "MENLO PARK  •  NEW YEAR'S EVE 1879", W / 2, 850, 40, NAVY, AMBER, ease(prog(t, st[3] + 0.5, 0.4)))
    elif k >= 5:
        bust(cr, 560, 520, 220 * back(prog(t, st[5], 0.6)), 1.0, GREEN)
        a = ease(prog(t, st[5] + 0.5, 0.5))
        text(cr, "LEWIS LATIMER", 900, 440, 80, WHITE, HEAD, align="l", spacing=2, alpha=a)
        text(cr, "Inventor and draughtsman", 900, 510, 42, SOFT, align="l", alpha=a)
        pill(cr, "BETTER CARBON FILAMENTS  •  EARLY 1880s", 1270, 620, 36, NAVY, GREEN, ease(prog(t, st[5] + 1.5, 0.4)))

def power_station(cr, x, y, t, a=1.0):
    cr.new_path(); cr.rectangle(x, y - 260, 300, 260); cr.set_source_rgba(0.35, 0.22, 0.18, a); cr.fill()
    cr.new_path(); cr.rectangle(x + 220, y - 420, 50, 160); cr.fill()
    for i in range(3):
        u = (t * 0.4 + i / 3) % 1; glow_circle(cr, x + 245 + 30 * u, y - 440 - 120 * u, 40 + 40 * u, GREY, 0.35 * (1 - u) * a)
    cr.save(); cr.translate(x + 120, y - 120); cr.rotate(t * 3)
    cr.new_path(); cr.arc(0, 0, 70, 0, 6.283); cr.set_source_rgba(*METAL_D, a); cr.fill()
    for i in range(6):
        cr.new_path(); cr.move_to(0, 0); cr.line_to(65 * math.cos(i * 1.047), 65 * math.sin(i * 1.047)); cr.set_source_rgba(*AMBER, a); cr.set_line_width(8); cr.stroke()
    cr.restore()

def bust(cr, x, y, r, a=1.0, col=CYAN):
    L.bust(cr, x, y, r, a, col)

def sc_grid(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "A WHOLE ELECTRIC SYSTEM", 190, t, 80, AMBER)
    gy = 800
    power_station(cr, 130, gy, t, ease(prog(t, 0.2, 0.5)))
    cr.new_path(); cr.rectangle(0, gy, W, 6); cr.set_source_rgba(*SOFT, 0.4); cr.fill()
    pts = [(430, gy - 100), (560, gy + 40), (1800, gy + 40)]
    cr.new_path(); cr.move_to(*pts[0]); cr.line_to(*pts[1]); cr.line_to(*pts[2]); cr.set_source_rgba(*SOFT, 0.7); cr.set_line_width(8); cr.stroke()
    flow = ease(prog(t, s_at(st, 1), 1.0)) if k >= 1 else 0.0
    if k == 0:
        bulb(cr, 1150, 470, 1.3, heat=0.05, t=t)
        pill(cr, "NO ELECTRICITY = NO LIGHT", 1150, 790, 40, NAVY, PINK, ease(prog(t, 1.5, 0.4)))
    else:
        electrons_on_path(cr, pts, t, n=24, speed=0.15, a=flow, col=CYAN, r=7)
        for i in range(5):
            x = 640 + i * 230; lit = ease(prog(t, st[1] + 0.5 + i * 0.5, 0.5))
            house(cr, x, gy, 170, 200, lit=lit)
        if k == 1:
            for i, (lab, col) in enumerate([("GENERATORS", AMBER), ("CABLES", CYAN), ("SWITCHES", GREEN), ("FUSES", PINK), ("METERS", SOFT), ("LAMPS", AMBER)]):
                pill(cr, lab, 340 + i * 250, 320, 32, NAVY, col, back(prog(t, st[1] + 1.5 + i * 0.6, 0.4)))
        elif k == 2:
            banner(cr, "PEARL STREET STATION  •  4 SEPT 1882", W / 2, 330, AMBER, st[2] + 0.3, t, 50, rot=0)
        else:
            banner(cr, "HOLBORN VIADUCT, LONDON  •  1882", W / 2, 330, CYAN, st[3] + 0.3, t, 50, rot=0)

def sc_rivals(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "SWAN AND EDISON", 190, t, 80, AMBER)
    join = ease_io(prog(t, s_at(st, 1), 1.2))
    lx = 540 + 120 * join; rx = 1380 - 120 * join
    bust(cr, lx, 580, 160, 1, PINK); bust(cr, rx, 580, 160, 1, AMBER)
    pill(cr, "SWAN  •  BRITAIN", lx, 810, 36, NAVY, PINK, 1); pill(cr, "EDISON  •  USA", rx, 810, 36, NAVY, AMBER, 1)
    if k == 0:
        a = back(prog(t, 0.8, 0.4)); cr.save(); cr.translate(W / 2, 600); cr.scale(a, a); text(cr, "VS", 0, 0, 150, WHITE, HEAD); cr.restore()
        pill(cr, "PATENT FIGHT", W / 2, 700, 36, NAVY, RED, a)
    elif k == 1:
        banner(cr, "EDISWAN  •  1883", W / 2, 330, GREEN, st[1] + 1.0, t, 60, rot=0)
    else:
        a = back(prog(t, st[2] + 0.4, 0.5)); cr.save(); cr.translate(W / 2, 330); cr.scale(a, a)
        text(cr, "NO SINGLE INVENTOR", 0, 20, 84, WHITE, HEAD, spacing=3); cr.restore()
        if k >= 3:
            for i, (lab, col) in enumerate([("PRACTICAL CARBON LAMPS", PINK), ("THE WHOLE POWER SYSTEM", AMBER)]):
                pill(cr, lab, 620 + i * 680, 890, 36, NAVY, col, back(prog(t, st[3] + 1 + i * 3.5, 0.4)))

def sc_tungsten(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "A TOUGHER FILAMENT", 190, t, 80, AMBER)
    if k == 0:
        dark = ease(prog(t, 1.5, 6)); bulb(cr, 600, 470, 1.7, heat=0.92 - 0.35 * dark, t=t, filament="zig")
        cr.new_path(); cr.arc(600, 470, 170, math.radians(200), math.radians(340)); cr.set_source_rgba(0.1, 0.08, 0.06, 0.8 * dark); cr.set_line_width(40); cr.stroke()
        pill(cr, "CARBON EVAPORATES  →  GLASS BLACKENS", 1330, 470, 38, NAVY, PINK, ease(prog(t, 1.2, 0.4)))
        return
    # tungsten tile
    a = back(prog(t, st[1], 0.5))
    cr.save(); cr.translate(520, 500); cr.scale(a, a)
    cr.new_path(); rrect(cr, -190, -210, 380, 420, 30); cr.set_source_rgb(0.3, 0.33, 0.45); cr.fill_preserve(); cr.set_source_rgb(*CYAN); cr.set_line_width(6); cr.stroke()
    text(cr, "74", -150, -140, 56, SOFT, HEAD, align="l"); text(cr, "W", 0, 70, 240, WHITE, HEAD); text(cr, "TUNGSTEN", 0, 160, 50, AMBER, HEAD, spacing=3)
    cr.restore()
    if k == 1:
        a2 = ease(prog(t, st[1] + 3.5, 0.5))
        text(cr, "MELTS AT ABOUT 3,400°C", 1300, 450, 64, WHITE, HEAD, spacing=2, alpha=a2)
        pill(cr, "HIGHEST MELTING POINT OF ANY METAL", 1300, 540, 36, NAVY, AMBER, a2)
    elif k == 2:
        crack = prog(t, st[2] + 5, 0.6)
        cr.new_path(); x0 = 1000
        for i in range(30):
            x = x0 + i * 20; y = 470 + (0 if crack <= 0 or i < 15 else 60 * crack)
            (cr.move_to if i in (0, 15) else cr.line_to)(x + (25 * crack if i >= 15 else 0), y)
        cr.set_source_rgb(*heat_rgb(0.8)); cr.set_line_width(12); cr.stroke()
        pill(cr, "1904: TUNGSTEN LAMP PATENT", 1300, 360, 38, NAVY, CYAN, ease(prog(t, st[2], 0.4)))
        if crack > 0: pill(cr, "BRITTLE!", 1300, 620, 44, NAVY, RED, back(prog(t, st[2] + 5, 0.4)))
    else:
        u = (t * 0.25) % 1
        cr.new_path(); rrect(cr, 1180, 360, 120, 240, 12); cr.set_source_rgb(*METAL_D); cr.fill()
        cr.new_path(); cr.move_to(900, 480); cr.line_to(1180, 480); cr.set_source_rgb(*GREY); cr.set_line_width(26); cr.stroke()
        cr.new_path(); cr.move_to(1300, 480)
        for i in range(120):
            x = 1300 + i * 4; cr.line_to(x, 480 + 18 * math.sin(i * 0.5 + t * 4) * min(1, i / 30))
        cr.set_source_rgb(*heat_rgb(0.85)); cr.set_line_width(6); cr.stroke()
        pill(cr, "~1910: STRONG, FLEXIBLE TUNGSTEN WIRE", 1260, 690, 36, NAVY, GREEN, ease(prog(t, st[3], 0.4)))
        text(cr, "WILLIAM COOLIDGE  •  GENERAL ELECTRIC", 1260, 780, 38, SOFT, alpha=ease(prog(t, st[3] + 1, 0.4)))

def wavy_arrow(cr, x, y, ang, ln, col, a, t, amp=10):
    cr.new_path()
    for i in range(int(ln / 4)):
        d = i * 4; off = amp * math.sin(d * 0.08 - t * 8)
        px = x + d * math.cos(ang) - off * math.sin(ang); py = y + d * math.sin(ang) + off * math.cos(ang)
        (cr.move_to if i == 0 else cr.line_to)(px, py)
    cr.set_source_rgba(*col, a); cr.set_line_width(7); cr.stroke()

def sc_efficiency(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "WHERE DOES THE ENERGY GO?", 190, t, 76, AMBER)
    bulb(cr, 560, 450, 1.6, heat=0.95, t=t)
    if k >= 1:
        a = ease(prog(t, st[1], 0.5))
        for i in range(9):
            ang = math.radians(-160 + i * 40); wavy_arrow(cr, 560 + 190 * math.cos(ang), 430 + 190 * math.sin(ang), ang, 110, RED, a, t)
        # bars
        x0 = 1050
        for i, (lab, frac, col) in enumerate([("HEAT", 0.9, RED), ("LIGHT", 0.1, AMBER)]):
            y = 400 + i * 150; w = 650 * frac * ease(prog(t, st[1] + 0.5, 1.2))
            cr.new_path(); rrect(cr, x0, y, max(10, w), 80, 16); cr.set_source_rgb(*col); cr.fill()
            text(cr, f"{lab}  ~{int(frac*100)}%", x0, y - 18, 40, WHITE, HEAD, align="l", spacing=2, alpha=a)
    else:
        pill(cr, "MOST ENERGY BECOMES HEAT", 1350, 450, 44, NAVY, RED, ease(prog(t, 1.5, 0.4)))
    if k >= 2:
        a = ease(prog(t, st[2], 0.5))
        cr.new_path(); rrect(cr, 1050, 760, 650, 50, 25); cr.set_source_rgba(0.9, 0.95, 1.0, a); cr.fill()
        glow_circle(cr, 1375, 785, 300, (0.8, 0.9, 1.0), 0.3 * a)
        text(cr, "FLUORESCENT TUBE  •  1930s", 1375, 870, 36, SOFT, alpha=a)

def sc_led(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE LIGHT-EMITTING DIODE", 190, t, 76, AMBER)
    x0, x1, y0, y1 = 360, 1560, 360, 700; mid = (x0 + x1) / 2
    a = ease(prog(t, 0.3, 0.5))
    cr.new_path(); rrect(cr, x0, y0, mid - x0, y1 - y0, 20); cr.set_source_rgba(*CYAN, 0.18 * a); cr.fill()
    cr.new_path(); rrect(cr, mid, y0, x1 - mid, y1 - y0, 20); cr.set_source_rgba(*PINK, 0.18 * a); cr.fill()
    text(cr, "N-TYPE", (x0 + mid) / 2, y1 + 60, 40, CYAN, HEAD, spacing=2, alpha=a)
    text(cr, "P-TYPE", (mid + x1) / 2, y1 + 60, 40, PINK, HEAD, spacing=2, alpha=a)
    cr.new_path(); cr.move_to(mid, y0); cr.line_to(mid, y1); cr.set_source_rgba(*WHITE, 0.6 * a); cr.set_line_width(4); cr.set_dash([12, 10]); cr.stroke(); cr.set_dash([])
    pcol = {2: RED, 3: (0.55, 0.55, 0.6)}.get(k, (0.35, 0.55, 1.0)) if k >= 2 else (1, 0.95, 0.6)
    # holes on P side
    for i in range(10):
        hx = mid + 60 + (i % 5) * 110; hy = y0 + 90 + (i // 5) * 160
        cr.new_path(); cr.arc(hx, hy, 16, 0, 6.283); cr.set_source_rgba(*PINK, 0.8 * a); cr.set_line_width(4); cr.stroke()
    if k >= 1:
        ea = ease(prog(t, st[1], 0.5))
        for i in range(8):
            u = (t * 0.25 + i / 8) % 1; ex = x0 + 40 + u * (mid - x0 + 120); ey = y0 + 60 + (i * 37) % (y1 - y0 - 120)
            cr.new_path(); cr.arc(ex, ey, 13, 0, 6.283); cr.set_source_rgba(*CYAN, ea); cr.fill()
            if ex > mid and k != 3:
                ph = (ex - mid) / 120
                wavy_arrow(cr, ex, ey, -1.2 + 0.3 * (i % 3), 60 + 260 * ph, pcol, ea * (1 - ph * 0.6), t, amp=9)
        if k == 1: pill(cr, "ELECTRON DROPS DOWN  →  RELEASES A PHOTON", W / 2, 300, 36, NAVY, AMBER, ea)
    if k == 2: banner(cr, "1962: FIRST VISIBLE LED  •  RED", W / 2, 300, RED, st[2] + 0.5, t, 46, rot=0)
    if k == 3: banner(cr, "NO BRIGHT BLUE = NO WHITE LIGHT", W / 2, 300, GREY, st[3] + 0.3, t, 46, rot=0)
    if k >= 4:
        banner(cr, "BLUE LED  •  NOBEL PRIZE 2014", W / 2, 300, CYAN, st[4] + 0.5, t, 46, rot=0)

def sc_count(cr, t, st, dur, v):
    s = back(prog(t, 0, 0.6))
    led_bulb(cr, 560, 430, 1.7 * s, on=1)
    a = back(prog(t, 0.4, 0.5)); cr.save(); cr.translate(1300, 420); cr.scale(a, a)
    text(cr, v["n"], 0, 0, 100, AMBER, HEAD, spacing=4); cr.restore()
    text(cr, v["label"], 1300, 490, 36, WHITE, alpha=ease(prog(t, 0.8, 0.4)))
    pill(cr, "UP TO 25× LONGER LIFE", 1300, 590, 40, NAVY, CYAN, ease(prog(t, 4.5, 0.4)))
    if len(st) > 1: pill(cr, "OLD BULBS PHASED OUT IN MANY COUNTRIES", 1300, 690, 34, NAVY, PINK, ease(prog(t, st[1], 0.4)))

def sc_centennial(cr, t, st, dur, v):
    k = k_of(t, st)
    if k <= 1:
        title_block(cr, "THE CENTENNIAL LIGHT", 190, t, 80, AMBER)
        cr.new_path(); rrect(cr, 260, 330, 620, 470, 16); cr.set_source_rgb(0.55, 0.18, 0.16); cr.fill()
        cr.new_path(); rrect(cr, 330, 470, 480, 330, 12); cr.set_source_rgb(0.12, 0.12, 0.18); cr.fill()
        for i in range(5):
            cr.new_path(); cr.rectangle(330, 470 + i * 66, 480, 4); cr.set_source_rgb(0.3, 0.3, 0.38); cr.fill()
        text(cr, "FIRE STATION", 570, 420, 52, WHITE, HEAD, spacing=3)
        bulb(cr, 1250, 430, 1.2, heat=0.55, t=t)
        pill(cr, "LIVERMORE, CALIFORNIA", 570, 860, 36, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
        a = back(prog(t, 2.0, 0.5)); cr.save(); cr.translate(1250, 880); cr.scale(a, a); text(cr, "SINCE 1901", 0, 0, 80, AMBER, HEAD, spacing=4); cr.restore()
        if k == 1: pill(cr, "VERY DIM  •  RARELY SWITCHED OFF", 1250, 770, 34, NAVY, GREEN, ease(prog(t, st[1], 0.4)))
    elif k == 2:
        title_block(cr, "LIGHT CHANGED HOW WE LIVE", 190, t, 76, AMBER)
        for i, (lab, col) in enumerate([("FACTORIES AT NIGHT", AMBER), ("SAFER STREETS", CYAN), ("READING AFTER DARK", PINK)]):
            a = back(prog(t, st[2] + 0.6 + i * 1.6, 0.5))
            if a <= 0: continue
            x = 420 + i * 540
            cr.save(); cr.translate(x, 520); cr.scale(a, a); bulb(cr, 0, -60, 1.0, heat=0.9, t=t); cr.restore()
            pill(cr, lab, x, 790, 36, NAVY, col, min(1, a))
    else:
        title_block(cr, "A BRIGHT IDEA", 190, t, 80, AMBER)
        bust(cr, W / 2, 730, 190, 1, CYAN)
        b = back(prog(t, st[3] + 1.5, 0.6)); bulb(cr, W / 2, 330, 0.75 * b, heat=0.95, t=t)

L.SCENES.update(title=sc_title, darkness=sc_darkness, arc=sc_arc, filament=sc_filament, heatcolor=sc_heatcolor, vacuum=sc_vacuum,
                materials=sc_materials, grid=sc_grid, rivals=sc_rivals, tungsten=sc_tungsten, efficiency=sc_efficiency, led=sc_led,
                count=sc_count, centennial=sc_centennial)
