"""Long #7 (refrigerator) scene types. Import alone after long: overrides title (icon "fridge") and count.
Adds: spoil, yakhchal, pot, icetrade, icebox, evaporation, cullen, loop, gorrie, absorption, voyage, homefridge,
monitortop, leak, freon, ozone, heatflow, pressure, cycle, coldchain, recap. Drawings live in fridge_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from engine import ease_io
import cairocffi as cairo
from fridge_parts import (fridge, monitor_top, icebox, ice_block, snowflake, yakhchal, clay_pot, molecule, thermometer, heat_wave, arrow,
                          bell_jar, vac_pump, cycle_diagram, bacterium, temp_col, sea, ship, truck, earth, milk, apple, fish, meat, vial,
                          COLD, HOT, ICE, ICE_D, STEEL, STEEL_D, WOOD, WOOD_D, CREAM, SAND, RED)

def s_at(st, i): return st[i] if i < len(st) else 1e9
def on(t, st, i, d=0.45): return ease(prog(t, s_at(st, i) - 0.1, d))
def k_of(t, st): return step_of(t, st)

_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "fridge": return _old_title(cr, t, st, dur, v)
    glow_circle(cr, 500, 560, 380, COLD, 0.3)
    for i in range(14):
        rnd = random.Random(i); x = rnd.uniform(160, 860); y = 200 + ((rnd.random() + t * 0.08) % 1) * 760
        snowflake(cr, x, y, rnd.uniform(10, 24), 0.6, t * 0.5 + i)
    door = ease(prog(t, 0.8, 1.0))
    fridge(cr, 470, 900, 1.12 * back(prog(t, 0, 0.7)), 1, door=door, t=t, cold=door, coils=ease(prog(t, 2.0, 0.8)))
    a = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1340, 440); cr.scale(a, a)
    text(cr, v["t"], 0, 0, 124, WHITE, HEAD, spacing=5); cr.restore()
    a = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1340, 555); cr.scale(a, a)
    text(cr, v["t2"], 0, 0, 66, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1340, 650, 30, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))
    if len(st) > 2 and t > st[2]:
        banner(cr, "IT MOVES HEAT!", 1340, 790, AMBER, st[2] + 2.0, t, 64)

# ---------- ch1 ----------
def sc_spoil(cr, t, st, dur, v):
    title_block(cr, "A RACE AGAINST TIME", 200, t, 84, AMBER)
    k = k_of(t, st)
    if k == 0:
        # warm food with bacteria multiplying
        glow_circle(cr, 700, 560, 300, HOT, 0.25)
        thermometer(cr, 380, 760, 400, 0.8, 1)
        text(cr, "WARM", 380, 830, 44, HOT, HEAD, spacing=2)
        meat(cr, 760, 560, 3.0, 1); fish(cr, 1080, 520, 2.2, 1); milk(cr, 1300, 700, 2.2, 1)
        n = int(2 ** min(6, t / 1.2))
        rnd = random.Random(2)
        for i in range(min(n, 64)):
            bacterium(cr, rnd.uniform(620, 1420), rnd.uniform(380, 760), 16, ease(prog(t, i * 0.05, 0.3)), t + i)
        pill(cr, f"BACTERIA x{n}", 1500, 340, 40, NAVY, GREEN, ease(prog(t, 1.0, 0.4)))
    else:
        lt = t - st[1]
        labels = [("SALTED", (0.9, 0.9, 0.95)), ("DRIED", SAND), ("SMOKED", (0.6, 0.55, 0.55)), ("PICKLED", (0.55, 0.8, 0.4))]
        for i, (lab, col) in enumerate(labels):
            a = back(prog(lt, 0.6 + i * 0.55, 0.5)); x = 360 + i * 400
            if a <= 0: continue
            cr.save(); cr.translate(x, 560); cr.scale(a, a)
            cr.new_path(); rrect(cr, -150, -190, 300, 330, 30); cr.set_source_rgba(1, 1, 1, 0.08); cr.fill()
            if i == 0:
                meat(cr, 0, -40, 2.0, 1)
                for j in range(7): cr.rectangle(-70 + j * 25, -120 + (j % 3) * 18, 8, 8)
                cr.set_source_rgb(1, 1, 1); cr.fill()
            elif i == 1: fish(cr, -10, -40, 1.7, 1, SAND)
            elif i == 2:
                meat(cr, 0, -20, 1.6, 1, (0.6, 0.3, 0.25))
                for j in range(3): heat_wave(cr, -40 + j * 40, -90, -40 + j * 40, -170, SOFT, lt + j, 0.6, 5, 6, False)
            else:
                cr.new_path(); rrect(cr, -60, -130, 120, 170, 20); cr.set_source_rgba(0.8, 0.95, 1, 0.5); cr.fill()
                for j in range(3): cr.new_path(); cr.arc(-25 + j * 25, -50 + (j % 2) * 40, 22, 0, 6.283); cr.set_source_rgb(*col); cr.fill()
            text(cr, lab, 0, 110, 48, WHITE, HEAD, spacing=2); cr.restore()

def sc_yakhchal(cr, t, st, dur, v):
    title_block(cr, "THE YAKHCHAL", 190, t, 84, AMBER)
    pill(cr, "ANCIENT PERSIA  •  MORE THAN 2,000 YEARS AGO", W / 2, 270, 32, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    k = k_of(t, st)
    glow_circle(cr, 1650, 380, 140, AMBER, 0.55)
    cut = ease(prog(t, s_at(st, 1) + 2.5, 1.0))
    yakhchal(cr, 960, 760, 0.95, 1, t, cut=cut, ice=prog(t, s_at(st, 1) + 3.0, 4.0))
    if k == 1 or (k >= 1 and t < s_at(st, 1) + 2.5):
        # freezing pools on the left at night
        lt = t - s_at(st, 1); a = ease(prog(lt, 0.2, 0.5))
        cr.new_path(); rrect(cr, 120, 690, 420, 50, 20); cr.set_source_rgba(*temp_col(0.4 - 0.4 * ease(prog(lt, 1.0, 2.0))), a); cr.fill()
        text(cr, "WINTER NIGHT POOLS", 330, 650, 36, ICE, HEAD, alpha=a, spacing=2)
        for i in range(6): snowflake(cr, 160 + i * 70, 590 - 20 * math.sin(t + i), 14, a * 0.8, t)
    if k >= 2:
        a = ease(prog(t, s_at(st, 2), 0.5))
        for i, y in enumerate((420, 560)):
            heat_wave(cr, 1700, y, 1310, y + 30, HOT, t + i, a)
            cr.new_path(); cr.move_to(1300, y + 50); cr.line_to(1340, y - 10); cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(10); cr.stroke()
        pill(cr, "THICK MUD-BRICK WALLS", 1500, 700, 34, NAVY, AMBER, a)
        thermometer(cr, 640, 700, 180, 0.12, a, COLD)
    if k >= 3:
        banner(cr, "ICE HOUSES: STRAW + SAWDUST", 400, 470, GREEN, s_at(st, 3), t, 44)

def sc_pot(cr, t, st, dur, v):
    title_block(cr, "COOLING BY EVAPORATION", 200, t, 84, AMBER)
    clay_pot(cr, 600, 860, 1.6, ease(prog(t, 0.2, 0.5)), t, evap=ease(prog(t, 1.5, 1.0)))
    thermometer(cr, 900, 820, 260, 0.7 - 0.4 * ease(prog(t, 2.5, 3.0)), ease(prog(t, 1.0, 0.4)))
    pill(cr, "WATER EVAPORATES  →  HEAT LEAVES", 600, 330, 34, NAVY, CYAN, ease(prog(t, 2.0, 0.4)))
    if len(st) > 1:
        a = ease(prog(t, st[1], 0.5))
        # swimmer stepping out with droplets evaporating
        bust(cr, 1450, 600, 150, a, CYAN)
        for i in range(8):
            p = ((t * 0.4 + i / 8) % 1)
            cr.new_path(); cr.arc(1330 + i * 35, 520 - p * 220, 8, 0, 6.283); cr.set_source_rgba(*ICE, a * (1 - p)); cr.fill()
        text(cr, "BRRR!", 1620, 420, 60, ICE, HEAD, alpha=a, spacing=3)
        banner(cr, "THE SECRET OF EVERY FRIDGE", 1450, 860, AMBER, st[1] + 3.0, t, 44)

# ---------- ch2 ----------
def sc_icetrade(cr, t, st, dur, v):
    title_block(cr, "THE ICE TRADE", 190, t, 84, AMBER)
    sea(cr, 0, W, 700, t, 1)
    k = k_of(t, st)
    p = clamp(t / max(4, s_at(st, 1)))
    if k == 0:
        ship(cr, 300 + 1100 * p, 700, 0.75, 1, t, "ice")
        text(cr, "BOSTON", 180, 380, 44, WHITE, HEAD, spacing=2); text(cr, "MARTINIQUE", 1700, 380, 44, WHITE, HEAD, spacing=2)
        glow_circle(cr, 1700, 300, 120, AMBER, 0.5)
        if t > 3: banner(cr, "MUCH OF IT MELTED!", W / 2, 900, PINK, 5.0, t, 50)
    elif k == 1:
        lt = t - st[1]
        ship(cr, 600, 700, 0.8, 1, t, "ice")
        for i, lab in enumerate(["SAWDUST", "ICE HOUSES", "NEAT BLOCKS"]):
            pill(cr, lab, 1350, 380 + i * 110, 40, NAVY, [CYAN, AMBER, GREEN][i], ease(prog(lt, 1.0 + i * 1.8, 0.4)))
    else:
        lt = t - st[2]
        # globe map: arrows from Boston to destinations
        pts = {"BOSTON": (520, 420), "CARIBBEAN": (680, 640), "SOUTHERN USA": (330, 560), "INDIA": (1500, 520)}
        for nm, (x, y) in pts.items():
            a = ease(prog(lt, 0.3, 0.4)); cr.new_path(); cr.arc(x, y, 14, 0, 6.283); cr.set_source_rgba(*AMBER if nm == "BOSTON" else CYAN, a); cr.fill()
            text(cr, nm, x, y - 30, 36, WHITE, HEAD, alpha=a, spacing=2)
        for i, nm in enumerate(["CARIBBEAN", "SOUTHERN USA", "INDIA"]):
            x1, y1 = pts[nm]; pr = ease(prog(lt, 0.8 + i * 1.0, 1.2))
            if pr <= 0: continue
            cr.new_path(); x0, y0 = pts["BOSTON"]
            for j in range(int(40 * pr) + 1):
                u = j / 40; xx = x0 + (x1 - x0) * u; yy = y0 + (y1 - y0) * u - math.sin(u * math.pi) * (180 if nm == "INDIA" else 50)
                (cr.move_to if j == 0 else cr.line_to)(xx, yy)
            cr.set_source_rgba(*ICE, 0.9); cr.set_line_width(5); cr.set_dash([14, 10]); cr.stroke(); cr.set_dash([])

def sc_icebox(cr, t, st, dur, v):
    title_block(cr, "THE ICEBOX", 190, t, 84, AMBER)
    icebox(cr, 700, 920, 1.15 * back(prog(t, 0, 0.6)), 1, t, flow=ease(prog(t, 3.0, 0.8)), melt=0.6 * prog(t, 0, dur))
    pill(cr, "ICE ON TOP", 1250, 360, 40, NAVY, CYAN, ease(prog(t, 1.5, 0.4)))
    pill(cr, "COLD AIR SINKS", 1250, 470, 40, NAVY, COLD, ease(prog(t, 3.0, 0.4)))
    if len(st) > 1:
        lt = t - st[1]
        pill(cr, "ICEMAN DELIVERS EVERY FEW DAYS", 1300, 600, 34, NAVY, AMBER, ease(prog(lt, 0.2, 0.4)))
        banner(cr, "NEEDED: MAN-MADE COLD", 1300, 760, PINK, st[1] + 5.0, t, 50)

# ---------- ch3 ----------
def sc_evaporation(cr, t, st, dur, v):
    title_block(cr, "WHY EVAPORATION COOLS", 190, t, 84, AMBER)
    x0, x1, ys = 360, 1560, 600
    cr.new_path(); rrect(cr, x0, ys, x1 - x0, 300, 20); cr.set_source_rgba(*COLD, 0.25); cr.fill()
    cr.new_path(); cr.move_to(x0, ys); cr.line_to(x1, ys); cr.set_source_rgba(*ICE, 0.8); cr.set_line_width(4); cr.stroke()
    rnd = random.Random(7); k = k_of(t, st)
    cool = ease(prog(t, s_at(st, 1) + 1.5, 3.0))
    for i in range(46):
        sp = rnd.uniform(0.5, 1.6); ph = rnd.uniform(0, 6.28)
        x = x0 + 30 + ((rnd.uniform(0, 1) * (x1 - x0 - 60) + 90 * sp * math.sin(t * sp + ph)) % (x1 - x0 - 60))
        y = ys + 30 + (rnd.uniform(0, 240) + 40 * math.cos(t * sp * 1.3 + ph)) % 240
        col = temp_col(clamp((sp - 0.5) / 1.1) * (1 - 0.6 * cool))
        molecule(cr, x, y, 16, col, ease(prog(t, 0.2 + i * 0.02, 0.3)))
    if k >= 1:
        # fast ones escape
        lt = t - st[1]
        for i in range(6):
            p = ((lt * 0.35 + i / 6) % 1)
            x = x0 + 120 + i * 190; y = ys - 20 - p * 340
            molecule(cr, x + 20 * math.sin(p * 6), y, 16, HOT, ease(prog(lt, i * 0.2, 0.3)) * (1 - p))
            if p < 0.5: arrow(cr, x, y + 30, x, y - 40, HOT, 4, 0.5 * (1 - p) * ease(prog(lt, 0.2, 0.3)), 14)
        pill(cr, "FASTEST MOLECULES ESCAPE", W / 2, 340, 38, NAVY, HOT, ease(prog(lt, 0.4, 0.4)))
        thermometer(cr, 1700, 860, 260, 0.7 - 0.5 * cool, 1)
    if k >= 2: banner(cr, "LIQUID LEFT BEHIND GETS COLDER", W / 2, 440, CYAN, s_at(st, 2), t, 44, rot=0)

def sc_cullen(cr, t, st, dur, v):
    title_block(cr, "WILLIAM CULLEN", 180, t, 80, AMBER)
    pill(cr, "GLASGOW, SCOTLAND  •  MID-1700s", W / 2, 260, 32, NAVY, CYAN, ease(prog(t, 0.3, 0.4)))
    k = k_of(t, st)
    boil = ease(prog(t, s_at(st, 1), 0.8)); frost = ease(prog(t, s_at(st, 1) + 3.0, 2.0))
    bell_jar(cr, 760, 850, 1.15, 1, t, boil=boil, frost=frost)
    vac_pump(cr, 1260, 870, 0.95, 1, t, run=ease(prog(t, s_at(st, 0) + 3.0, 0.6)))
    text(cr, "VACUUM PUMP", 1260, 940, 36, SOFT, HEAD, spacing=2)
    pill(cr, "ETHER", 760, 900, 32, NAVY, PINK, ease(prog(t, 1.5, 0.4)))
    if k >= 1:
        lt = t - st[1]
        for i in range(3):
            heat_wave(cr, 420, 520 + i * 110, 560, 620 + i * 40, HOT, t + i, ease(prog(lt, 1 + i * 0.2, 0.4)), amp=8)
        pill(cr, "LOW PRESSURE = FAST BOILING", 1500, 420, 32, NAVY, AMBER, ease(prog(lt, 0.3, 0.4)))
        thermometer(cr, 1640, 780, 230, 0.6 - 0.5 * frost, 1)
    if k >= 2:
        banner(cr, "FIRST ARTIFICIAL COLD", 390, 400, GREEN, s_at(st, 2), t, 50)
        a = ease(prog(t, s_at(st, 2) + 4.5, 0.5))
        for i in range(5):
            p = ((t * 0.3 + i / 5) % 1)
            molecule(cr, 1000 + i * 30 + p * 200, 400 - p * 200, 12, PINK, a * (1 - p))
        text(cr, "...but the ether was lost", 1520, 340, 36, PINK, alpha=a)

def sc_loop(cr, t, st, dur, v):
    title_block(cr, "THE SEALED LOOP", 180, t, 84, AMBER)
    k = k_of(t, st)
    if k == 0:
        lt = t
        pill(cr, "1805  •  OLIVER EVANS  •  DESIGN ONLY", W / 2, 270, 34, NAVY, CYAN, ease(prog(lt, 0.3, 0.4)))
        # paper blueprint
        a = ease(prog(lt, 0.5, 0.6))
        cr.new_path(); rrect(cr, 560, 340, 800, 520, 16); cr.set_source_rgba(0.15, 0.3, 0.6, a); cr.fill()
        for i in range(12):
            cr.new_path(); cr.move_to(560, 340 + i * 44); cr.line_to(1360, 340 + i * 44); cr.set_source_rgba(1, 1, 1, 0.08 * a); cr.set_line_width(2); cr.stroke()
        cr.set_dash([10, 8]); cr.new_path(); rrect(cr, 700, 440, 520, 320, 60); cr.set_source_rgba(1, 1, 1, 0.8 * a); cr.set_line_width(5); cr.stroke(); cr.set_dash([])
        text(cr, "CAPTURE THE VAPOUR, USE IT AGAIN", 960, 620, 34, WHITE, HEAD, alpha=a, spacing=2)
        banner(cr, "NEVER BUILT", 1240, 820, PINK, 5.5, t, 44)
    else:
        lt = t - st[1]
        pill(cr, "1834  •  JACOB PERKINS  •  LONDON", W / 2, 270, 34, NAVY, CYAN, ease(prog(lt, 0.2, 0.4)))
        cycle_diagram(cr, 640, 420, 1280, 800, t, ease(prog(lt, 0.3, 0.6)), step=-1, labels=k >= 2, size=32)
        if k >= 2: banner(cr, "STILL IN ALMOST EVERY FRIDGE", W / 2, 925, GREEN, s_at(st, 2) + 5.5, t, 36, rot=0)

# ---------- ch4 ----------
def sc_gorrie(cr, t, st, dur, v):
    title_block(cr, "DR JOHN GORRIE", 180, t, 80, AMBER)
    pill(cr, "APALACHICOLA, FLORIDA", W / 2, 260, 32, NAVY, CYAN, ease(prog(t, 0.3, 0.4)))
    k = k_of(t, st)
    # hospital bed + patient
    a = ease(prog(t, 0.5, 0.5))
    cr.new_path(); rrect(cr, 260, 700, 640, 44, 12); cr.set_source_rgba(1, 1, 1, a); cr.fill()
    cr.new_path(); cr.rectangle(272, 744, 16, 90); cr.rectangle(872, 744, 16, 90); cr.fill()
    cr.new_path(); cr.arc(330, 670, 38, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.new_path(); rrect(cr, 365, 655, 500, 50, 22); cr.set_source_rgba(*CYAN, a); cr.fill()
    cool = ease(prog(t, s_at(st, 1) + 2, 4))
    thermometer(cr, 1000, 820, 260, 0.9 - 0.55 * cool, a)
    glow_circle(cr, 580, 640, 330, HOT, 0.3 * (1 - cool) * a)
    if k >= 1:
        lt = t - st[1]; b = ease(prog(lt, 0.2, 0.5))
        # air machine: piston compresses air, then expands → cold blast
        cr.new_path(); rrect(cr, 1150, 420, 520, 220, 24); cr.set_source_rgba(0.3, 0.33, 0.45, b); cr.fill()
        sq = 0.5 + 0.5 * math.sin(lt * 3)
        cr.new_path(); cr.rectangle(1180, 450, 200 - 120 * sq, 160); cr.set_source_rgba(*temp_col(0.3 + 0.6 * sq), b); cr.fill()
        cr.new_path(); cr.rectangle(1380 - 120 * sq, 440, 22, 180); cr.set_source_rgba(*STEEL, b); cr.fill()
        text(cr, "SQUEEZE AIR", 1300, 400, 32, HOT, HEAD, alpha=b, spacing=2)
        text(cr, "LET IT EXPAND", 1560, 400, 32, COLD, HEAD, alpha=b, spacing=2)
        for i in range(6):
            p = ((lt * 0.5 + i / 6) % 1)
            cr.new_path(); cr.arc(1500 - p * 600, 560 + 60 * math.sin(p * 5 + i), 12, 0, 6.283); cr.set_source_rgba(*COLD, b * (1 - p)); cr.fill()
        for i in range(3): ice_block(cr, 1460 + i * 70, 680, 60, 60, ease(prog(lt, 4 + i * 0.5, 0.5)))
    if k >= 2: banner(cr, "US PATENT, 1851", 1400, 860, AMBER, s_at(st, 2), t, 52)

def sc_absorption(cr, t, st, dur, v):
    title_block(cr, "FERDINAND CARRÉ, 1859", 180, t, 80, AMBER)
    pill(cr, "ABSORPTION REFRIGERATION", W / 2, 260, 34, NAVY, CYAN, ease(prog(t, 0.3, 0.4)))
    a = ease(prog(t, 0.6, 0.6))
    # flame heating a vessel of ammonia-water, ammonia gas travelling to a cold coil, back to absorber
    cr.new_path(); rrect(cr, 380, 470, 260, 300, 30); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    cr.new_path(); cr.rectangle(395, 600, 230, 155); cr.set_source_rgba(*ICE_D, 0.8 * a); cr.fill()
    for i in range(5):
        fl = 30 + 15 * math.sin(t * 9 + i)
        cr.new_path(); cr.move_to(420 + i * 45, 800); cr.curve_to(400 + i * 45, 800 - fl, 440 + i * 45, 800 - fl * 1.4, 430 + i * 45, 800 - fl * 1.8)
        cr.curve_to(450 + i * 45, 800 - fl, 450 + i * 45, 800, 420 + i * 45, 800); cr.set_source_rgba(*AMBER, a); cr.fill()
    text(cr, "HEAT", 510, 860, 40, AMBER, HEAD, alpha=a, spacing=2)
    text(cr, "AMMONIA + WATER", 510, 450, 30, SOFT, HEAD, alpha=a, spacing=1)
    cr.new_path(); cr.move_to(640, 520); cr.curve_to(900, 420, 1150, 420, 1300, 520); cr.set_source_rgba(*HOT, a); cr.set_line_width(12); cr.stroke()
    cr.new_path(); cr.move_to(1300, 760); cr.curve_to(1150, 860, 900, 860, 640, 720); cr.set_source_rgba(*COLD, a); cr.set_line_width(12); cr.stroke()
    for i in range(6):
        u = ((t * 0.15 + i / 6) % 1)
        molecule(cr, 640 + 660 * u, 520 - math.sin(u * math.pi) * 75, 12, PINK, a)
    cr.new_path()
    for j in range(9): cr.line_to(1300 + (60 if j % 2 else -10), 520 + j * 30)
    cr.set_source_rgba(*COLD, a); cr.set_line_width(12); cr.stroke()
    for k in range(4): snowflake(cr, 1460, 520 + k * 70, 18, a, t)
    text(cr, "COLD!", 1560, 660, 48, ICE, HEAD, alpha=a, spacing=2)
    banner(cr, "NO PUMP: HEAT DRIVES THE CYCLE", 1300, 900 - 40, GREEN, 4.0, t, 36, rot=0)

# ---------- ch5 ----------
def sc_voyage(cr, t, st, dur, v):
    title_block(cr, "FROZEN ACROSS THE OCEAN", 180, t, 80, AMBER)
    k = k_of(t, st)
    if k == 0:
        # map: southern countries with sheep/cattle to Europe
        pts = [("ARGENTINA", 560, 700), ("AUSTRALIA", 1480, 680), ("NEW ZEALAND", 1700, 780), ("EUROPE", 1000, 330)]
        for i, (nm, x, y) in enumerate(pts):
            a = ease(prog(t, 0.6 + i * 0.6, 0.4)); col = AMBER if nm == "EUROPE" else GREEN
            cr.new_path(); cr.arc(x, y, 50, 0, 6.283); cr.set_source_rgba(*col, 0.3 * a); cr.fill()
            cr.new_path(); cr.arc(x, y, 16, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
            text(cr, nm, x, y - 34, 36, WHITE, HEAD, alpha=a, spacing=2)
            if nm != "EUROPE":
                for j in range(4):  # little sheep
                    sx = x - 60 + j * 40; sy = y + 50
                    cr.new_path(); cr.arc(sx, sy, 14, 0, 6.283); cr.set_source_rgba(1, 1, 1, a); cr.fill()
                    cr.new_path(); cr.arc(sx + 13, sy - 4, 7, 0, 6.283); cr.set_source_rgba(0.2, 0.2, 0.25, a); cr.fill()
        if t > 5: banner(cr, "HOW TO GET THE MEAT TO EUROPE?", W / 2, 880, PINK, 6.0, t, 44, rot=0)
    else:
        sea(cr, 0, W, 720, t, 1)
        lt = t - st[1]
        yr = "1877" if k == 1 else "1882"
        p = clamp((t - st[1]) / max(1, (st[-1] + 6 - st[1])))
        ship(cr, 260 + 1300 * p, 720, 0.8, 1, t, "meat")
        bigk = back(prog(t, s_at(st, min(k, 2)) - 0.1, 0.5))
        cr.save(); cr.translate(W / 2, 340); cr.scale(bigk, bigk); text(cr, yr, 0, 0, 120, WHITE, HEAD, spacing=6); cr.restore()
        lab = "FRENCH SHIPS: SOUTH AMERICA → FRANCE" if k == 1 else "THE DUNEDIN: NEW ZEALAND → LONDON"
        pill(cr, lab, W / 2, 420, 36, NAVY, CYAN, ease(prog(t, s_at(st, min(k, 2)), 0.4)))
        if k >= 3:
            days = int(98 * ease(prog(t, st[3], 4.0)))
            text(cr, f"DAY {days}", 1700, 300, 60, AMBER, HEAD, spacing=3)
        if k >= 4: banner(cr, "THE COLD CHAIN IS BORN", W / 2, 940 - 60, GREEN, s_at(st, 4), t, 50, rot=0)

# ---------- ch6 ----------
def sc_homefridge(cr, t, st, dur, v):
    title_block(cr, "THE FRIDGE COMES HOME", 180, t, 80, AMBER)
    k = k_of(t, st)
    # kitchen cabinet upstairs, noisy machine in basement with pipes
    a = ease(prog(t, 0.3, 0.5))
    cr.new_path(); cr.rectangle(300, 760, 1320, 10); cr.set_source_rgba(*SOFT, 0.6 * a); cr.fill()
    text(cr, "KITCHEN", 360, 300, 36, SOFT, HEAD, align="l", alpha=a, spacing=2)
    text(cr, "BASEMENT", 360, 830, 36, SOFT, HEAD, align="l", alpha=a, spacing=2)
    cr.new_path(); rrect(cr, 640, 340, 300, 400, 16); cr.set_source_rgba(*CREAM, a); cr.fill()
    cr.new_path(); rrect(cr, 880, 480, 22, 80, 8); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    if k >= 1:
        b = ease(prog(t, s_at(st, 1), 0.5)); shake = 3 * math.sin(t * 40)
        cr.new_path(); rrect(cr, 620 + shake, 800, 340, 110, 14); cr.set_source_rgba(0.35, 0.38, 0.45, b); cr.fill()
        cr.new_path(); cr.arc(700 + shake, 855, 36, 0, 6.283); cr.set_source_rgba(*AMBER, b); cr.fill()
        for x in (760, 820):
            cr.new_path(); cr.move_to(x, 800); cr.line_to(x, 740); cr.set_source_rgba(*STEEL, b); cr.set_line_width(10); cr.stroke()
        text(cr, "RATTLE! HUM!", 1150, 870, 44, PINK, HEAD, alpha=b * (0.6 + 0.4 * math.sin(t * 8)), spacing=2)
        pill(cr, "EXPENSIVE + NOISY", 1300, 480, 40, NAVY, PINK, b)
    if k >= 2:
        for i, nm in enumerate(["KELVINATOR", "FRIGIDAIRE"]):
            pill(cr, nm, 1300, 600 + i * 90, 40, NAVY, [CYAN, GREEN][i], ease(prog(t, s_at(st, 2) + i * 1.0, 0.4)))

def sc_monitortop(cr, t, st, dur, v):
    title_block(cr, "1927: THE MONITOR TOP", 180, t, 80, AMBER)
    pill(cr, "GENERAL ELECTRIC", W / 2, 260, 34, NAVY, CYAN, ease(prog(t, 0.3, 0.4)))
    glow_circle(cr, 640, 620, 380, CYAN, 0.2)
    monitor_top(cr, 640, 950, 0.95 * back(prog(t, 0.2, 0.7)), 1, t)
    pill(cr, "SEALED MACHINE ON TOP", 1340, 420, 38, NAVY, AMBER, ease(prog(t, 3.0, 0.4)))
    if len(st) > 1:
        lt = t - st[1]
        n = int(525 - 325 * ease(prog(lt, 3.0, 3.0)))
        text(cr, f"${n}", 1340, 620, 140, WHITE, HEAD, alpha=ease(prog(lt, 0.2, 0.4)), spacing=4)
        text(cr, "price falls over the years", 1340, 690, 36, SOFT, alpha=ease(prog(lt, 3.0, 0.4)))
        banner(cr, "1950s: MOST US HOMES HAVE ONE", 1340, 830, GREEN, st[1] + 6.0, t, 40)

def sc_leak(cr, t, st, dur, v):
    title_block(cr, "A DANGEROUS SECRET", 180, t, 84, AMBER)
    k = k_of(t, st)
    gases = [("AMMONIA", "TOXIC"), ("SULPHUR DIOXIDE", "TOXIC"), ("METHYL CHLORIDE", "TOXIC + FLAMMABLE")]
    for i, (g, d) in enumerate(gases):
        a = ease(prog(t, 2.0 + i * 0.8, 0.4)); y = 360 + i * 150
        cr.new_path(); rrect(cr, 260, y - 50, 640, 110, 24); cr.set_source_rgba(1, 1, 1, 0.08 * a); cr.fill()
        # warning triangle
        cr.new_path(); cr.move_to(330, y - 34); cr.line_to(370, y + 36); cr.line_to(290, y + 36); cr.close_path(); cr.set_source_rgba(*AMBER, a); cr.fill()
        text(cr, "!", 330, y + 28, 46, NAVY, HEAD, alpha=a)
        text(cr, g, 400, y + 2, 40, WHITE, HEAD, align="l", alpha=a, spacing=2)
        text(cr, d, 400, y + 40, 28, PINK, align="l", alpha=a)
    fridge(cr, 1380, 900, 0.9, 1, t=t, food=False)
    if k >= 1 or t > 6:
        for i in range(10):
            p = ((t * 0.3 + i / 10) % 1)
            cr.new_path(); cr.arc(1560 + p * 200 + 30 * math.sin(t + i), 800 - p * 500, 30 + 40 * p, 0, 6.283)
            cr.set_source_rgba(0.75, 0.9, 0.3, 0.35 * (1 - p)); cr.fill()
        text(cr, "LEAK!", 1700, 360, 60, (0.75, 0.9, 0.3), HEAD, spacing=3)
    if k >= 1:
        lt = t - st[1]
        pill(cr, "EINSTEIN & SZILARD: NO MOVING PARTS", 580, 860, 32, NAVY, CYAN, ease(prog(lt, 3.0, 0.4)))
        banner(cr, "PATENTED 1930", 580, 760 - 20, GREEN, st[1] + 7.5, t, 40)

# ---------- ch7 ----------
def cfc(cr, x, y, s, a=1.0, rot=0.0, split=0.0):
    """CF2Cl2 molecule: carbon centre, 2 F (green), 2 Cl (yellow-green). split pulls one Cl away."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    atoms = [(-60, -40, (0.55, 0.95, 0.5), "F"), (60, -40, (0.55, 0.95, 0.5), "F"), (-60, 50, (0.85, 0.95, 0.2), "Cl"), (60 + 120 * split, 50 + 60 * split, (0.85, 0.95, 0.2), "Cl")]
    for ax, ay, col, lab in atoms:
        cr.new_path(); cr.move_to(0, 0); cr.line_to(ax, ay); cr.set_source_rgba(1, 1, 1, 0.6 * a * (1 - split if lab == "Cl" and ax > 100 else 1)); cr.set_line_width(8); cr.stroke()
    for ax, ay, col, lab in atoms:
        molecule(cr, ax, ay, 30, col, a); text(cr, lab, ax, ay + 10, 26, NAVY, HEAD, alpha=a)
    molecule(cr, 0, 0, 36, (0.4, 0.4, 0.45), a); text(cr, "C", 0, 12, 30, WHITE, HEAD, alpha=a)
    cr.restore(); cr.new_path()

