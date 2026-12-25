"""Extra 16:9 scenes for Long #5 (the Wright brothers / how planes fly). Import after long (overrides title for icon "plane" and count).
Blocks: dream, cayley, lilienthal, bicycle, axes, warping, kittyhawk, windtunnel, glider1902, engine, propeller, rivals, flight,
fourflights, lift, forces, moonmars; title icon "plane"; count (globe with planes). Drawings live in plane_parts.py."""
import math, sys
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from engine import ease_io
import cairocffi as cairo
from plane_parts import (flyer, airfoil, airfoil_flow, arrow, forces, jet, glider_hang, bird, bicycle, dune, moon, mars, helicopter,
                         SAND, FABRIC, WOOD, SPRUCE, STEEL, RED)

def k_of(t, st): return step_of(t, st)
def s_at(st, i): return st[i] if i < len(st) else 1e9

def wind(cr, t, a=1.0, n=14, y0=150, y1=900, speed=0.5, col=WHITE):
    for i in range(n):
        p = (t * speed + i * 0.137) % 1; xx = W * (1.1 - 1.3 * p); yy = y0 + (i * 131) % (y1 - y0)
        cr.new_path(); cr.move_to(xx, yy); cr.line_to(xx + 160, yy); cr.set_source_rgba(*col, 0.22 * a * min(1, p * 5, (1 - p) * 5)); cr.set_line_width(4); cr.stroke()

_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "plane": return _old_title(cr, t, st, dur, v)
    wind(cr, t, 1, 16, 150, 950, 0.45)
    s = back(prog(t, 0, 0.8))
    flyer(cr, 450, 520 + 18 * math.sin(t * 1.1), 17 * s, yaw=0.62, pitch=0.25, t=t, roll=0.04 * math.sin(t * 0.8))
    a = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1400, 430); cr.scale(a, a)
    text(cr, v["t"], 0, 0, 92, WHITE, HEAD, spacing=4); cr.restore()
    a = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1400, 560); cr.scale(a, a)
    text(cr, v["t2"], 0, 0, 74, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1400, 660, 32, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))

def kite(cr, x, y, s, t, a=1.0, col=RED):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(0.15 * math.sin(t * 1.5)); cr.scale(s, s)
    cr.new_path(); cr.move_to(0, -90); cr.line_to(60, 0); cr.line_to(0, 120); cr.line_to(-60, 0); cr.close_path(); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(0, -90); cr.line_to(0, 120); cr.move_to(-60, 0); cr.line_to(60, 0); cr.set_source_rgba(*AMBER, a); cr.set_line_width(4); cr.stroke()
    cr.new_path(); cr.move_to(0, 120)
    for i in range(1, 8): cr.line_to(18 * math.sin(t * 3 + i), 120 + i * 30)
    cr.set_source_rgba(*SOFT, a); cr.set_line_width(3); cr.stroke(); cr.restore()
    cr.new_path(); cr.move_to(x, y + 120 * s); cr.curve_to(x - 200, y + 400, x - 400, y + 500, x - 520, y + 640); cr.set_source_rgba(*SOFT, 0.4 * a); cr.set_line_width(2); cr.stroke()

def flapper(cr, x, y, s, t, a=1.0):
    """Person with strapped-on wings flapping (fails)."""
    f = math.sin(t * 6)
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        cr.new_path(); cr.move_to(sg * 10, -60); cr.curve_to(sg * 90, -120 - 50 * f, sg * 180, -80 - 60 * f, sg * 230, -40 - 70 * f)
        cr.curve_to(sg * 160, -30 - 30 * f, sg * 80, -20, sg * 10, -30); cr.close_path(); cr.set_source_rgba(0.9, 0.9, 0.95, a); cr.fill()
        for i in range(4):
            cr.new_path(); cr.move_to(sg * (60 + 40 * i), -50 - 10 * i - 30 * f * (i / 3)); cr.line_to(sg * (70 + 45 * i), -20 - 10 * i - 25 * f * (i / 3)); cr.set_source_rgba(0.6, 0.6, 0.7, a); cr.set_line_width(3); cr.stroke()
    cr.new_path(); cr.arc(0, -100, 22, 0, 6.283); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.fill()
    cr.new_path(); cr.move_to(0, -78); cr.line_to(0, 10); cr.line_to(-25, 80); cr.move_to(0, 10); cr.line_to(25, 80); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.set_line_width(14); cr.stroke()
    cr.restore(); cr.new_path()

