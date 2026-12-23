"""Extra 16:9 scenes for the air-filled tyre long video (reusable: tyre drawing, molecules, layers, tread, airless)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo"); sys.path.insert(0, "/home/claude/scienxo/ep003")
import long as L
from long import *
from engine import ease_io
import cairocffi as cairo
import importlib.util
_spec = importlib.util.spec_from_file_location("tyre_parts", "/home/claude/scienxo/ep003/scenes.py")
T = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(T)
tyre, wheel_solid, cobbles, molecules, gatepost, tricycle = T.tyre, T.wheel_solid, T.cobbles, T.molecules, T.gatepost, T.tricycle
RUBBER, RIM = T.RUBBER, T.RIM

_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "tyre": return _old_title(cr, t, st, dur, v)
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1; cr.new_path(); cr.arc(520, 540, 200 + ph * 320, 0, 6.283)
        cr.set_source_rgba(*CYAN, 0.4 * (1 - ph)); cr.set_line_width(6); cr.stroke()
    s = back(prog(t, 0, 0.7)); tyre(cr, 520, 540, 290 * s, t * 0.8, 1, glow=AMBER, spokes=10)
    molecules(cr, 520, 540, 290 * s * 0.8, 290 * s * 0.98, t, n=0)
    a = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1300, 460); cr.scale(a, a)
    text(cr, v["t"], 0, 0, 120, WHITE, HEAD, spacing=4); cr.restore()
    a = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1300, 620); cr.scale(a, a)
    text(cr, v["t2"], 0, 0, 170, AMBER, HEAD, spacing=8); cr.restore()
    pill(cr, v["sub"].upper(), 1300, 710, 36, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))

def carriage(cr, x, y, t, a=1.0, shake=0.0, air=False):
    sh = shake * (abs(math.sin(t * 13)) * 18)
    cr.save(); cr.translate(x, y - sh)
    cr.new_path(); rrect(cr, -230, -270, 460, 200, 30); cr.set_source_rgba(0.5, 0.18, 0.2, a); cr.fill()
    cr.new_path(); rrect(cr, -190, -240, 150, 110, 14); rrect(cr, 40, -240, 150, 110, 14); cr.set_source_rgba(0.95, 0.8, 0.45, a * 0.85); cr.fill()
    cr.new_path(); cr.move_to(-250, -270); cr.line_to(250, -270); cr.set_source_rgba(*BRASS, a); cr.set_line_width(10); cr.stroke()
    cr.restore()
    for xx in (-160, 160):
        if air: tyre(cr, x + xx, y, 95, -t * 3, a, spokes=10)
        else: wheel_solid(cr, x + xx, y, 95, -t * 3, a)

def sc_bumpy(cr, t, st, dur, v):
    title_block(cr, "WOOD AND IRON WHEELS", 190, t, 80, AMBER)
    k = step_of(t, st)
    cobbles(cr, 0, W, 860, t, 260, 1, 70)
    if k < 3:
        carriage(cr, 820, 765, t, 1, shake=1.0)
        for j in range(3):
            if (t * 6) % 1 < 0.5:
                ang = -2.5 + j * 0.5; cr.new_path(); cr.move_to(560 + 60 * math.cos(ang), 420 + 60 * math.sin(ang)); cr.line_to(560 + 110 * math.cos(ang), 420 + 110 * math.sin(ang))
                cr.set_source_rgb(*PINK); cr.set_line_width(8); cr.stroke()
        if k >= 1: pill(cr, "EVERY BUMP GOES STRAIGHT THROUGH", 1450, 330, 34, NAVY, PINK, ease(prog(t, st[1], 0.4)))
    else:
        a = ease(prog(t, st[3], 0.5)); sh = abs(math.sin(t * 13)) * 16
        cr.save(); cr.translate(960, 770 - sh)
        wheel_solid(cr, -230, 0, 130, -t * 3, a); wheel_solid(cr, 200, 20, 110, -t * 3, a)
        cr.new_path(); cr.move_to(-230, 0); cr.line_to(-60, -150); cr.line_to(200, 20); cr.move_to(-60, -150); cr.line_to(150, -170); cr.line_to(-230, 0)
        cr.move_to(-230, 0); cr.line_to(-260, -170); cr.move_to(-300, -170); cr.line_to(-220, -170)
        cr.set_source_rgba(*BRASS, a); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        cr.new_path(); rrect(cr, -110, -180, 110, 26, 10); cr.set_source_rgba(*SOFT, a); cr.fill(); cr.restore()
        pill(cr, "1860s", 600, 330, 44, NAVY, AMBER, a)
        banner(cr, "\u201cBONESHAKER\u201d", 1320, 340, PINK, st[3] + 1.8, t, 64)

def sc_vulcan(cr, t, st, dur, v):
    title_block(cr, "FROM TREE TO TYRE", 190, t, 80, AMBER)
    k = step_of(t, st)
    # tree trunk with latex drip
    a = ease(prog(t, 0.2, 0.5))
    cr.new_path(); rrect(cr, 180, 300, 130, 560, 30); cr.set_source_rgba(0.45, 0.3, 0.18, a); cr.fill()
    for j in range(4):
        cr.new_path(); cr.move_to(190, 420 + j * 50); cr.line_to(300, 450 + j * 50); cr.set_source_rgba(0.95, 0.93, 0.85, a); cr.set_line_width(6); cr.stroke()
    glow_circle(cr, 245, 300, 260, GREEN, 0.35 * a)
    cr.new_path(); rrect(cr, 300, 640, 110, 90, 14); cr.set_source_rgba(*SOFT, a); cr.fill()
    dy = (t * 140) % 120; cr.new_path(); cr.arc(330, 610 + dy * 0.2, 12, 0, 6.283); cr.set_source_rgba(0.98, 0.97, 0.9, a); cr.fill()
    text(cr, "LATEX", 355, 790, 40, WHITE, HEAD, alpha=a, spacing=2)
    # sticky / brittle
    if k >= 2:
        b = ease(prog(t, st[2], 0.4))
        pill(cr, "HOT: STICKY", 720, 420, 36, NAVY, PINK, b); pill(cr, "COLD: BRITTLE", 720, 520, 36, NAVY, CYAN, b)
    # molecules: chains then linked
    if k >= 3:
        b = ease(prog(t, st[3], 0.5)); x0, y0 = 1000, 330
        linked = k >= 4; p = ease(prog(t, st[4], 1.2)) if linked else 0
        cr.new_path(); rrect(cr, x0 - 40, y0 - 40, 860, 520, 30); cr.set_source_rgba(1, 1, 1, 0.06 * b); cr.fill()
        for i in range(5):
            cr.new_path()
            for xx in range(0, 760, 8):
                yy = y0 + 40 + i * 95 + 22 * math.sin(xx * 0.03 + i + t * (1.5 - p))
                (cr.move_to if xx == 0 else cr.line_to)(x0 + 10 + xx, yy)
            cr.set_source_rgba(*CYAN, b); cr.set_line_width(7); cr.stroke()
        if p > 0:
            for i in range(4):
                for j in range(6):
                    xx = 60 + j * 125; ya = y0 + 40 + i * 95 + 22 * math.sin(xx * 0.03 + i + t * (1.5 - p)); yb = y0 + 40 + (i + 1) * 95 + 22 * math.sin(xx * 0.03 + i + 1 + t * (1.5 - p))
                    if (i + j) % 2: continue
                    cr.new_path(); cr.move_to(x0 + 10 + xx, ya); cr.line_to(x0 + 10 + xx, ya + (yb - ya) * p); cr.set_source_rgba(*AMBER, 1); cr.set_line_width(7); cr.stroke()
                    glow_circle(cr, x0 + 10 + xx, (ya + yb) / 2, 16, AMBER, p)
            pill(cr, "SULFUR LINKS = STRONG, SPRINGY RUBBER", 1410, 900, 34, NAVY, AMBER, p)
        else:
            text(cr, "LONG RUBBER MOLECULES", 1410, 900, 40, CYAN, HEAD, alpha=b, spacing=2)
        if k >= 3: pill(cr, "GOODYEAR  •  1839", 720, 640, 36, NAVY, AMBER, ease(prog(t, st[3], 0.4)))

def sc_aerial(cr, t, st, dur, v):
    title_block(cr, "THOMSON'S AERIAL WHEELS", 190, t, 76, AMBER)
    k = step_of(t, st)
    # cross-section of leather cover + inner tube
    cx, cy = 520, 580; a = ease(prog(t, 0.2, 0.6))
    cr.new_path(); cr.arc(cx, cy, 300, 0, 6.283); cr.set_source_rgba(0.55, 0.33, 0.18, a); cr.fill()
    cr.new_path(); cr.arc(cx, cy, 270, 0, 6.283); cr.set_source_rgba(0.15, 0.15, 0.2, a); cr.fill()
    cr.new_path(); cr.arc(cx, cy, 255, 0, 6.283); cr.set_source_rgba(0.05, 0.12, 0.25, a); cr.fill()
    molecules(cr, cx, cy, 200, 245, t, n=40, a=a, rad=7)
    cr.new_path(); cr.arc(cx, cy, 190, 0, 6.283); cr.set_source_rgba(0.62, 0.42, 0.22, a); cr.fill()
    cr.new_path(); cr.arc(cx, cy, 170, 0, 6.283); cr.set_source_rgba(0.06, 0.08, 0.18, a); cr.fill()
    for i in range(12):
        ang = t * 0.4 + i * 0.5236; cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + 170 * math.cos(ang), cy + 170 * math.sin(ang))
        cr.set_source_rgba(0.62, 0.42, 0.22, a); cr.set_line_width(12); cr.stroke()
    for i in range(16):
        ang = i * 0.3927; cr.new_path(); cr.arc(cx + 285 * math.cos(ang), cy + 285 * math.sin(ang), 7, 0, 6.283); cr.set_source_rgba(*BRASS, a); cr.fill()
    pill(cr, "LEATHER COVER", 1000, 380, 34, NAVY, AMBER, a); pill(cr, "AIR-FILLED TUBE", 1000, 470, 34, NAVY, CYAN, a)
    cr.new_path(); cr.move_to(870, 380); cr.line_to(815, 380); cr.move_to(855, 470); cr.line_to(760, 520); cr.set_source_rgba(*SOFT, a); cr.set_line_width(3); cr.stroke()
    if 1 <= k < 3:
        b = ease(prog(t, st[1], 0.5)); pill(cr, "REGENT'S PARK, LONDON  \u2022  1847", 1380, 640, 34, NAVY, GREEN, b)
    if k == 2: banner(cr, "1,200 MILES!", 1380, 780, AMBER, st[2] + 1.5, t, 60, rot=0)
    if k >= 3:
        b = ease(prog(t, st[3], 0.5))
        cr.new_path(); rrect(cr, 1080, 570, 620, 320, 24); cr.set_source_rgba(1, 1, 1, 0.07 * b); cr.fill()
        text(cr, "WHY WAS IT FORGOTTEN?", 1390, 630, 40, AMBER, HEAD, alpha=b, spacing=2)
        for i, s_ in enumerate(["EXPENSIVE TO MAKE", "NO CARS YET", "FEW BICYCLES"]):
            bb = ease(prog(t, st[3] + 1.2 + i * 1.3, 0.4)) * b; y = 715 + i * 72
            cr.new_path(); cr.move_to(1130, y - 30); cr.line_to(1160, y); cr.move_to(1160, y - 30); cr.line_to(1130, y)
            cr.set_source_rgba(*PINK, bb); cr.set_line_width(7); cr.stroke()
            text(cr, s_, 1185, y, 42, WHITE, align="l", alpha=bb)

def sc_yard(cr, t, st, dur, v):
    title_block(cr, "DUNLOP'S YARD TEST", 190, t, 80, AMBER)
    go = st[1] + 3.0 if len(st) > 1 else 1e9
    hit = (st[2] + 4.0 if len(st) > 2 else 1e9) - go
    gatepost(cr, 1700, 880, 560)
    cr.new_path(); cr.rectangle(120, 640, 1600, 8); cr.set_source_rgba(*SOFT, 0.6); cr.fill()
    cr.new_path(); cr.rectangle(120, 880, 1600, 8); cr.set_source_rgba(*SOFT, 0.6); cr.fill()
    k = step_of(t, st)
    if k == 0:
        s = back(prog(t, 0.3, 0.6)); tyre(cr, 960, 520, 120 * s, t, 1, glow=CYAN)
        pill(cr, "RUBBER TUBE + AIR + WOODEN DISC", 960, 760, 36, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
        return
    TT = t - go
    pm = ease(prog(TT, 0, max(1.0, hit * 0.45))); xm = 260 + 500 * pm
    wheel_solid(cr, xm, 780, 100, xm / 100, 1, wood=False); text(cr, "SOLID METAL", xm, 940, 40, PINK, HEAD, spacing=2)
    if TT < 0: xa = 260
    elif TT < hit: xa = 260 + 1310 * ease_io(TT / hit)
    else: xa = 1570 - 260 * ease(prog(TT, hit, 1.0))
    tyre(cr, xa, 540, 100, xa / 100, 1, glow=CYAN); text(cr, "AIR-FILLED", xa, 410, 40, CYAN, HEAD, spacing=2)
    if hit - 0.1 < TT < hit + 0.4: glow_circle(cr, 1670, 540, 150, AMBER, 0.8)
    if TT > hit and k < 3: banner(cr, "BOING!", 1480, 330, AMBER, go + hit, t, 56)
    if k >= 3:
        b = ease(prog(t, st[3], 0.5)); cr.new_path(); cr.rectangle(0, 300, W, 680); cr.set_source_rgba(0.03, 0.05, 0.15, 0.97 * b); cr.fill()
        cobbles(cr, 0, W, 860, 0, 0, b, 70)
        cr.save(); cr.translate(960, 760); cr.scale(1.3, 1.3); tricycle(cr, 0, -40, t, b, air=True, bump=1); cr.restore()
        pill(cr, "A SMOOTH RIDE FOR JOHNNIE", 960, 360, 40, NAVY, GREEN, b)

def sc_race(cr, t, st, dur, v):
    pill(cr, "BELFAST  •  MAY 18, 1889", W / 2, 180, 44, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    k = step_of(t, st)
    cr.new_path(); cr.rectangle(0, 760, W, 120); cr.set_source_rgba(0.25, 0.45, 0.3, 0.5); cr.fill()
    for j in range(3):
        cr.new_path(); cr.rectangle(0, 770 + j * 38, W, 3); cr.set_source_rgba(1, 1, 1, 0.3); cr.fill()
    def bike(x, y, air, col, lab):
        for xx in (-110, 110):
            if air: tyre(cr, x + xx, y, 90, -t * 6, 1, spokes=8, thick=0.3)
            else: wheel_solid(cr, x + xx, y, 90, -t * 6, 1, wood=False)
        cr.new_path(); cr.move_to(x - 110, y); cr.line_to(x - 20, y - 120); cr.line_to(x + 110, y); cr.move_to(x - 20, y - 120); cr.line_to(x + 90, y - 150); cr.line_to(x + 110, y)
        cr.set_source_rgb(*col); cr.set_line_width(10); cr.stroke()
        cr.new_path(); cr.arc(x + 10, y - 270, 34, 0, 6.283); cr.set_source_rgb(*SOFT); cr.fill()
        cr.new_path(); cr.move_to(x - 10, y - 240); cr.line_to(x - 20, y - 130); cr.move_to(x - 5, y - 210); cr.line_to(x + 85, y - 155)
        cr.set_source_rgb(*SOFT); cr.set_line_width(18); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        text(cr, lab, x, y + 150, 36, col, HEAD, spacing=2)
    if k == 0:
        bike(960, 720, True, CYAN, "AIR TYRES")
        for i, (x, y) in enumerate([(500, 420), (1420, 420), (620, 300), (1300, 300)]):
            pill(cr, "HA HA!", x, y, 40, NAVY, PINK, back(prog(t, 0.6 + i * 0.3, 0.4)))
        return
    p = ease_io(prog(t, st[1], 6.0))
    bike(700 + 900 * p, 700, True, CYAN, "WILLIE HUME")
    bike(320 + 650 * p, 700, False, PINK, "SOLID TYRES")
    if k >= 2: banner(cr, "WON ALL FOUR RACES!", W / 2, 360, GREEN, st[2], t, 62, rot=0)
    if k >= 3: pill(cr, "EVERYONE WANTS AIR TYRES", W / 2, 470, 40, NAVY, AMBER, ease(prog(t, st[3], 0.4)))

def sc_detach(cr, t, st, dur, v):
    title_block(cr, "THE DETACHABLE TYRE", 190, t, 80, AMBER)
    k = step_of(t, st)
    tyre(cr, 520, 590, 250, 0, 1, spokes=12)
    # puncture
    glow_circle(cr, 520, 340, 70, PINK, 0.6 + 0.4 * math.sin(t * 6)); text(cr, "PSSSS!", 520, 300, 44, PINK, HEAD, spacing=2)
    pill(cr, "GLUED TO THE RIM", 520, 900, 36, NAVY, PINK, ease(prog(t, 0.4, 0.4)))
    if k >= 1: pill(cr, "CLERMONT-FERRAND, FRANCE", 1350, 330, 36, NAVY, CYAN, ease(prog(t, st[1], 0.4)))
    def clock(x, y, label, col, frac, a):
        cr.new_path(); cr.arc(x, y, 130, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.08 * a); cr.fill()
        cr.new_path(); cr.move_to(x, y); cr.arc(x, y, 130, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); cr.close_path(); cr.set_source_rgba(*col, 0.85 * a); cr.fill()
        cr.new_path(); cr.arc(x, y, 130, 0, 6.283); cr.set_source_rgba(*col, a); cr.set_line_width(6); cr.stroke()
        text(cr, label, x, y + 200, 44, col, HEAD, alpha=a, spacing=2)
    if k >= 2:
        a = ease(prog(t, st[2], 0.4)); clock(1150, 600, "HOURS + DRYING", PINK, min(1, (t - st[2]) * 0.4) % 1.0001, a)
    if k >= 3:
        a = ease(prog(t, st[3], 0.4)); clock(1600, 600, "ABOUT 15 MIN", GREEN, 0.25 * ease(prog(t, st[3], 1.0)), a)
        banner(cr, "MICHELIN, 1891", 1380, 870, AMBER, st[3] + 3.5, t, 52, rot=0)

def sc_molecules(cr, t, st, dur, v):
    title_block(cr, "WHAT HOLDS YOU UP? AIR!", 180, t, 80, AMBER)
    k = step_of(t, st)
    bump = 0.0
    if k >= 3:
        ph = ((t - st[3]) * 0.6) % 1; bump = math.sin(min(1, ph / 0.35) * math.pi) if ph < 0.35 else 0
    cx, cy, R = 620, 580, 300
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgb(*RUBBER); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.9, 0, 6.283); cr.set_source_rgb(0.05, 0.12, 0.25); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.52, 0, 6.283); cr.set_source_rgb(*RUBBER); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.48, 0, 6.283); cr.set_source_rgb(*RIM); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.4, 0, 6.283); cr.set_source_rgb(0.08, 0.1, 0.2); cr.fill()
    ma = ease(prog(t, st[1] if len(st) > 1 else 0, 0.5))
    molecules(cr, cx, cy, R * 0.57, R * 0.86, t * (1.6 if k >= 2 else 1), n=80 if k >= 2 else 45, a=ma, squeeze=bump, rad=8)
    if k >= 2:
        b = ease(prog(t, st[2], 0.4))
        for j in range(12):
            ang = j * 0.5236 + 0.26; r0 = R * 0.95 + 14 * math.sin(t * 6 + j)
            cr.new_path(); cr.move_to(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)); cr.line_to(cx + (r0 + 55) * math.cos(ang), cy + (r0 + 55) * math.sin(ang))
            cr.set_source_rgba(*AMBER, b); cr.set_line_width(8); cr.stroke()
        pill(cr, "AIR PRESSURE", 1380, 420, 46, NAVY, AMBER, b)
        text(cr, "molecules push outward", 1380, 520, 44, WHITE, alpha=b)
    if k >= 3:
        by = cy + R + 30 - 60 * bump
        cr.new_path(); cr.move_to(cx - 130, cy + R + 70); cr.curve_to(cx - 40, by, cx + 40, by, cx + 130, cy + R + 70); cr.close_path(); cr.set_source_rgb(*PINK); cr.fill()
        pill(cr, "SQUEEZED AIR = SPRING", 1380, 700, 46, NAVY, GREEN, ease(prog(t, st[3], 0.4)))
        text(cr, "bumps are absorbed", 1380, 800, 44, WHITE, alpha=ease(prog(t, st[3], 0.4)))

def sc_contact(cr, t, st, dur, v):
    title_block(cr, "THE CONTACT PATCH", 180, t, 80, AMBER)
    k = step_of(t, st)
    cr.new_path(); cr.rectangle(120, 720, 900, 10); cr.set_source_rgb(*SOFT); cr.fill()
    sq = ease(prog(t, 0.6, 0.8))
    tyre(cr, 560, 500, 230, 0, 1, squash=sq * 1.3, spokes=10)
    cr.new_path(); cr.move_to(560, 230); cr.line_to(560, 290); cr.set_source_rgb(*PINK); cr.set_line_width(14); cr.stroke()
    cr.move_to(525, 280); cr.line_to(560, 320); cr.line_to(595, 280); cr.fill()
    text(cr, "WEIGHT", 610, 280, 40, PINK, HEAD, align="l", spacing=2)
    glow_circle(cr, 560, 724, 160, AMBER, 0.6 * sq); cr.new_path(); cr.rectangle(460, 716, 200, 14); cr.set_source_rgba(*AMBER, sq); cr.fill()
    pill(cr, "CONTACT PATCH", 560, 800, 34, NAVY, AMBER, sq)
    if 1 <= k < 3:
        a = ease(prog(t, st[1], 0.5))
        cr.new_path(); rrect(cr, 1110, 300, 700, 230, 30); cr.set_source_rgba(1, 1, 1, 0.07 * a); cr.fill()
        text(cr, "PATCH AREA \u2248", 1460, 370, 46, SOFT, alpha=a)
        text(cr, "WEIGHT \u00f7 PRESSURE", 1460, 460, 64, WHITE, HEAD, alpha=a, spacing=3)
    if k >= 2:
        a = ease(prog(t, st[2], 0.5)); cr.save(); cr.translate(1460, 720); cr.rotate(-0.05 + 0.03 * math.sin(t * 2))
        cr.new_path(); rrect(cr, -190, -125, 380, 250, 12); cr.set_source_rgba(0.97, 0.95, 0.88, a); cr.fill()
        cr.new_path(); rrect(cr, 110, -100, 60, 70, 6); cr.set_source_rgba(*PINK, a); cr.fill()
        for j in range(4): cr.new_path(); cr.rectangle(-160, -40 + j * 35, 230, 8); cr.set_source_rgba(*GREY, a); cr.fill()
        cr.restore(); text(cr, "ABOUT A POSTCARD", 1460, 900, 44, AMBER, HEAD, alpha=a, spacing=2)
    if k >= 3: banner(cr, "4 SMALL PATCHES HOLD UP A CAR", 1460, 420, GREEN, st[3], t, 46, rot=0)

def sc_blackwhite(cr, t, st, dur, v):
    title_block(cr, "WHY ARE TYRES BLACK?", 180, t, 80, AMBER)
    k = step_of(t, st)
    def ttyre(x, y, col, a, lab, lcol):
        cr.new_path(); cr.arc(x, y, 220, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
        for i in range(24):
            cr.save(); cr.translate(x, y); cr.rotate(t * 0.5 + i * 0.2618); cr.new_path(); rrect(cr, 195, -10, 30, 20, 5); cr.set_source_rgba(*[c * 0.85 for c in col], a); cr.fill(); cr.restore()
        cr.new_path(); cr.arc(x, y, 140, 0, 6.283); cr.set_source_rgba(*RIM, a); cr.fill()
        cr.new_path(); cr.arc(x, y, 120, 0, 6.283); cr.set_source_rgba(0.08, 0.1, 0.2, a); cr.fill()
        pill(cr, lab, x, y + 300, 38, NAVY, lcol, a)
    ttyre(560, 560, (0.93, 0.9, 0.82), ease(prog(t, 0.3, 0.5)), "EARLY TYRES: PALE", SOFT)
    if k >= 1:
        a = ease(prog(t, st[1], 0.5))
        for j in range(30):
            rnd = random.Random(j); ph = (t * 0.5 + rnd.random()) % 1
            x = 900 + rnd.uniform(-60, 60) + 300 * ph; y = 560 + rnd.uniform(-160, 160)
            cr.new_path(); cr.arc(x, y, 8, 0, 6.283); cr.set_source_rgba(0.1, 0.1, 0.1, a * (1 - ph)); cr.fill()
        pill(cr, "+ CARBON BLACK", 1050, 330, 38, NAVY, AMBER, a)
    if k >= 2:
        a = ease(prog(t, st[2], 0.5)); ttyre(1420, 560, RUBBER, a, "TOUGHER  \u2022  SUN-PROOF", GREEN)

def sc_layers(cr, t, st, dur, v):
    title_block(cr, "INSIDE A MODERN TYRE", 170, t, 80, AMBER)
    # cutaway cross-section (U shape)
    cx, cy = 640, 600
    parts = [
        ("TREAD", (0.2, 0.2, 0.24), lambda: (rrect(cr, cx - 330, cy - 300, 660, 90, 30),)),
        ("STEEL BELTS", (0.72, 0.74, 0.8), lambda: (cr.rectangle(cx - 290, cy - 210, 580, 22), cr.rectangle(cx - 290, cy - 180, 580, 22))),
        ("FABRIC PLIES", (0.95, 0.75, 0.3), lambda: (cr.rectangle(cx - 300, cy - 150, 600, 16),)),
        ("SIDEWALLS", (0.25, 0.25, 0.3), lambda: (rrect(cr, cx - 340, cy - 220, 70, 400, 30), rrect(cr, cx + 270, cy - 220, 70, 400, 30))),
        ("BEAD", (0.85, 0.85, 0.9), lambda: (cr.arc(cx - 290, cy + 190, 28, 0, 6.283), cr.new_sub_path(), cr.arc(cx + 290, cy + 190, 28, 0, 6.283))),
    ]
    order = [0, 1, 2, 3, 4]
    cr.new_path(); rrect(cr, cx - 280, cy - 130, 560, 320, 20); cr.set_source_rgba(0.05, 0.12, 0.25, 1); cr.fill()
    molecules(cr, cx, cy + 30, 0, 0, t, n=0)
    rnd = random.Random(4)
    for i in range(30):
        x = cx + rnd.uniform(-240, 240) + 10 * math.sin(t * 5 + i); y = cy + rnd.uniform(-100, 160) + 10 * math.cos(t * 4 + i)
        cr.new_path(); cr.arc(x, y, 7, 0, 6.283); cr.set_source_rgba(*CYAN, 0.8); cr.fill()
    text(cr, "AIR", cx, cy + 50, 60, CYAN, HEAD, spacing=4, alpha=0.9)
    for idx, (name, col, path) in enumerate(parts):
        si = idx + 1
        a = 1.0 if si >= len(st) or t >= st[si] - 0.1 else 0.35
        hl = si < len(st) and st[si] - 0.1 <= t < (st[si + 1] - 0.1 if si + 1 < len(st) else 1e9)
        cr.new_path(); path(); cr.set_source_rgba(*col, a); cr.fill()
        if hl:
            cr.new_path(); path(); cr.set_source_rgba(*AMBER, 1); cr.set_line_width(6); cr.stroke()
        ly = 300 + idx * 120; la = reveal(t, st[1:] if len(st) > 1 else st, idx)
        if la > 0:
            pill(cr, name, 1450, ly, 40, NAVY, AMBER if hl else CYAN, la)
    cr.new_path(); cr.rectangle(cx - 380, cy + 230, 760, 26); cr.set_source_rgba(*RIM, 1); cr.fill()
    text(cr, "WHEEL RIM", cx, cy + 300, 32, SOFT, HEAD, spacing=2)

def sc_tread(cr, t, st, dur, v):
    title_block(cr, "WHY TYRES HAVE GROOVES", 170, t, 80, AMBER)
    k = step_of(t, st)
    # top-down view of tread on wet road
    cr.new_path(); cr.rectangle(0, 300, W, 600); cr.set_source_rgba(0.12, 0.25, 0.45, 0.45); cr.fill()
    for j in range(8):
        cr.new_path()
        for x in range(0, W, 10): (cr.move_to if x == 0 else cr.line_to)(x, 330 + j * 75 + 6 * math.sin(x * 0.02 + t * 2 + j))
        cr.set_source_rgba(1, 1, 1, 0.1); cr.set_line_width(3); cr.stroke()
    grooved = k >= 2
    x0, y0, w, h = 760, 340, 400, 520
    if k == 1:
        sl = 120 * math.sin(t * 1.5)
        cr.save(); cr.translate(sl, 0); cr.rotate(0.06 * math.sin(t * 1.5))
    cr.new_path(); rrect(cr, x0, y0, w, h, 40); cr.set_source_rgb(*RUBBER); cr.fill()
    if grooved:
        off = (t * 120) % 130
        for r in range(-1, 5):
            y = y0 + r * 130 + off
            if y < y0 - 10 or y > y0 + h - 40: continue
            cr.new_path(); cr.move_to(x0 + 20, y); cr.line_to(x0 + w / 2, y + 50); cr.line_to(x0 + w - 20, y)
            cr.set_source_rgb(0.05, 0.12, 0.25); cr.set_line_width(22); cr.stroke()
        for side in (-1, 1):
            for j in range(4):
                ph = (t * 0.9 + j / 4) % 1; xx = x0 + w / 2 + side * (w / 2 + 40 + 300 * ph); yy = y0 + 120 + j * 100
                cr.new_path(); cr.arc(xx, yy, 18, 0, 6.283); cr.set_source_rgba(0.5, 0.8, 1, 1 - ph); cr.fill()
        pill(cr, "WATER PUSHED OUT", W / 2, 940 - 40, 40, NAVY, CYAN, ease(prog(t, st[2], 0.4)))
    if k == 1:
        cr.restore()
        banner(cr, "AQUAPLANING!", 1550, 380, PINK, st[1] + 2.0, t, 56)
    if k >= 3:
        a = ease(prog(t, st[3], 0.5)); cr.new_path(); rrect(cr, 1350, 400, 300, 420, 40); cr.set_source_rgba(*RUBBER, a); cr.fill()
        pill(cr, "SLICK (DRY TRACK)", 1500, 860, 34, NAVY, AMBER, a)

def sc_airless(cr, t, st, dur, v):
    title_block(cr, "THE AIRLESS TYRE", 180, t, 80, AMBER)
    cx, cy, R = 700, 580, 300; s = back(prog(t, 0.2, 0.6)); rot = t * 0.8
    cr.save(); cr.translate(cx, cy); cr.scale(s, s)
    cr.new_path(); cr.arc(0, 0, R, 0, 6.283); cr.set_source_rgb(*RUBBER); cr.fill()
    cr.new_path(); cr.arc(0, 0, R * 0.86, 0, 6.283); cr.set_source_rgb(0.05, 0.08, 0.18); cr.fill()
    for i in range(30):
        a = rot + i * 2 * math.pi / 30; flex = 1 + 0.12 * max(0, math.sin(a))
        r0, r1 = R * 0.42, R * 0.86
        cr.new_path(); cr.move_to(r0 * math.cos(a), r0 * math.sin(a))
        cr.curve_to(r0 * 1.4 * math.cos(a + 0.3 * flex), r0 * 1.4 * math.sin(a + 0.3 * flex), r1 * 0.8 * math.cos(a - 0.2 * flex), r1 * 0.8 * math.sin(a - 0.2 * flex), r1 * math.cos(a + 0.1), r1 * math.sin(a + 0.1))
        cr.set_source_rgb(*CYAN); cr.set_line_width(7); cr.stroke()
    cr.new_path(); cr.arc(0, 0, R * 0.42, 0, 6.283); cr.set_source_rgb(*RIM); cr.fill()
    cr.new_path(); cr.arc(0, 0, R * 0.12, 0, 6.283); cr.set_source_rgb(*AMBER); cr.fill()
    cr.restore()
    k = step_of(t, st)
    pill(cr, "FLEXIBLE SPOKES, NO AIR", 1450, 380, 40, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
    if k >= 1: banner(cr, "CAN'T GO FLAT!", 1450, 520, GREEN, st[1], t, 60, rot=0)
    if k >= 2: pill(cr, "PROTOTYPE \u201cUPTIS\u201d  \u2022  2019", 1450, 660, 38, NAVY, AMBER, ease(prog(t, st[2], 0.4)))
    if k >= 3: text(cr, "but air tyres still rule the road", 1450, 790, 44, WHITE, alpha=ease(prog(t, st[3], 0.5)))

L.SCENES.update(title=sc_title, bumpy=sc_bumpy, vulcan=sc_vulcan, aerial=sc_aerial, yard=sc_yard, race=sc_race, detach=sc_detach,
                molecules=sc_molecules, contact=sc_contact, blackwhite=sc_blackwhite, layers=sc_layers, tread=sc_tread, airless=sc_airless)

def little_car(cr, x, y, s, a=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -150, -110, 300, 80, 20); cr.set_source_rgba(0.85, 0.75, 0.3, a); cr.fill()
    cr.new_path(); rrect(cr, -60, -170, 120, 70, 14); cr.set_source_rgba(0.2, 0.2, 0.28, a); cr.fill()
    cr.restore()
    tyre(cr, x - 95 * s, y - 20 * s, 55 * s, -t * 6, a, spokes=8); tyre(cr, x + 95 * s, y - 20 * s, 55 * s, -t * 6, a, spokes=8)

def sc_ride(cr, t, st, dur, v):
    pill(cr, v["year"], W / 2, 180, 46, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    A, B = (330, 560), (1590, 560); a = ease(prog(t, 0.2, 0.5)); k = step_of(t, st)
    for (x, y), name, col in ((A, v["a"], CYAN), (B, v["b"], PINK)):
        glow_circle(cr, x, y, 70, col, a); cr.new_path(); cr.arc(x, y, 22, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
        text(cr, name, x, y + 90, 48, col, HEAD, alpha=a, spacing=2)
    cr.new_path(); cr.move_to(*A); cr.curve_to(700, 330, 1220, 330, *B); cr.set_source_rgba(*GREY, a); cr.set_line_width(6); cr.set_dash([18, 14]); cr.stroke(); cr.set_dash([])
    text(cr, v.get("dist", ""), W / 2, 760, 40, SOFT, alpha=a)
    if k < 2:
        ph = (t * 0.12) % 1; ph = 1 - abs(1 - 2 * ph)
        x = (1 - ph) ** 3 * A[0] + 3 * (1 - ph) ** 2 * ph * 700 + 3 * (1 - ph) * ph ** 2 * 1220 + ph ** 3 * B[0]
        y = (1 - ph) ** 3 * A[1] + 3 * (1 - ph) ** 2 * ph * 330 + 3 * (1 - ph) * ph ** 2 * 330 + ph ** 3 * B[1]
        tyre(cr, x, y - 10, 55, t * 5, 1, glow=AMBER, spokes=6)
        pill(cr, "CHARLES TERRONT", W / 2, 280, 38, NAVY, CYAN, ease(prog(t, 0.6, 0.4)))
    if k == 1: banner(cr, "WON BY 8+ HOURS!", W / 2, 880, GREEN, st[1] + 0.8, t, 56, rot=0)
    if k >= 2:
        b = ease(prog(t, st[2], 0.5)); cr.new_path(); cr.rectangle(0, 130, W, 850); cr.set_source_rgba(0.03, 0.05, 0.15, 0.97 * b); cr.fill()
        cobbles(cr, 0, W, 760, t, 200, b, 60)
        little_car(cr, 960, 740, 1.6, b, t)
        text(cr, "L'\u00c9CLAIR  \u2022  1895", 960, 440, 70, AMBER, HEAD, alpha=b, spacing=3)
        pill(cr, "PARIS \u2013 BORDEAUX \u2013 PARIS", 960, 860, 36, NAVY, CYAN, b)
    if k >= 3:
        for j in range(3):
            if (t * 2 + j * 0.33) % 1 < 0.3: pill(cr, "PSSST!", 600 + j * 360, 520 - 40 * j % 80, 36, NAVY, PINK, 1)
        banner(cr, "FIRST CAR ON AIR TYRES", 960, 300, GREEN, st[3] + 2.5, t, 50, rot=0)

L.SCENES.update(ride=sc_ride)

def sc_count(cr, t, st, dur, v):
    cx, cy = W / 2, 420; s = back(prog(t, 0, 0.6))
    glow_circle(cr, cx, cy, 330 * s, AMBER, 0.25)
    tyre(cr, cx, cy, 190 * s, t * 0.8, 1, spokes=10)
    for k in range(8):
        ang = t * 0.5 + k * 0.785; x, y = cx + math.cos(ang) * 420, cy + math.sin(ang) * 170
        tyre(cr, x, y, 48 * s, t * 3 + k, 0.9, spokes=6, hub=False)
    a = back(prog(t, 0.4, 0.5)); cr.save(); cr.translate(W / 2, 760); cr.scale(a, a)
    text(cr, v["n"], 0, 0, 110, AMBER, HEAD, spacing=6); cr.restore()
    text(cr, v["label"], W / 2, 830, 44, WHITE, alpha=ease(prog(t, 0.8, 0.4)))
    if len(st) > 1: pill(cr, "EVENTUALLY, EVERY ONE WEARS OUT", W / 2, 905, 36, NAVY, PINK, ease(prog(t, st[1], 0.4)))

L.SCENES.update(count=sc_count)