def sc_freon(cr, t, st, dur, v):
    title_block(cr, "THE MIRACLE GAS", 180, t, 84, AMBER)
    pill(cr, "1930  •  THOMAS MIDGLEY & TEAM", W / 2, 260, 34, NAVY, CYAN, ease(prog(t, 0.3, 0.4)))
    cfc(cr, 600, 600, 1.6 * back(prog(t, 0.5, 0.6)), 1, 0.2 * math.sin(t))
    text(cr, "CFC", 600, 860, 60, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 1.2, 0.4)))
    k = k_of(t, st)
    if k >= 1:
        lt = t - st[1]
        for i, (lab, col) in enumerate([("NOT TOXIC  ✓", GREEN), ("DOES NOT BURN  ✓", GREEN), ("SOLD AS FREON", AMBER)]):
            pill(cr, lab, 1340, 400 + i * 110, 42, NAVY, col, ease(prog(lt, 0.2 + i * 1.0, 0.4)))
        # candle being blown out
        ca = ease(prog(lt, 4.5, 0.4)); out = prog(lt, 6.5, 0.6)
        cr.new_path(); rrect(cr, 1320, 760, 40, 120, 6); cr.set_source_rgba(*CREAM, ca); cr.fill()
        if out < 1:
            fl = 1 - out
            cr.new_path(); cr.move_to(1340, 760); cr.curve_to(1320, 740, 1335, 710, 1340, 700 + 20 * out); cr.curve_to(1345, 710, 1360, 740, 1340, 760)
            cr.set_source_rgba(*AMBER, ca * fl); cr.fill()
        else:
            for i in range(3): heat_wave(cr, 1340, 750, 1340 + 20 * i - 20, 640, SOFT, t + i, 0.5 * ca, 4, 6, False)
    if k >= 2: banner(cr, "THE PERFECT SOLUTION?", 1340, 330 - 60, PINK, s_at(st, 2) + 2.5, t, 40, rot=0)

