"""Short #4: The Light Bulb. Uses bulb_parts.py."""
import math, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from bulb_parts import bulb, led_bulb, candle, gas_lamp, electrons_on_path, bust, heat_rgb, OXY

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def hook(cr, t, rel, dur):
    on = at(rel, 1, 0.3)
    k = ease(prog(t, on, 0.8))
    # darken the street until the bulb arrives
    text(cr, "BEFORE ELECTRIC LIGHT", 540, 330, 76, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)) * (1 - k))
    cr.new_path(); cr.rectangle(0, 1180, W, 10); cr.set_source_rgba(*SOFT, 0.4); cr.fill()
    gas_lamp(cr, 170, 1180, 1.0, t, 1 - 0.6 * k)
    for i, xx in enumerate((420, 560, 700)):
        candle(cr, xx, 1180, 1.25, t, (1 - 0.6 * k) * ease(prog(t, 0.3 + i * 0.3, 0.4)), seed=i * 3)
    gas_lamp(cr, 930, 1180, 1.0, t + 1.3, 1 - 0.6 * k)
    if t > on - 0.4:
        s = back(prog(t, on - 0.4, 0.6))
        bulb(cr, 540, 690, 2.4 * s, heat=0.2 + 0.8 * k, t=t)
        p = back(prog(t, on + 0.5, 0.5)); cr.save(); cr.translate(540, 330); cr.scale(p, p)
        text(cr, "NIGHT INTO DAY", 0, 0, 110, WHITE, HEAD, spacing=4); cr.restore()

def many(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.4))
    text(cr, "WHO INVENTED IT?", 540, 330, 104, AMBER, HEAD, spacing=3, alpha=a)
    names = [("HUMPHRY DAVY", "1802", CYAN), ("WARREN DE LA RUE", "1840", GREEN), ("JOSEPH SWAN", "1879", PINK), ("THOMAS EDISON", "1879", AMBER), ("AND MANY MORE...", "", SOFT)]
    for i, (n, y, col) in enumerate(names):
        b = back(prog(t, 0.9 + i * 0.55, 0.45))
        if b <= 0: continue
        yy = 500 + i * 150
        cr.save(); cr.translate(540, yy); cr.scale(b, b)
        cr.new_path(); rrect(cr, -400, -55, 800, 110, 30); cr.set_source_rgba(1, 1, 1, 0.08); cr.fill_preserve(); cr.set_source_rgba(*col, 0.8); cr.set_line_width(4); cr.stroke()
        bulb(cr, -330, -12, 0.36, heat=0.9 if y else 0.0, glow=False)
        text(cr, n, -260, 18, 50, WHITE, HEAD, align="l", spacing=2)
        if y: text(cr, y, 370, 18, 50, col, HEAD, align="r", spacing=2)
        cr.restore()
    if t > at(rel, 1):
        pill(cr, "NEARLY 80 YEARS OF WORK", 540, 1265, 46, NAVY, AMBER, ease(prog(t, at(rel, 1), 0.4)))

def swan(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.4))
    text(cr, "ENGLAND", 540, 330, 110, PINK, HEAD, spacing=6, alpha=a)
    bust(cr, 300, 700, 210 * back(prog(t, 0.1, 0.6)), 1.0, PINK)
    pill(cr, "JOSEPH SWAN", 300, 990, 44, NAVY, PINK, ease(prog(t, 0.6, 0.4)))
    k = ease(prog(t, 2.0, 1.5))
    bulb(cr, 780, 640, 1.6 * back(prog(t, 0.6, 0.6)), heat=0.15 + 0.85 * k, filament="zig", t=t)
    pill(cr, "CARBON FILAMENT", 780, 1080, 40, NAVY, AMBER, ease(prog(t, 2.4, 0.4)))
    pill(cr, "NEWCASTLE  •  FEB 1879", 540, 1230, 46, NAVY, CYAN, ease(prog(t, 3.5, 0.4)))

def edison(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.4))
    text(cr, "AMERICA", 540, 330, 110, AMBER, HEAD, spacing=6, alpha=a)
    bust(cr, 290, 640, 190 * back(prog(t, 0.1, 0.6)), 1.0, AMBER)
    pill(cr, "THOMAS EDISON", 290, 900, 42, NAVY, AMBER, ease(prog(t, 0.6, 0.4)))
    # material cards flipping
    mats = ["PLATINUM", "PAPER", "CORK", "FISHING LINE", "COTTON THREAD"]
    k1 = at(rel, 1)
    if t < 5.5:
        i = min(len(mats) - 1, int(max(0, t - 1.4) / 0.8))
        bulb(cr, 790, 600, 1.3, heat=0.25 if i < 4 else 0.9, filament="loop", t=t, broken=(i < 4 and (t * 3) % 1 < 0.5))
        pill(cr, mats[i], 790, 1010, 40, NAVY, CYAN if i < 4 else GREEN, ease(prog(t, 1.2, 0.3)))
    else:
        bamboo = t > k1
        bulb(cr, 790, 600, 1.3, heat=0.92, filament="zig", t=t)
        hrs = 13.5 * ease(prog(t, 5.5, 1.5)) if not bamboo else 13.5 + (1200 - 13.5) * ease(prog(t, k1, 1.6))
        lab = f"{hrs:,.0f} HOURS" if bamboo else f"{hrs:.1f} HOURS"
        if not bamboo and hrs > 13.4: lab = "OVER 13 HOURS"
        if bamboo and hrs > 1199: lab = "OVER 1,200 HOURS"
        text(cr, lab, 760, 1040, 60, WHITE, HEAD, spacing=2)
        pill(cr, "CARBONIZED BAMBOO" if bamboo else "CARBONIZED COTTON  •  OCT 1879", 540, 1230, 42, NAVY, GREEN if bamboo else CYAN, 1)

