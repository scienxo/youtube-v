"""Short #7: The Refrigerator. Uses fridge_parts.py."""
import math, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from fridge_parts import (fridge, monitor_top, icebox, ice_block, snowflake, yakhchal, molecule, thermometer, heat_wave, arrow,
                          bell_jar, vac_pump, cycle_diagram, bacterium, temp_col, COLD, HOT, ICE)

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def hook(cr, t, rel, dur):
    glow_circle(cr, 540, 820, 520, COLD, 0.25)
    door = ease(prog(t, 0.4, 0.8))
    fridge(cr, 470, 1130, 1.15 * back(prog(t, 0, 0.6)), 1, door=door, t=t, coils=ease(prog(t, 2.4, 0.8)), cold=door)
    if t > 2.4:
        for i in range(3):
            heat_wave(cr, 700, 640 + i * 150, 1000, 590 + i * 150, HOT, t + i, ease(prog(t, 2.5 + i * 0.2, 0.4)))
    text(cr, "IT DOESN'T MAKE COLD", 540, 330, 82, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    if t > 2.0:
        b = back(prog(t, 2.0, 0.5)); cr.save(); cr.translate(540, 1300); cr.rotate(-0.04); cr.scale(b, b)
        rrect(cr, -330, -70, 660, 130, 26); cr.set_source_rgb(*AMBER); cr.fill()
        text(cr, "IT MOVES HEAT!", 0, 22, 76, NAVY, HEAD, spacing=3); cr.restore()

def old(cr, t, rel, dur):
    text(cr, "ANCIENT PERSIA", 540, 330, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "THE YAKHCHAL ICE HOUSE", 540, 420, 40, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    # desert sun
    glow_circle(cr, 900, 600, 130, AMBER, 0.6)
    yakhchal(cr, 540, 990, 1.0 * back(prog(t, 0.2, 0.7)), 1, t, cut=ease(prog(t, 2.5, 1.0)), ice=prog(t, 3.0, 3.0))
    if t > 5.5:
        thermometer(cr, 930, 960, 200, 0.15, ease(prog(t, 5.5, 0.4)), COLD)
        pill(cr, "ICE FOR MONTHS", 540, 1290, 46, NAVY, GREEN, ease(prog(t, 5.8, 0.4)))

def cullen(cr, t, rel, dur):
    k2 = at(rel, 1)
    text(cr, "THE MID-1700s", 540, 330, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "WILLIAM CULLEN  •  SCOTLAND", 540, 420, 38, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    boil = ease(prog(t, 2.0, 1.0)); frost = ease(prog(t, k2 + 1.0, 1.5))
    bell_jar(cr, 430, 1080, 1.25, 1, t, boil=boil, frost=frost)
    vac_pump(cr, 900, 1100, 0.9, 1, t, run=ease(prog(t, 1.0, 0.6)))
    text(cr, "VACUUM", 900, 1170, 40, SOFT, HEAD, spacing=2)
    if t > 2.2: pill(cr, "ETHER BOILS", 430, 520, 44, NAVY, PINK, ease(prog(t, 2.2, 0.4)))
    if t > k2:
        lt = t - k2
        for i in range(3):
            heat_wave(cr, 140, 760 + i * 90, 280, 860 + i * 30, HOT, t + i, ease(prog(lt, i * 0.2, 0.4)), amp=8)
        b = back(prog(lt, 1.8, 0.5)); cr.save(); cr.translate(540, 1280); cr.rotate(-0.04); cr.scale(b, b)
        rrect(cr, -380, -70, 760, 130, 26); cr.set_source_rgb(*GREEN); cr.fill()
        text(cr, "ARTIFICIAL COLD!", 0, 22, 72, NAVY, HEAD, spacing=3); cr.restore()

def gorrie(cr, t, rel, dur):
    text(cr, "1851", 540, 340, 130, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "DR JOHN GORRIE  •  FLORIDA", 540, 430, 40, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    a = ease(prog(t, 0.3, 0.5))
    # ice machine: big cylinder + flywheel, producing ice blocks on a conveyor
    cr.new_path(); rrect(cr, 150, 620, 360, 300, 30); cr.set_source_rgba(0.35, 0.38, 0.48, a); cr.fill()
    cr.new_path(); rrect(cr, 180, 650, 300, 60, 14); cr.set_source_rgba(*AMBER, a); cr.fill()
    cr.save(); cr.translate(330, 840); cr.rotate(t * 3)
    cr.new_path(); cr.arc(0, 0, 70, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.set_line_width(12); cr.stroke()
    for k in range(4):
        cr.new_path(); cr.move_to(0, 0); cr.line_to(70 * math.cos(k * 1.57), 70 * math.sin(k * 1.57)); cr.set_line_width(8); cr.stroke()
    cr.restore()
    cr.new_path(); cr.rectangle(500, 900, 450, 16); cr.set_source_rgba(*SOFT, a); cr.fill()
    for i in range(4):
        p = ((t * 0.25 + i / 4) % 1)
        ice_block(cr, 520 + p * 380, 820, 80, 80, a * min(1, (1 - p) * 4))
    # hospital bed with patient cooling
    if t > 3.4:
        b = ease(prog(t, 3.4, 0.5))
        cr.new_path(); rrect(cr, 260, 1090, 560, 40, 12); cr.set_source_rgba(1, 1, 1, b); cr.fill()
        cr.new_path(); cr.rectangle(270, 1130, 14, 70); cr.rectangle(796, 1130, 14, 70); cr.fill()
        cr.new_path(); cr.arc(330, 1065, 34, 0, 6.283); cr.set_source_rgba(*SOFT, b); cr.fill()
        cr.new_path(); rrect(cr, 360, 1050, 420, 44, 20); cr.set_source_rgba(*CYAN, b); cr.fill()
        thermometer(cr, 900, 1180, 160, 0.9 - 0.5 * ease(prog(t, 4.5, 2.5)), b)
        for i in range(4):
            p = ((t * 0.6 + i / 4) % 1)
            cr.new_path(); cr.arc(420 + i * 100, 960 + p * 70, 10, 0, 6.283); cr.set_source_rgba(*COLD, b * (1 - p)); cr.fill()

def home(cr, t, rel, dur):
    text(cr, "1927", 540, 340, 130, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "GENERAL ELECTRIC MONITOR TOP", 540, 430, 38, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    glow_circle(cr, 540, 850, 420, CYAN, 0.2)
    monitor_top(cr, 540, 1230, 1.1 * back(prog(t, 0.3, 0.7)), 1, t)
    if t > 3.2:
        b = back(prog(t, 3.2, 0.5)); cr.save(); cr.translate(540, 1300); cr.rotate(-0.04); cr.scale(b, b)
        rrect(cr, -360, -66, 720, 120, 26); cr.set_source_rgb(*PINK); cr.fill()
        text(cr, "FRIDGES COME HOME", 0, 20, 64, NAVY, HEAD, spacing=3); cr.restore()

def science(cr, t, rel, dur):
    k2 = at(rel, 1)
    text(cr, "HERE'S THE TRICK", 540, 330, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    step = 0 if t < k2 else (1 if t < k2 + 1.9 else (2 if t < k2 + 4.6 else 3))
    cycle_diagram(cr, 300, 620, 780, 1110, t, ease(prog(t, 0.2, 0.6)), step=step, size=32)
    if step == 0: pill(cr, "BOILS & SOAKS UP HEAT", 540, 1300, 44, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
    elif step == 1: pill(cr, "SQUEEZED = HOT GAS", 540, 1300, 44, NAVY, AMBER, 1)
    elif step == 2: pill(cr, "HEAT GOES INTO THE ROOM", 540, 1300, 44, NAVY, HOT, 1)
    else: pill(cr, "AND ROUND AGAIN!", 540, 1300, 44, NAVY, PINK, 1)

def today(cr, t, rel, dur):
    glow_circle(cr, 540, 800, 460, HOT, 0.18)
    fridge(cr, 430, 1180, 1.15, 1, door=0, t=t, coils=1.0)
    for i in range(4):
        heat_wave(cr, 680, 560 + i * 140, 980, 520 + i * 140, HOT, t + i, ease(prog(t, 0.2 + i * 0.15, 0.4)))
    text(cr, "WARM BACK?", 540, 330, 110, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    if t > 1.6:
        b = back(prog(t, 1.6, 0.5)); cr.save(); cr.translate(540, 1300); cr.rotate(-0.04); cr.scale(b, b)
        rrect(cr, -380, -66, 760, 120, 26); cr.set_source_rgb(*AMBER); cr.fill()
        text(cr, "YOUR FOOD'S HEAT!", 0, 20, 70, NAVY, HEAD, spacing=3); cr.restore()

SCENES = dict(hook=hook, old=old, cullen=cullen, gorrie=gorrie, home=home, science=science, today=today)
SERIES = "HOW IT WAS INVENTED #7"
NEXT = "Why Is Space Dark?"