def sc_ozone(cr, t, st, dur, v):
    title_block(cr, "THE OZONE LAYER", 180, t, 84, AMBER)
    k = k_of(t, st)
    cx, cy, R = 560, 560, 230
    earth(cr, cx, cy, R, 1, t)
    hole = ease(prog(t, s_at(st, 2), 2.0))
    # ozone shell
    cr.new_path(); cr.arc(cx, cy, R + 45, 0, 6.283); cr.set_source_rgba(*CYAN, 0.35); cr.set_line_width(26); cr.stroke()
    if hole > 0:
        cr.new_path(); cr.arc(cx, cy, R + 45, math.pi / 2 - 0.5 * hole, math.pi / 2 + 0.5 * hole); cr.set_source_rgba(0.6, 0.2, 0.7, 0.9); cr.set_line_width(30); cr.stroke()
        text(cr, "OZONE HOLE: ANTARCTICA", cx, cy + R + 110, 34, PINK, HEAD, spacing=2, alpha=hole)
    text(cr, "OZONE LAYER", cx, cy - R - 70, 36, CYAN, HEAD, spacing=2)
    # sun with UV rays
    glow_circle(cr, 1780, 300, 160, AMBER, 0.6)
    for i in range(3):
        heat_wave(cr, 1660, 280 + i * 60, cx + R + 80, cy - 140 + i * 90, (0.75, 0.4, 1.0), t + i, 0.9, 5, 10)
    pill(cr, "UV LIGHT", 1700, 470, 32, NAVY, (0.75, 0.5, 1.0), 1)
    if k >= 0:
        pill(cr, "1974  •  MOLINA & ROWLAND", 1300, 260, 34, NAVY, CYAN, ease(prog(t, 0.5, 0.4)))
        for i in range(4):
            p = ((t * 0.12 + i / 4) % 1)
            cfc(cr, 1000 + 100 * i - p * 80, 900 - p * 560, 0.45, ease(prog(t, 1.5, 0.5)) * (1 - p) * 0.9 if k < 1 else 0.0, t * 0.5 + i)
    if k >= 1:
        lt = t - st[1]
        sp = ease(prog(lt, 3.0, 1.0))
        cfc(cr, 1150, 600, 0.9, 1, 0.1, split=sp)
        if sp > 0.5:
            # chlorine destroying ozone (O3 triplets)
            for i in range(4):
                p = clamp(lt - 5.0 - i * 0.8)
                ox, oy = 1430 + (i % 2) * 140, 520 + (i // 2) * 160
                a = 1 - ease(p)
                for j in range(3): molecule(cr, ox + (j - 1) * 30 * (1 + p * 3), oy + (j == 1) * -20, 18, (0.5, 0.75, 1.0), a)
            text(cr, "1 CHLORINE ATOM → THOUSANDS OF OZONE MOLECULES", 1350, 860, 30, WHITE, HEAD, alpha=ease(prog(lt, 6, 0.4)), spacing=1)

def sc_heatflow(cr, t, st, dur, v):
    title_block(cr, "HEAT FLOWS DOWNHILL", 180, t, 84, AMBER)
    k = k_of(t, st)
    # hot block and cold block
    a = ease(prog(t, 0.3, 0.5))
    cr.new_path(); rrect(cr, 300, 400, 360, 360, 30); cr.set_source_rgba(*HOT, a); cr.fill()
    cr.new_path(); rrect(cr, 1260, 400, 360, 360, 30); cr.set_source_rgba(*COLD, a); cr.fill()
    text(cr, "WARM", 480, 600, 70, WHITE, HEAD, alpha=a, spacing=3); text(cr, "COLD", 1440, 600, 70, WHITE, HEAD, alpha=a, spacing=3)
    if k == 0:
        for i in range(3): heat_wave(cr, 700, 480 + i * 100, 1220, 480 + i * 100, HOT, t + i, ease(prog(t, 2 + i * 0.2, 0.4)))
        pill(cr, "ON ITS OWN: WARM → COLD", W / 2, 860, 40, NAVY, AMBER, ease(prog(t, 3, 0.4)))
    else:
        lt = t - st[1]
        cr.new_path(); rrect(cr, 300, 400, 360, 360, 30); cr.set_source_rgba(0.98, 0.6, 0.3, a); cr.fill()
        text(cr, "KITCHEN", 480, 600, 60, WHITE, HEAD, alpha=a, spacing=3)
        cr.new_path(); rrect(cr, 1260, 400, 360, 360, 30); cr.set_source_rgba(*COLD, a); cr.fill(); text(cr, "FRIDGE", 1440, 600, 60, WHITE, HEAD, alpha=a, spacing=3)
        for i in range(3): heat_wave(cr, 1220, 480 + i * 100, 700, 480 + i * 100, HOT, -t + i, ease(prog(lt, 0.5 + i * 0.2, 0.4)))
        # pump icon with energy bolt
        b = ease(prog(lt, 3.0, 0.4))
        cr.new_path(); cr.move_to(970, 300); cr.line_to(930, 380); cr.line_to(965, 380); cr.line_to(940, 450); cr.line_to(1010, 360); cr.line_to(975, 360); cr.line_to(1000, 300); cr.close_path()
        cr.set_source_rgba(*AMBER, b); cr.fill()
        pill(cr, "PUSHING HEAT UPHILL TAKES ENERGY", W / 2, 860, 40, NAVY, PINK, b)

def sc_pressure(cr, t, st, dur, v):
    title_block(cr, "BOILING POINT & PRESSURE", 180, t, 80, AMBER)
    k = k_of(t, st)
    if k == 0:
        # flask of isobutane boiling on ice
        a = ease(prog(t, 0.3, 0.5))
        cr.new_path(); cr.move_to(840, 400); cr.line_to(840, 520); cr.line_to(720, 800); cr.line_to(1200, 800); cr.line_to(1080, 520); cr.line_to(1080, 400); cr.close_path()
        cr.set_source_rgba(0.8, 0.95, 1, 0.15 * a); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, 0.7 * a); cr.set_line_width(5); cr.stroke()
        cr.new_path(); cr.move_to(760, 700); cr.line_to(1160, 700); cr.line_to(1200, 800); cr.line_to(720, 800); cr.close_path(); cr.set_source_rgba(*ICE_D, 0.7 * a); cr.fill()
        rnd = random.Random(1)
        for i in range(14):
            p = ((t * 0.8 + rnd.random()) % 1)
            cr.new_path(); cr.arc(rnd.uniform(780, 1140), 790 - p * 120, 7, 0, 6.283); cr.set_source_rgba(1, 1, 1, a * (1 - p)); cr.set_line_width(3); cr.stroke()
        text(cr, "ISOBUTANE", 960, 370, 44, WHITE, HEAD, alpha=a, spacing=2)
        thermometer(cr, 1400, 780, 300, 0.05, a, COLD)
        text(cr, "BOILS AT -12 °C", 1550, 560, 44, ICE, align="l", alpha=ease(prog(t, 3, 0.4)))
        text(cr, "(normal air pressure)", 1550, 610, 30, SOFT, align="l", alpha=ease(prog(t, 3.5, 0.4)))
    else:
        lt = t - st[1]
        # pressure gauge dial with needle; boiling point readout
        sw = 0.5 + 0.5 * math.sin(lt * 0.9 - 1.5)
        cx, cy = 620, 600
        cr.new_path(); cr.arc(cx, cy, 220, 0, 6.283); cr.set_source_rgba(0.08, 0.1, 0.22, 0.95); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.6); cr.set_line_width(8); cr.stroke()
        cr.new_path(); cr.arc(cx, cy, 180, math.pi * 0.8, math.pi * 2.2); cr.set_source_rgba(*SOFT, 0.3); cr.set_line_width(18); cr.stroke()
        ang = math.pi * 0.8 + sw * math.pi * 1.4
        cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + 170 * math.cos(ang), cy + 170 * math.sin(ang)); cr.set_source_rgb(*PINK); cr.set_line_width(10); cr.stroke()
        text(cr, "PRESSURE", cx, cy + 120, 40, WHITE, HEAD, spacing=2)
        text(cr, "LOW", cx - 150, cy + 220 + 50, 32, COLD, HEAD); text(cr, "HIGH", cx + 150, cy + 220 + 50, 32, HOT, HEAD)
        bp = -40 + 100 * sw
        text(cr, "BOILING POINT", 1300, 440, 44, WHITE, HEAD, spacing=2)
        text(cr, f"{bp:+.0f} °C", 1300, 590, 130, temp_col(sw), HEAD, spacing=4)
        text(cr, "low pressure → boils colder", 1300, 680, 36, COLD, alpha=1 - sw * 0.6)
        text(cr, "high pressure → stays liquid when hot", 1300, 730, 36, HOT, alpha=0.4 + sw * 0.6)
        if k >= 2: banner(cr, "EVEREST: WATER BOILS AT ~70 °C", 1300, 850, AMBER, s_at(st, 2), t, 40, rot=0)