def how(cr, t, rel, dur):
    text(cr, "HOW IT GLOWS", 540, 330, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    s2, s3 = at(rel, 1), at(rel, 2)
    heat = ease(prog(t, s2 - 0.3, 3.5)) if t > s2 - 0.3 else 0.05
    cx, cy, s = 540, 700, 2.0
    by = 1285
    cr.new_path(); rrect(cr, 430, by - 45, 220, 90, 16); cr.set_source_rgb(0.2, 0.22, 0.3); cr.fill()
    text(cr, "BATTERY", 540, by + 16, 40, AMBER, HEAD, spacing=2)
    L = [(430, by), (160, by), (160, cy + 320), (cx - 88, cy + 320)]
    R = [(cx + 88, cy + 320), (920, cy + 320), (920, by), (650, by)]
    cr.new_path(); cr.move_to(*L[0]); [cr.line_to(*q) for q in L[1:]]; cr.move_to(*R[0]); [cr.line_to(*q) for q in R[1:]]
    cr.set_source_rgba(*SOFT, 0.8); cr.set_line_width(8); cr.stroke()
    bulb(cr, cx, cy, s, heat=heat, filament="loop", t=t, glow=heat > 0.5)
    inner = [(cx - 88, cy + 320), (cx - 12 * s, cy + 140 * s), (cx - 6 * s, cy + 80 * s), (cx - 34 * s, cy - 10 * s), (cx - 20 * s, cy - 48 * s),
             (cx, cy - 57 * s), (cx + 20 * s, cy - 48 * s), (cx + 34 * s, cy - 10 * s), (cx + 6 * s, cy + 80 * s), (cx + 12 * s, cy + 140 * s), (cx + 88, cy + 320)]
    ea = ease(prog(t, 0.3, 0.5))
    electrons_on_path(cr, L + inner + R, t, n=30, speed=0.12 + 0.15 * heat, a=ea, r=8)
    if t < s2 - 0.3:
        pill(cr, "ELECTRONS FLOW", 540, 440, 44, NAVY, CYAN, ea)
    elif t < s3:
        h = heat
        lab = "RESISTANCE \u2192 HEAT" if h < 0.45 else ("RED HOT" if h < 0.6 else ("ORANGE..." if h < 0.85 else "WHITE HOT  2,000\u00b0C+"))
        pill(cr, lab, 540, 440, 44, NAVY, heat_rgb(max(0.55, h)), 1)
    else:
        ka = ease(prog(t, s3, 0.4))
        for i in range(9):
            ang = -2.9 + i * 0.72; Rr = 290 + 25 * abs(math.sin(t * 3 + i))
            px, py = cx + Rr * math.cos(ang), cy + Rr * math.sin(ang)
            cr.new_path(); cr.arc(px - 12, py, 14, 0, 6.283); cr.arc(px + 12, py, 14, 0, 6.283); cr.set_source_rgba(*OXY, ka); cr.fill()
        pill(cr, "NO OXYGEN INSIDE = NO BURNING", 540, 440, 42, NAVY, GREEN, ka)

METAL_C = (0.72, 0.74, 0.8)

def today(cr, t, rel, dur):
    a = back(prog(t, 0, 0.6)); cr.save(); cr.translate(540, 420); cr.scale(a, a)
    text(cr, "75% LESS ENERGY", 0, 0, 112, AMBER, HEAD, spacing=3); cr.restore()
    text(cr, "LED bulbs vs old bulbs", 540, 500, 50, WHITE, alpha=ease(prog(t, 0.4, 0.4)))
    bulb(cr, 290, 760, 1.35, heat=0.95, t=t)
    led_bulb(cr, 790, 760, 1.35, on=1, a=ease(prog(t, 0.6, 0.4)))
    # energy bars
    for i, (x, light, col, lab) in enumerate([(290, 0.1, AMBER, "OLD BULB"), (790, 0.6, CYAN, "LED")]):
        b = ease(prog(t, 1.0 + i * 0.3, 0.6))
        text(cr, lab, x, 1160, 46, col, HEAD, spacing=2, alpha=b)
    if t > at(rel, 1) - 2.5:
        pill(cr, "IT BEGAN WITH A GLOWING THREAD", 540, 1260, 40, NAVY, PINK, ease(prog(t, at(rel, 1) - 2.5, 0.4)))

SCENES = dict(hook=hook, many=many, swan=swan, edison=edison, how=how, today=today)
SERIES = "HOW IT WAS INVENTED #4"
NEXT = "The Airplane"