def sc_dream(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE DREAM OF FLIGHT", 190, t, 80, AMBER)
    if k == 0:
        for i in range(9):
            bx = (200 + i * 190 + t * 70) % (W + 200) - 100; by = 420 + 120 * math.sin(i * 1.7) + 20 * math.sin(t + i)
            bird(cr, bx, by, 0.9 + 0.3 * (i % 3), t, WHITE, ease(prog(t, 0.2 + i * 0.1, 0.4)), phase=i)
    elif k == 1:
        kite(cr, 1150, 430, 1.4, t, ease(prog(t, st[1], 0.5)))
        pill(cr, "CHINA  •  OVER 2,000 YEARS AGO", 620, 520, 44, NAVY, CYAN, ease(prog(t, st[1] + 0.4, 0.4)))
        pill(cr, "WIND CAN HOLD THINGS UP", 620, 620, 40, NAVY, GREEN, ease(prog(t, st[1] + 3.0, 0.4)))
    else:
        fall = prog(t, st[2] + 2.5, 3.0) if k == 2 else 1
        flapper(cr, 960, 500 + 220 * ease_io(fall), 1.6, t)
        cr.new_path(); cr.rectangle(0, 880, W, 6); cr.set_source_rgba(*SOFT, 0.4); cr.fill()
        if k == 3:
            pill(cr, "MUSCLES TOO WEAK FOR OUR WEIGHT", 960, 330, 46, NAVY, PINK, ease(prog(t, st[3], 0.4)))
        else:
            pill(cr, "FLAPPING WINGS?", 960, 330, 46, NAVY, AMBER, ease(prog(t, st[2], 0.4)))
            if fall > 0.5: banner(cr, "FAILED", 1400, 560, RED, st[2] + 4.0, t, 70)

def sc_cayley(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "SIR GEORGE CAYLEY", 190, t, 80, AMBER)
    if k < 2:
        pill(cr, "1799  •  A FIXED WING", 960, 290, 42, NAVY, CYAN, ease(prog(t, 0.5, 0.4)))
        # sketch-style glider (side): wing, fuselage stick, tail
        a = ease(prog(t, 0.8, 0.6)); cx, cy = 960, 650
        cr.new_path(); cr.move_to(cx - 330, cy); cr.line_to(cx + 330, cy); cr.set_source_rgba(*WOOD, a); cr.set_line_width(8); cr.stroke()
        airfoil(cr, cx - 120, cy - 35, 420, 0.08, FABRIC, a)
        cr.new_path(); cr.move_to(cx + 250, cy); cr.line_to(cx + 330, cy - 70); cr.line_to(cx + 330, cy + 40); cr.close_path(); cr.set_source_rgba(*FABRIC, a); cr.fill()
        if k == 1:
            forces(cr, cx - 80, cy - 20, t, 1, which=(prog(t, st[1] + 1.5, 0.5), 0, prog(t, st[1] + 4.0, 0.5), prog(t, st[1] + 5.5, 0.5)), L=130, size=40, ox=360, oy=70)
    else:
        a = ease(prog(t, st[2], 0.5))
        dune(cr, 820, a, (0.3, 0.55, 0.3), W, amp=-120, seed=0)
        p = ease_io(prog(t, st[2] + 0.6, 5.0)); x = 300 + 1300 * p; y = 520 + 160 * p
        glider_hang(cr, x, y, 0.9, t, a)
        pill(cr, "1853  •  A PERSON GLIDES", 960, 300, 44, NAVY, GREEN, a)
        pill(cr, "YORKSHIRE, ENGLAND", 960, 380, 34, NAVY, CYAN, ease(prog(t, st[2] + 1.0, 0.4)))

def sc_lilienthal(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "OTTO LILIENTHAL", 190, t, 80, AMBER)
    # hill
    cr.new_path(); cr.move_to(0, 900); cr.curve_to(150, 900, 300, 470, 500, 450); cr.curve_to(650, 450, 800, 800, 1100, 900); cr.line_to(W, 900); cr.line_to(W, 1080); cr.line_to(0, 1080); cr.close_path()
    cr.set_source_rgb(0.18, 0.38, 0.25); cr.fill()
    if k < 2:
        p = ((t - 0.5) % 6) / 6; x = 500 + 1100 * ease_io(p); y = 330 + 420 * p + 20 * math.sin(t * 2)
        glider_hang(cr, x, y, 0.75, t, 1 if p < 0.9 else (1 - p) * 10)
        cnt = min(2000, int(max(0, t - 1.0) * 220))
        text(cr, f"{cnt:,}" if cnt < 2000 else "ABOUT 2,000", 1500, 330 if cnt < 2000 else 330, 90, WHITE, HEAD, spacing=3)
        text(cr, "GLIDES  •  1891–1896", 1500, 395, 40, SOFT)
        if k == 1: pill(cr, "PHOTOS INSPIRED THE WORLD", 1500, 470, 38, NAVY, CYAN, ease(prog(t, st[1], 0.4)))
    else:
        lt = t - st[2]
        sway = math.sin(lt * 2.5) * 50
        glider_hang(cr, 900 + sway, 420, 0.95, lt * 4, 1)
        pill(cr, "STEERED BY SWINGING HIS BODY", 1450, 330, 38, NAVY, AMBER, ease(prog(lt, 0.3, 0.4)))
        pill(cr, "1896  •  A FATAL STALL", 1450, 430, 40, NAVY, RED, ease(prog(lt, 4.0, 0.4)))

def sc_bicycle(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE BICYCLE LESSON", 190, t, 80, AMBER)
    lean = 0.25 * math.sin(t * 1.8) * (1 if k == 0 else 0.4)
    bicycle(cr, 620, 800, 1.6, t, 1, AMBER, lean=lean)
    # rider
    cr.save(); cr.translate(620, 800); cr.rotate(lean); cr.scale(0.84, 0.84)
    cr.new_path(); cr.arc(30, -470, 34, 0, 6.283); cr.set_source_rgb(*SOFT); cr.fill()
    cr.new_path(); cr.move_to(20, -430); cr.line_to(-60, -265); cr.move_to(10, -400); cr.line_to(140, -290); cr.move_to(-60, -265); cr.line_to(10, -120); cr.line_to(0, -10)
    cr.set_source_rgb(*SOFT); cr.set_line_width(22); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()
    pill(cr, "UNSTABLE ON ITS OWN", 1400, 380, 44, NAVY, PINK, ease(prog(t, 1.0, 0.4)))
    pill(cr, "...BUT A RIDER BALANCES IT", 1400, 480, 44, NAVY, CYAN, ease(prog(t, 4.0, 0.4)))
    if k >= 1:
        flyer(cr, 1400, 690, 10, yaw=0.6, pitch=0.25, t=t, roll=0.12 * math.sin(t * 1.8), a=ease(prog(t, st[1], 0.5)))
        pill(cr, "GIVE THE PILOT CONTROL", 1400, 860, 40, NAVY, GREEN, ease(prog(t, st[1] + 1.5, 0.4)))
    if k >= 2:
        cr.new_path(); cr.rectangle(0, 140, W, 800); cr.set_source_rgba(0.02, 0.04, 0.12, 0.8 * ease(prog(t, st[2], 0.4))); cr.fill()
        a = ease(prog(t, st[2], 0.5))
        cr.new_path(); rrect(cr, 660, 300, 600, 420, 18); cr.set_source_rgba(0.95, 0.92, 0.82, a); cr.fill()
        for i in range(7):
            cr.new_path(); cr.rectangle(720, 420 + i * 38, 480 - 60 * (i % 3), 8); cr.set_source_rgba(0.3, 0.3, 0.4, a * 0.6); cr.fill()
        text(cr, "SMITHSONIAN INSTITUTION", 960, 370, 34, NAVY, HEAD, alpha=a, spacing=2)
        pill(cr, "1899  •  WILBUR'S LETTER", 960, 790, 42, NAVY, AMBER, a)

def sc_axes(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THREE WAYS TO TURN", 190, t, 80, AMBER)
    labels = [("PITCH", CYAN, "NOSE UP / DOWN"), ("ROLL", GREEN, "TILT THE WINGS"), ("YAW", PINK, "NOSE LEFT / RIGHT")]
    for i, (lab, col, sub) in enumerate(labels):
        a = reveal(t, st, i) if i < 3 else 0
        act = (i == k) or k >= 3
        pill(cr, lab, 1520, 380 + i * 170, 52 if i == k else 44, NAVY, col if act else GREY, a)
        text(cr, sub, 1520, 450 + i * 170, 32, WHITE if act else GREY, alpha=a)
    w = math.sin(t * 2.0)
    yaw, pitch, nose, roll = 0.62, 0.25, 0, 0
    if k == 0: nose = 0.25 * w
    elif k == 1: roll = 0.35 * w
    elif k == 2: yaw = 0.62 + 0.35 * w
    else: nose, roll, yaw = 0.1 * w, 0.2 * math.sin(t * 1.3), 0.62 + 0.15 * math.sin(t * 0.9)
    flyer(cr, 720, 570, 21, yaw=yaw, pitch=pitch, t=t, nose=nose, roll=roll)

def box_twist(cr, x, y, tw, a=1.0, s=1.0):
    """A long thin box in 3D; its cross-section rotates along the length (ends twisted by +/- tw radians)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    def P(u, yy, zz):
        ang = tw * u
        Y = yy * math.cos(ang) - zz * math.sin(ang); Z = yy * math.sin(ang) + zz * math.cos(ang)
        return (u * 420 + Z * 0.5, -Y + Z * 0.35)
    faces = [((25, -60), (25, 60), (0.82, 0.68, 0.45)), ((-25, -60), (25, -60), (0.62, 0.48, 0.3))]  # top, front
    for (y1, z1), (y2, z2), col in faces:
        n = 24
        cr.new_path()
        for i in range(n + 1):
            u = -1 + 2 * i / n; px, py = P(u, y1, z1); (cr.move_to if i == 0 else cr.line_to)(px, py)
        for i in range(n, -1, -1):
            u = -1 + 2 * i / n; px, py = P(u, y2, z2); cr.line_to(px, py)
        cr.close_path(); cr.set_source_rgba(*col, a); cr.fill_preserve(); cr.set_source_rgba(0.35, 0.25, 0.15, a); cr.set_line_width(3); cr.stroke()
    cr.restore()

def sc_warping(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "WING WARPING", 190, t, 84, AMBER)
    if k == 0:
        for i in range(3):
            bx, by = 500 + i * 460, 520 + 50 * math.sin(t + i)
            cr.save(); cr.translate(bx, by); cr.rotate(0.25 * math.sin(t * 1.2 + i)); bird(cr, 0, 0, 2.6, t * 0.3, WHITE, 1, phase=i); cr.restore()
        pill(cr, "BIRDS TWIST THEIR WING TIPS", 960, 800, 44, NAVY, CYAN, ease(prog(t, 2.0, 0.4)))
    elif k == 1:
        tw = 0.9 * math.sin((t - st[1]) * 1.5) * ease(prog(t, st[1] + 1.5, 0.6))
        box_twist(cr, 960, 520, tw, 1, 1.6)
        pill(cr, "A TWISTED CARDBOARD BOX", 960, 800, 44, NAVY, AMBER, ease(prog(t, st[1] + 0.3, 0.4)))
    else:
        w = math.sin((t - st[2]) * 1.4) * ease(prog(t, st[2] + 0.5, 0.6))
        flyer(cr, 820, 560, 21, yaw=0.15, pitch=0.22, t=t, warp=1.3 * w, roll=-0.2 * w)
        if abs(w) > 0.25:
            up = w < 0  # which side gains lift
            xL, xR = 820 - 360, 820 + 360
            arrow(cr, xR if not up else xL, 450, xR if not up else xL, 300, GREEN, min(1, abs(w) * 1.5), w=14, head=36)
        pill(cr, "MORE LIFT ON ONE SIDE  →  ROLL", 1480, 300 if k == 2 else 300, 36, NAVY, GREEN, ease(prog(t, st[2] + 1.5, 0.4)))
        if k >= 3:
            jet(cr, 1500, 760, 0.55, a=ease(prog(t, st[3], 0.5)))
            pill(cr, "TODAY: AILERONS", 1500, 880, 40, NAVY, CYAN, ease(prog(t, st[3] + 0.5, 0.4)))

def sc_kittyhawk(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "KITTY HAWK, NORTH CAROLINA", 190, t, 76, AMBER)
    # sea + dunes
    cr.new_path(); cr.rectangle(0, 700, W, 380); cr.set_source_rgb(0.1, 0.3, 0.5); cr.fill()
    for i in range(6):
        p = (t * 0.15 + i / 6) % 1; cr.new_path(); cr.move_to(0, 720 + p * 60); cr.line_to(W, 720 + p * 60); cr.set_source_rgba(1, 1, 1, 0.15 * (1 - p)); cr.set_line_width(3); cr.stroke()
    dune(cr, 800, 1, SAND, W, amp=110, seed=0.2)
    wind(cr, t, 1, 14, 260, 650, 0.5)
    if k < 2:
        for i, (lab, col) in enumerate([("STRONG, STEADY WIND", CYAN), ("SOFT SAND", AMBER), ("PRIVACY", PINK)]):
            pill(cr, lab, 420 + i * 540, 320, 38, NAVY, col, ease(prog(t, 1.5 + i * 1.6, 0.4)))
        # tent / camp
        cr.new_path(); cr.move_to(1500, 760); cr.line_to(1580, 650); cr.line_to(1660, 760); cr.close_path(); cr.set_source_rgb(0.9, 0.88, 0.8); cr.fill()
        flyer(cr, 900, 600, 12, yaw=0.8, pitch=0.25, t=t, spin=0, pilot=False, a=ease(prog(t, 0.5, 0.6)))
    else:
        yr = "1900" if k == 2 else "1901"
        flyer(cr, 960, 590 + 20 * math.sin(t * 1.4), 11 if k == 2 else 14, yaw=0.7, pitch=0.25, t=t, spin=0, pilot=(k != 2), roll=0.05 * math.sin(t))
        if k == 2:
            cr.new_path(); cr.move_to(900, 640); cr.line_to(700, 800); cr.move_to(1000, 640); cr.line_to(760, 800); cr.set_source_rgba(*SOFT, 0.6); cr.set_line_width(2); cr.stroke()
        pill(cr, yr + " GLIDER", 960, 330, 46, NAVY, CYAN, 1)
        if k >= 3:
            pill(cr, "ONLY 1/3 OF THE EXPECTED LIFT", 960, 420, 42, NAVY, RED, ease(prog(t, st[3], 0.4)))

def sc_windtunnel(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE 1901 WIND TUNNEL", 190, t, 80, AMBER)
    x0, y0, w, h = 260, 330, 1400, 380
    cr.new_path(); rrect(cr, x0, y0, w, h, 16); cr.set_source_rgb(0.4, 0.27, 0.14); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.5); cr.set_line_width(4); cr.stroke()
    cr.new_path(); rrect(cr, x0 + 520, y0 + 50, 420, 280, 10); cr.set_source_rgb(0.05, 0.08, 0.2); cr.fill()
    cr.new_path(); cr.arc(x0 + 520 + 210, y0 + 45, 40, math.pi, 0); cr.set_source_rgba(0.7, 0.85, 1, 0.5); cr.fill()
    for b in range(4):
        ang = t * 16 + b * 1.5708
        cr.new_path(); cr.move_to(x0 + 110, y0 + h / 2); cr.line_to(x0 + 110 + 110 * math.cos(ang), y0 + h / 2 + 110 * math.sin(ang)); cr.set_source_rgb(*SOFT); cr.set_line_width(24); cr.stroke()
    cr.new_path(); cr.arc(x0 + 110, y0 + h / 2, 18, 0, 6.283); cr.set_source_rgb(*GREY); cr.fill()
    # honeycomb straightener
    for i in range(8):
        cr.new_path(); cr.rectangle(x0 + 270, y0 + 20 + i * 44, 50, 36); cr.set_source_rgba(*SOFT, 0.3); cr.set_line_width(2); cr.stroke()
    for i in range(8):
        p = (t * 1.1 + i / 8) % 1; xx = x0 + 340 + 1000 * p; yy = y0 + 40 + i * 40
        cr.new_path(); cr.move_to(xx, yy); cr.line_to(xx + 70, yy); cr.set_source_rgba(*CYAN, 0.7 * min(1, p * 5, (1 - p) * 5)); cr.set_line_width(4); cr.stroke()
    n = int(max(0, t - 0.6) / 0.5)
    ang = 0.05 + 0.12 * ((n * 7) % 5) / 4 if k >= 2 else 0.12
    airfoil(cr, x0 + 730, y0 + 200, 260 if k < 3 else 300, ang, (0.85, 0.85, 0.9) if n % 2 else (0.95, 0.85, 0.6), 1)
    # balance arm (spoke)
    cr.new_path(); cr.move_to(x0 + 730, y0 + 330); cr.line_to(x0 + 730, y0 + 215); cr.set_source_rgb(*STEEL); cr.set_line_width(4); cr.stroke()
    a1 = ease(prog(t, s_at(st, 1), 0.4))
    pill(cr, "BALANCES MADE FROM BICYCLE SPOKES", 960, 790, 38, NAVY, AMBER, a1 * (1 - ease(prog(t, s_at(st, 2), 0.3))))
    if k >= 2:
        cnt = min(200, int(max(0, t - st[2]) * 45))
        text(cr, f"{cnt}" if cnt < 100 else "100–200", 960, 840, 90, WHITE, HEAD, spacing=3)
        text(cr, "WING SHAPES TESTED", 960, 900, 36, SOFT)
    if k >= 3:
        pill(cr, "LONG  •  NARROW  •  GENTLE CURVE", 960, 280, 36, NAVY, GREEN, ease(prog(t, st[3], 0.4)))

def sc_glider1902(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE 1902 GLIDER", 190, t, 80, AMBER)
    dune(cr, 820, 1, SAND, W, amp=140, seed=1.0)
    wind(cr, t, 1, 10, 260, 700, 0.5)
    p = ((t * 0.12) % 1)
    x = 300 + 1300 * p; y = 420 + 180 * p
    flyer(cr, x, y, 14, yaw=1.0, pitch=0.22, t=t, spin=0, roll=0.08 * math.sin(t * 1.5))
    if k >= 1:
        pill(cr, "NEW: A MOVABLE RUDDER", 1420, 330, 40, NAVY, PINK, ease(prog(t, st[1], 0.4)))
    if k >= 2:
        for i, (lab, col) in enumerate([("PITCH", CYAN), ("ROLL", GREEN), ("YAW", PINK)]):
            pill(cr, lab, 660 + i * 300, 880, 40, NAVY, col, back(prog(t, st[2] + 3 + i * 0.6, 0.4)))
        pill(cr, "HUNDREDS OF GLIDES", 1420, 420, 40, NAVY, AMBER, ease(prog(t, st[2], 0.4)))

def sc_engine(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "BUILDING AN ENGINE", 190, t, 80, AMBER)
    # engine block with 4 pistons
    ex, ey = 520, 560
    cr.new_path(); rrect(cr, ex - 230, ey - 160, 460, 320, 20); cr.set_source_rgb(0.3, 0.32, 0.38); cr.fill_preserve(); cr.set_source_rgb(*STEEL); cr.set_line_width(5); cr.stroke()
    for i in range(4):
        cx = ex - 165 + i * 110; ph = t * 10 + [0, math.pi, math.pi, 0][i]
        py = ey - 30 + 45 * math.sin(ph)
        cr.new_path(); rrect(cr, cx - 40, ey - 140, 80, 210, 8); cr.set_source_rgb(0.15, 0.16, 0.2); cr.fill()
        cr.new_path(); rrect(cr, cx - 34, py - 40, 68, 60, 6); cr.set_source_rgb(0.8, 0.82, 0.88); cr.fill()
        cr.new_path(); cr.move_to(cx, py + 20); cr.line_to(cx + 20 * math.cos(ph), ey + 120); cr.set_source_rgb(*GREY); cr.set_line_width(8); cr.stroke()
        if math.sin(ph) < -0.85: glow_circle(cr, cx, ey - 120, 40, AMBER, 0.8)
    cr.new_path(); cr.arc(ex + 260, ey + 100, 40, 0, 6.283); cr.set_source_rgb(*GREY); cr.fill()
    if k >= 1:
        for i, (lab, col) in enumerate([("ABOUT 6 WEEKS", CYAN), ("4 CYLINDERS", GREEN), ("ALUMINIUM CRANKCASE", AMBER), ("ABOUT 12 HORSEPOWER", PINK)]):
            pill(cr, lab, 1350, 330 + i * 110, 42, NAVY, col, back(prog(t, st[1] + 0.8 + i * 1.6, 0.4)))
        pill(cr, "CHARLIE TAYLOR, MECHANIC", 520, 820, 38, NAVY, CYAN, ease(prog(t, st[1], 0.4)))
    if k >= 2:
        cr.new_path(); cr.rectangle(900, 260, 1000, 680); cr.set_source_rgba(0.02, 0.04, 0.12, 0.97 * ease(prog(t, st[2], 0.3))); cr.fill()
        a = ease(prog(t, st[2], 0.5))
        sprocket = (ex + 260, ey + 100)
        for j, (px, py) in enumerate([(1250, 450), (1650, 450)]):
            cr.new_path(); cr.move_to(*sprocket); cr.line_to(px, py) if j == 0 else (cr.curve_to(1100, 700, 1450, 380, px, py))
            cr.set_source_rgba(0.75, 0.75, 0.8, a); cr.set_dash([10, 8], (t * 60) % 18 * (1 if j == 0 else -1)); cr.set_line_width(6); cr.stroke(); cr.set_dash([])
            for b in (0, math.pi):
                th = t * 12 * (1 if j == 0 else -1) + b
                cr.new_path(); cr.move_to(px, py); cr.line_to(px + 170 * math.cos(th), py + 170 * math.sin(th)); cr.set_source_rgba(*SPRUCE, a); cr.set_line_width(22); cr.stroke()
            cr.new_path(); cr.arc(px, py, 18, 0, 6.283); cr.set_source_rgba(*GREY, a); cr.fill()
            arrow(cr, px - 80, py + 230, px + 80, py + 230, CYAN if j == 0 else PINK, a, w=8, head=22) if j == 0 else arrow(cr, px + 80, py + 230, px - 80, py + 230, PINK, a, w=8, head=22)
        pill(cr, "OPPOSITE SPIN  •  FORCES CANCEL", 1450, 860, 36, NAVY, GREEN, ease(prog(t, st[2] + 3.0, 0.4)))

def sc_propeller(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "A WING THAT SPINS", 190, t, 80, AMBER)
    # spinning propeller on the left
    px, py = 480, 560
    for b in (0, math.pi):
        th = t * 5 + b
        cr.save(); cr.translate(px, py); cr.rotate(th)
        cr.new_path(); cr.move_to(0, -18); cr.curve_to(120, -40, 260, -30, 300, 0); cr.curve_to(260, 22, 120, 26, 0, 18); cr.close_path()
        cr.set_source_rgb(*SPRUCE); cr.fill_preserve(); cr.set_source_rgb(*WOOD); cr.set_line_width(3); cr.stroke(); cr.restore()
    cr.new_path(); cr.arc(px, py, 26, 0, 6.283); cr.set_source_rgb(*GREY); cr.fill()
    if k == 0:
        pill(cr, "NO THEORY FOR AIR PROPELLERS", 1320, 560, 42, NAVY, PINK, ease(prog(t, 1.0, 0.4)))
    else:
        a = ease(prog(t, st[1], 0.5))
        # cut through blade -> airfoil, lift rotated to point forward
        cr.new_path(); cr.move_to(px + 200, py - 40); cr.line_to(1000, 420); cr.set_source_rgba(*SOFT, 0.5 * a); cr.set_dash([8, 8]); cr.set_line_width(3); cr.stroke(); cr.set_dash([])
        airfoil_flow(cr, 1320, 560, 420, t, a, rows=6, x0=1020, x1=1880, gap=70)
        rot = ease(prog(t, st[1] + 3.5, 1.2))
        ang = -math.pi / 2 + rot * (-math.pi / 2)
        arrow(cr, 1300, 520, 1300 + 180 * math.cos(ang), 520 + 180 * math.sin(ang), GREEN, a, w=16, head=40)
        lab = "LIFT" if rot < 0.5 else "THRUST"
        pill(cr, lab, 1300 + 250 * math.cos(ang), 520 + 225 * math.sin(ang) - 10, 40, NAVY, GREEN if rot < 0.5 else CYAN, a)
        if k >= 2: pill(cr, "BLADES TWISTED BY CALCULATION", 1320, 860, 38, NAVY, AMBER, ease(prog(t, st[2], 0.4)))

def aerodrome(cr, x, y, s, a=1.0, tilt=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(tilt); cr.scale(s, s)
    cr.new_path(); cr.move_to(-200, 0); cr.line_to(220, 0); cr.set_source_rgba(*STEEL, a); cr.set_line_width(8); cr.stroke()
    for wx in (-110, 120):
        cr.new_path(); cr.save(); cr.translate(wx, -10); cr.scale(1, 0.25); cr.arc(0, 0, 150, 0, 6.283); cr.restore(); cr.set_source_rgba(*FABRIC, a * 0.9); cr.fill()
        cr.new_path(); cr.save(); cr.translate(wx, -50); cr.scale(1, 0.25); cr.arc(0, 0, 150, 0, 6.283); cr.restore(); cr.set_source_rgba(*FABRIC, a * 0.9); cr.fill()
    cr.new_path(); cr.move_to(230, -30); cr.line_to(270, -60); cr.line_to(270, 20); cr.close_path(); cr.set_source_rgba(*FABRIC, a); cr.fill()
    cr.restore(); cr.new_path()

def sc_rivals(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE RACE TO FLY", 190, t, 80, AMBER)
    # river
    cr.new_path(); cr.rectangle(0, 760, W, 320); cr.set_source_rgb(0.08, 0.22, 0.4); cr.fill()
    for i in range(5):
        p = (t * 0.2 + i / 5) % 1; cr.new_path(); cr.move_to(0, 780 + p * 100); cr.line_to(W, 780 + p * 100); cr.set_source_rgba(1, 1, 1, 0.12 * (1 - p)); cr.set_line_width(3); cr.stroke()
    # houseboat with catapult
    cr.new_path(); rrect(cr, 180, 640, 520, 130, 10); cr.set_source_rgb(0.35, 0.25, 0.18); cr.fill()
    cr.new_path(); cr.rectangle(220, 560, 440, 80); cr.set_source_rgb(0.5, 0.38, 0.26); cr.fill()
    cr.new_path(); cr.move_to(250, 560); cr.line_to(700, 530); cr.set_source_rgb(*GREY); cr.set_line_width(8); cr.stroke()
    if k == 0:
        aerodrome(cr, 470, 500, 0.9)
        pill(cr, "SAMUEL LANGLEY'S AERODROME", 1320, 380, 40, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
        pill(cr, "GOVERNMENT FUNDING", 1320, 480, 40, NAVY, AMBER, ease(prog(t, 3.0, 0.4)))
    else:
        lt = t - st[1]; p = prog(lt, 1.0, 2.5)
        x = 470 + 700 * p; y = 500 + 330 * p * p; tilt = 1.2 * p * p
        aerodrome(cr, x, min(y, 800), 0.9, 1, tilt)
        if p >= 1:
            for i in range(10):
                ang = -math.pi * (0.1 + 0.8 * i / 9); r = 120 * prog(lt, 3.5, 0.6)
                cr.new_path(); cr.arc(x + r * math.cos(ang), 790 + r * 0.6 * math.sin(ang), 10, 0, 6.283); cr.set_source_rgba(0.7, 0.85, 1, 1 - prog(lt, 3.9, 1.0)); cr.fill()
        pill(cr, "OCT & DEC 1903  •  INTO THE POTOMAC", 1320, 380, 38, NAVY, RED, ease(prog(lt, 3.5, 0.4)))

def sc_flight(cr, t, st, dur, v):
    k = k_of(t, st)
    gy = 820
    dune(cr, gy, 1, SAND, W, amp=25, seed=1.4)
    wind(cr, t, 1, 12, 200, 700, 0.55)
    cr.new_path(); cr.rectangle(140, gy - 6, 560, 10); cr.set_source_rgb(0.45, 0.3, 0.15); cr.fill()
    p = ease_io(prog(t, 3.0, 5.0)) if k == 0 else 1.0
    if k <= 1:
        x = 300 + 1200 * p; y = gy - 95 - 200 * math.sin(math.pi * min(1, p * 1.03))
        if k == 1: x, y = 1500, gy - 95
        flyer(cr, x, y, 12.5, yaw=1.35, pitch=0.16, t=t, nose=0.05 * math.sin(math.pi * p), spin=1)
        cr.new_path(); cr.move_to(300, gy + 30); cr.line_to(300 + 1200 * p, gy + 30); cr.set_source_rgba(*CYAN, 1); cr.set_line_width(6); cr.stroke()
        if p > 0.02: text(cr, f"{int(120 * p)} FEET", (600 + 1200 * p) / 2, gy + 100, 54, WHITE, HEAD, spacing=2)
        secs = 12 * p
        cr.new_path(); cr.arc(1680, 300, 95, 0, 6.283); cr.set_source_rgba(0.05, 0.08, 0.2, 0.9); cr.fill()
        cr.new_path(); cr.arc(1680, 300, 80, -math.pi / 2, -math.pi / 2 + 6.283 * p); cr.set_source_rgb(*AMBER); cr.set_line_width(14); cr.stroke()
        text(cr, f"{secs:4.1f}s" if p < 1 else "12s", 1680, 318, 50, WHITE, HEAD)
        pill(cr, "ORVILLE WRIGHT  •  10:35 AM", 960, 210, 42, NAVY, PINK, ease(prog(t, 0.5, 0.4)))
        if k == 1:
            jet(cr, 860, 420, 1.0, a=ease(prog(t, st[1] + 3.0, 0.6)) * 0.35)
            pill(cr, "SHORTER THAN A JUMBO JET'S WINGSPAN", 960, 300, 38, NAVY, CYAN, ease(prog(t, st[1] + 3.0, 0.4)))
    else:
        flyer(cr, 960, 470, 16, yaw=0.9, pitch=0.25, t=t, a=1)
        if k == 2:
            for i, (lab, col) in enumerate([("POWERED", AMBER), ("CONTROLLED", GREEN), ("WITH A PILOT", PINK), ("LANDED SAFELY", CYAN)]):
                pill(cr, lab, 330 + i * 420, 250, 38, NAVY, col, back(prog(t, st[2] + 0.6 + i * 1.0, 0.4)))
        else:
            a = ease(prog(t, st[3], 0.3)); flash = max(0, 1 - prog(t, st[3] + 1.6, 0.6)) * (1 if t > st[3] + 1.6 else 0)
            cr.new_path(); cr.rectangle(0, 140, W, 800); cr.set_source_rgba(1, 1, 1, 0.7 * flash); cr.fill()
            # camera on tripod
            cr.new_path(); rrect(cr, 180, 560, 150, 110, 10); cr.set_source_rgba(0.25, 0.2, 0.15, a); cr.fill()
            cr.new_path(); cr.arc(330, 615, 30, 0, 6.283); cr.set_source_rgba(*STEEL, a); cr.fill()
            cr.new_path(); cr.move_to(255, 670); cr.line_to(200, 820); cr.move_to(255, 670); cr.line_to(310, 820); cr.move_to(255, 670); cr.line_to(255, 820); cr.set_source_rgba(*WOOD, a); cr.set_line_width(6); cr.stroke()
            pill(cr, "ONE OF HISTORY'S MOST FAMOUS PHOTOS", 960, 250, 38, NAVY, AMBER, ease(prog(t, st[3] + 1.6, 0.4)))

def sc_fourflights(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "FOUR FLIGHTS, ONE DAY", 190, t, 80, AMBER)
    data = [("1", "ORVILLE", 120, "12 s", PINK), ("2", "WILBUR", 175, "", CYAN), ("3", "ORVILLE", 200, "15 s", PINK), ("4", "WILBUR", 852, "59 s", GREEN)]
    for i, (n, who, ft, secs, col) in enumerate(data):
        t0 = 0.6 + i * 1.2 if i < 3 else s_at(st, 1)
        b = ease(prog(t, t0, 1.2 if i < 3 else 2.5)); a = ease(prog(t, t0, 0.3))
        y = 310 + i * 140
        text(cr, f"#{n}  {who}", 240, y + 50, 46, col, HEAD, align="l", spacing=2, alpha=a)
        cr.new_path(); rrect(cr, 620, y, max(2, 1100 * ft / 852 * b), 76, 20); cr.set_source_rgba(*col, a); cr.fill()
        lab = f"{int(ft * b)} FT" + (f"  •  {secs}" if secs and b > 0.99 else "")
        inside = ft > 500
        text(cr, lab, 620 + 1100 * ft / 852 * b + (-24 if inside else 24), y + 54, 44, NAVY if inside else WHITE, HEAD, align="r" if inside else "l", alpha=a)
    if k >= 2:
        pill(cr, "A GUST FLIPPED IT  •  IT NEVER FLEW AGAIN", 960, 900 - 0, 38, NAVY, RED, ease(prog(t, st[2], 0.4)))

def sc_lift(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "WHAT IS LIFT?", 190, t, 80, AMBER)
    stall = k >= 3
    ang = 0.07 if k < 3 else 0.07 + 0.25 * ease(prog(t, st[3] + 1.0, 2.0)) + (0.15 * ease(prog(t, st[3] + 5.0, 1.5)))
    down = 1.0 if not stall else max(0.1, 1 + 1.2 * ease(prog(t, st[3] + 1.0, 2.0)) - 2.2 * ease(prog(t, st[3] + 6.0, 1.0)))
    airfoil_flow(cr, 900, 560, 640, t, 1, down=down, rows=9, x0=100, x1=1820, gap=74, ang=ang)
    if stall and t > st[3] + 6.0:
        for i in range(14):
            ph = t * 2 + i; rr = 20 + 25 * (i % 3)
            cx = 980 + (i * 70 + t * 120) % 700; cy = 470 + 30 * math.sin(ph)
            cr.new_path(); cr.arc(cx, cy, rr, ph, ph + 4.5); cr.set_source_rgba(*RED, 0.8); cr.set_line_width(4); cr.stroke()
        pill(cr, "STALL!", 1500, 300, 56, NAVY, RED, ease(prog(t, st[3] + 6.0, 0.3)))
    if k == 1 or k == 2:
        pill(cr, "LOWER PRESSURE  •  FASTER AIR", 1460, 330, 38, NAVY, CYAN, ease(prog(t, st[1] + 2.0, 0.4)))
        pill(cr, "HIGHER PRESSURE", 900, 800, 40, NAVY, AMBER, ease(prog(t, st[2], 0.4)) if k == 2 else 0)
    if k >= 2:
        L_ = 200 * (1 if not stall else max(0.3, 1 + 0.6 * ease(prog(t, st[3] + 1.0, 2.0)) - 1.3 * ease(prog(t, st[3] + 6.0, 1.0))))
        arrow(cr, 900, 520, 900, 520 - L_, GREEN, ease(prog(t, st[2] + 0.5, 0.4)), w=18, head=44)
        pill(cr, "LIFT", 1010, 520 - L_ + 20, 44, NAVY, GREEN, ease(prog(t, st[2] + 0.5, 0.4)))
    if k == 2:
        arrow(cr, 1500, 640, 1600, 760, CYAN, ease(prog(t, st[2] + 4.0, 0.4)), w=12, head=30)
        pill(cr, "AIR PUSHED DOWN", 1600, 820, 36, NAVY, CYAN, ease(prog(t, st[2] + 4.0, 0.4)))
    if k == 3 and t < st[3] + 6.0:
        pill(cr, "STEEPER ANGLE = MORE LIFT", 1460, 330, 38, NAVY, GREEN, ease(prog(t, st[3] + 0.5, 0.4)))

def sc_forces(cr, t, st, dur, v):
    k = k_of(t, st)
    title_block(cr, "THE FOUR FORCES", 190, t, 80, AMBER)
    bob = 12 * math.sin(t * 1.2) if k < 2 else (-20 * ease_io(prog(t, st[2] + 4.0, 3.0)) + 12 * math.sin(t))
    cx, cy = 960, 565 + bob
    flyer(cr, cx, cy, 13, yaw=1.35, pitch=0.16, t=t, nose=0.06 * ease(prog(t, st[2] + 4.0, 1.0)) if k >= 2 else 0)
    if k == 0: w = (ease(prog(t, 1.0, 0.5)),) * 4
    else: w = (prog(t, st[1] + 0.2, 0.5), prog(t, st[1] + 1.4, 0.5), prog(t, st[1] + 2.4, 0.5), prog(t, st[1] + 4.2, 0.5))
    if k >= 2: w = (1, 1, 1, 1)
    forces(cr, cx, cy, t, 1, which=w, L=150, size=44, ox=230, oy=100)
    if k >= 2:
        pill(cr, "LIFT = WEIGHT   •   THRUST = DRAG", 400, 300, 34, NAVY, WHITE, ease(prog(t, st[2], 0.4)) * (1 - ease(prog(t, st[2] + 4.0, 0.3))))
        pill(cr, "MORE LIFT  →  CLIMB", 400, 300, 34, NAVY, GREEN, ease(prog(t, st[2] + 4.0, 0.4)))

def sc_moonmars(cr, t, st, dur, v):
    k = k_of(t, st)
    if k == 0:
        title_block(cr, "1969: TO THE MOON", 190, t, 80, AMBER)
        moon(cr, 1350, 560, 260 * back(prog(t, 0.3, 0.7)))
        p = ease_io(prog(t, 1.0, 5.0))
        flyer(cr, 300 + 950 * p, 720 - 200 * p - 120 * math.sin(math.pi * p), 9 * (1 - 0.5 * p), yaw=0.7, pitch=0.25, t=t)
        pill(cr, "A PIECE OF THE FLYER ON APOLLO 11", 600, 330, 38, NAVY, CYAN, ease(prog(t, 3.0, 0.4)))
    else:
        title_block(cr, "2021: TO MARS", 190, t, 80, AMBER)
        a = ease(prog(t, st[1], 0.5))
        cr.new_path(); cr.rectangle(0, 760, W, 320); cr.set_source_rgba(0.6, 0.28, 0.15, a); cr.fill()
        for i in range(7):
            cr.new_path(); cr.save(); cr.translate(150 + i * 270, 800 + 40 * (i % 2)); cr.scale(1, 0.35); cr.arc(0, 0, 30 + 10 * (i % 3), 0, 6.283); cr.restore(); cr.set_source_rgba(0.45, 0.2, 0.1, a); cr.fill()
        mars(cr, 1600, 330, 110, a)
        hop = 260 * ease_io(prog(t, st[1] + 2.0, 2.0)) * (1 - ease_io(prog(t, st[1] + 7.5, 2.0)))
        helicopter(cr, 820, 700 - hop, 1.3, t, a)
        pill(cr, "INGENUITY  •  FIRST FLIGHT ON ANOTHER PLANET", 960, 300, 36, NAVY, PINK, ease(prog(t, st[1] + 1.0, 0.4)))
        if k >= 2:
            cr.new_path(); rrect(cr, 1220, 720, 520, 100, 16); cr.set_source_rgb(*FABRIC); cr.fill()
            text(cr, "WRIGHT BROTHERS FIELD", 1480, 785, 40, NAVY, HEAD, spacing=2)

def sc_count(cr, t, st, dur, v):
    cx, cy, R = 560, 520, 230; s = back(prog(t, 0, 0.6))
    glow_circle(cr, cx, cy, R * 1.6 * s, CYAN, 0.3)
    cr.new_path(); cr.arc(cx, cy, R * s, 0, 6.283); cr.set_source_rgb(0.08, 0.25, 0.55); cr.fill()
    cr.save(); cr.new_path(); cr.arc(cx, cy, R * s, 0, 6.283); cr.clip()
    for (ox, oy, rr) in [(-80, -60, 110), (100, 80, 90), (-20, 150, 70), (160, -110, 60), (-190, 60, 55)]:
        x = cx + ((ox + t * 40 + 480) % 960 - 480) * s
        cr.new_path(); cr.arc(x, cy + oy * s, rr * s, 0, 6.283); cr.set_source_rgb(0.2, 0.65, 0.45); cr.fill()
    cr.restore()
    for kk in range(7):
        ang = t * 0.5 + kk * 0.9; x, y = cx + math.cos(ang) * (R + 90), cy + math.sin(ang) * (R + 70) * 0.85
        cr.save(); cr.translate(x, y); cr.rotate(ang + math.pi / 2 + math.pi); jet(cr, 0, 0, 0.12, a=1); cr.restore()
    a = back(prog(t, 0.4, 0.5)); cr.save(); cr.translate(1330, 460); cr.scale(a, a)
    text(cr, v["n"], 0, 0, 110, AMBER, HEAD, spacing=5); cr.restore()
    text(cr, v["label"], 1330, 530, 40, WHITE, alpha=ease(prog(t, 0.8, 0.4)))
    pill(cr, "LIFT  •  THRUST  •  CONTROL", 1330, 640, 40, NAVY, CYAN, ease(prog(t, 5.0, 0.4)))
    if len(st) > 1: pill(cr, "IT BEGAN WITH 12 SECONDS", 1330, 740, 40, NAVY, PINK, ease(prog(t, st[1], 0.4)))

L.SCENES.update(title=sc_title, dream=sc_dream, cayley=sc_cayley, lilienthal=sc_lilienthal, bicycle=sc_bicycle, axes=sc_axes,
                warping=sc_warping, kittyhawk=sc_kittyhawk, windtunnel=sc_windtunnel, glider1902=sc_glider1902, engine=sc_engine,
                propeller=sc_propeller, rivals=sc_rivals, flight=sc_flight, fourflights=sc_fourflights, lift=sc_lift, forces=sc_forces,
                moonmars=sc_moonmars, count=sc_count)