def sc_cycle(cr, t, st, dur, v):
    title_block(cr, "THE REFRIGERATION CYCLE", 170, t, 76, AMBER)
    k = k_of(t, st)
    step = k if k < 4 else -1
    cycle_diagram(cr, 640, 360, 1280, 760, t, ease(prog(t, 0.2, 0.6)), step=step, size=32)
    notes = ["LOW PRESSURE: BOILS, SOAKS UP HEAT", "SQUEEZED: HOT, HIGH-PRESSURE GAS", "GIVES HEAT TO THE ROOM, TURNS LIQUID", "PRESSURE DROPS: VERY COLD AGAIN"]
    if step >= 0:
        col = [COLD, AMBER, HOT, PINK][step]
        pill(cr, f"STEP {step + 1}:  " + notes[step], W / 2, 922, 32, NAVY, col, ease(prog(t, st[step], 0.4)))
    else:
        banner(cr, "ROUND AND ROUND: A HEAT BUCKET", W / 2, 915, GREEN, s_at(st, 4), t, 40, rot=0)
        # bucket icon moving heat out of box
    if step == 2 or step < 0:
        for i in range(3): heat_wave(cr, 1400, 440 + i * 110, 1700, 400 + i * 110, HOT, t + i, 0.9)
    if step == 0:
        for i in range(3): heat_wave(cr, 300, 440 + i * 110, 560, 460 + i * 110, HOT, t + i, 0.8, amp=8)
        apple(cr, 280, 470, 1.1, 1); milk(cr, 280, 700, 1.0, 1)

def sc_coldchain(cr, t, st, dur, v):
    title_block(cr, "THE COLD CHAIN", 180, t, 84, AMBER)
    k = k_of(t, st)
    stages = ["FARM", "TRUCK", "SHIP", "WAREHOUSE", "SHOP"]
    for i, s in enumerate(stages):
        a = ease(prog(t, 0.6 + i * 0.7, 0.4)); x = 260 + i * 350
        cr.new_path(); cr.arc(x, 640, 110, 0, 6.283); cr.set_source_rgba(*COLD, 0.18 * a); cr.fill_preserve(); cr.set_source_rgba(*COLD, a); cr.set_line_width(4); cr.stroke()
        if i < 4: arrow(cr, x + 120, 640, x + 225, 640, ICE, 6, a, 20)
        text(cr, s, x, 810, 36, WHITE, HEAD, alpha=a, spacing=2)
        if i == 0: apple(cr, x - 30, 650, 1.3, a); apple(cr, x + 35, 660, 1.1, a, (0.95, 0.75, 0.2))
        elif i == 1: truck(cr, x + 10, 700, 0.33, a, t)
        elif i == 2:
            cr.new_path(); cr.move_to(x - 90, 640); cr.line_to(x + 90, 640); cr.line_to(x + 65, 690); cr.line_to(x - 65, 690); cr.close_path(); cr.set_source_rgba(*SOFT, a); cr.fill()
            for j in range(3): ice_block(cr, x - 70 + j * 48, 596, 42, 42, a)
        elif i == 3:
            for j in range(6): ice_block(cr, x - 70 + (j % 3) * 48, 600 + (j // 3) * 48, 42, 42, a)
        else: milk(cr, x - 30, 690, 1.2, a); fish(cr, x + 30, 640, 0.8, a)
    snowflake(cr, 960, 400, 40, ease(prog(t, 3, 0.5)), t * 0.4)
    if k >= 1:
        lt = t - st[1]
        for i in range(3): vial(cr, 1500 + i * 60, 400, 1.0, ease(prog(lt, 0.3 + i * 0.2, 0.4)), [CYAN, PINK, GREEN][i])
        pill(cr, "VACCINES & MEDICINES", 1560, 290, 34, NAVY, PINK, ease(prog(lt, 0.5, 0.4)))

def sc_count(cr, t, st, dur, v):
    for i in range(30):
        rnd = random.Random(i + 3); x = rnd.uniform(100, 1820); y = 150 + ((rnd.random() + t * 0.05) % 1) * 900
        snowflake(cr, x, y, rnd.uniform(12, 30), 0.5, t * 0.3 + i)
    cr.new_path(); rrect(cr, W / 2 - 640, 300, 1280, 470, 40); cr.set_source_rgba(0.03, 0.05, 0.14, 0.9); cr.fill()
    a = back(prog(t, 0.4, 0.5)); cr.save(); cr.translate(W / 2, 500); cr.scale(a, a)
    text(cr, v["n"], 0, 0, 160, AMBER, HEAD, spacing=6); cr.restore()
    text(cr, v["label"], W / 2, 590, 46, WHITE, alpha=ease(prog(t, 0.8, 0.4)))
    if len(st) > 1:
        pill(cr, "~20% OF THE WORLD'S ELECTRICITY", W / 2 - 300, 690, 32, NAVY, CYAN, ease(prog(t, st[1], 0.4)))
        pill(cr, "~12% OF FOOD LOST: NOT ENOUGH COLD", W / 2 + 300, 690, 32, NAVY, PINK, ease(prog(t, st[1] + 4.5, 0.4)))
    if len(st) > 2: banner(cr, "CLEANER  •  MORE EFFICIENT  •  SOLAR", W / 2, 870, GREEN, st[2], t, 44, rot=0)

def sc_recap(cr, t, st, dur, v):
    title_block(cr, "THE JOURNEY OF COLD", 180, t, 84, AMBER)
    items = [("ICE HOUSES", 0), ("ICE SHIPS", 1), ("CULLEN'S PUMP", 2), ("THE LOOP", 3)]
    for i, (lab, kind) in enumerate(items):
        a = back(prog(t, 2.0 + i * 1.6, 0.5)); x = 330 + i * 420
        if a <= 0: continue
        cr.save(); cr.translate(x, 560); cr.scale(a, a)
        cr.new_path(); rrect(cr, -180, -230, 360, 400, 30); cr.set_source_rgba(1, 1, 1, 0.07); cr.fill_preserve(); cr.save(); cr.clip()
        if kind == 0: yakhchal(cr, 0, 60, 0.36, 1, t, cut=0)
        elif kind == 1: sea(cr, -170, 170, 60, t, 1); ship(cr, 0, 60, 0.4, 1, t, "ice")
        elif kind == 2: bell_jar(cr, 0, 70, 0.55, 1, t, boil=1, frost=1)
        else: cycle_diagram(cr, -110, -130, 110, 50, t, 1, labels=False, box=False)
        cr.restore()
        text(cr, lab, 0, 140, 40, WHITE, HEAD, spacing=2); cr.restore()
    if len(st) > 1:
        fridge(cr, 1780, 950, 0.4, ease(prog(t, st[1], 0.4)), door=ease(prog(t, st[1] + 0.3, 0.6)), t=t, cold=1)
        banner(cr, "NOT BAD FOR A BOX IN THE KITCHEN!", W / 2 - 150, 880, AMBER, st[1], t, 44, rot=0)

L.SCENES.update(title=sc_title, spoil=sc_spoil, yakhchal=sc_yakhchal, pot=sc_pot, icetrade=sc_icetrade, icebox=sc_icebox,
                evaporation=sc_evaporation, cullen=sc_cullen, loop=sc_loop, gorrie=sc_gorrie, absorption=sc_absorption,
                voyage=sc_voyage, homefridge=sc_homefridge, monitortop=sc_monitortop, leak=sc_leak, freon=sc_freon,
                ozone=sc_ozone, heatflow=sc_heatflow, pressure=sc_pressure, cycle=sc_cycle, coldchain=sc_coldchain,
                count=sc_count, recap=sc_recap)
