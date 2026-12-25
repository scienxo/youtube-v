"""Short #5: The Airplane. Uses plane_parts.py."""
import math, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from plane_parts import flyer, airfoil_flow, arrow, forces, jet, glider_hang, bird, bicycle, dune, moon, SAND, FABRIC, RED

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def bust(cr, x, y, r, a=1.0, col=CYAN):
    glow_circle(cr, x, y, r * 1.5, col, 0.25 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.1, 0.14, 0.3, a); cr.fill_preserve()
    cr.set_source_rgba(*col, a); cr.set_line_width(8); cr.stroke()
    cr.save(); cr.arc(x, y, r - 6, 0, 6.283); cr.clip()
    cr.new_path(); cr.arc(x, y - r * 0.18, r * 0.36, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(x, y + r * 0.75); cr.scale(1, 0.62); cr.arc(0, 0, r * 0.7, 0, 6.283); cr.restore(); cr.fill()
    cr.restore()

def timer(cr, x, y, secs, a=1.0, col=AMBER, r=95):
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.05, 0.08, 0.2, 0.9 * a); cr.fill_preserve()
    cr.set_source_rgba(*SOFT, 0.5 * a); cr.set_line_width(6); cr.stroke()
    f = min(1, secs / 12)
    cr.new_path(); cr.arc(x, y, r - 14, -math.pi / 2, -math.pi / 2 + 6.283 * f); cr.set_source_rgba(*col, a); cr.set_line_width(14); cr.stroke()
    text(cr, f"{secs:4.1f}s" if secs < 12 else "12s", x, y + 18, 54, WHITE, HEAD, alpha=a)

def hook(cr, t, rel, dur):
    k2 = at(rel, 1)
    a = ease(prog(t, 0, 0.5))
    text(cr, "DECEMBER 1903", 540, 330, 96, AMBER, HEAD, spacing=4, alpha=a)
    pill(cr, "KITTY HAWK, NORTH CAROLINA", 540, 420, 38, NAVY, CYAN, ease(prog(t, 0.6, 0.4)))
    dune(cr, 1240, 1, SAND, W, amp=60, seed=0.3)
    # wind streaks
    for i in range(10):
        p = (t * 0.45 + i * 0.137) % 1; xx = W * (1.1 - 1.3 * p); yy = 560 + (i * 97) % 560
        cr.new_path(); cr.move_to(xx, yy); cr.line_to(xx + 120, yy); cr.set_source_rgba(1, 1, 1, 0.25 * min(1, p * 5, (1 - p) * 5)); cr.set_line_width(4); cr.stroke()
    # flyer rises after the launch
    lift = ease_io(prog(t, 3.0, 5.0)); x = 300 + 480 * lift; y = 1100 - 300 * lift
    flyer(cr, x, y, 13, yaw=0.95, pitch=0.22, t=t, spin=1.0, nose=0.05 * lift)
    if t > k2 - 0.3:
        timer(cr, 540, 600, min(12.0, (t - k2 + 0.3) * 4.0), ease(prog(t, k2 - 0.3, 0.4)))

def bikes(cr, t, rel, dur):
    k2 = at(rel, 1)
    a = ease(prog(t, 0, 0.4))
    text(cr, "THE WRIGHT BROTHERS", 540, 330, 92, AMBER, HEAD, spacing=3, alpha=a)
    if t < k2:
        bust(cr, 330, 640, 165 * back(prog(t, 0.2, 0.6)), 1, CYAN); bust(cr, 750, 640, 165 * back(prog(t, 0.5, 0.6)), 1, PINK)
        pill(cr, "WILBUR  b.1867", 330, 860, 38, NAVY, CYAN, ease(prog(t, 1.0, 0.4)))
        pill(cr, "ORVILLE  b.1871", 750, 860, 38, NAVY, PINK, ease(prog(t, 1.3, 0.4)))
        bicycle(cr, 540, 1150, 1.3, t, ease(prog(t, 2.5, 0.5)), AMBER)
        pill(cr, "BICYCLE SHOP  •  DAYTON, OHIO", 540, 1290, 40, NAVY, AMBER, ease(prog(t, 3.2, 0.4)))
    else:
        lt = t - k2
        glider_hang(cr, 540, 560, 1.1, t, ease(prog(lt, 0, 0.4)) * (1 - ease(prog(lt, 2.6, 0.4))))
        if lt < 3.0: pill(cr, "GLIDERS COULD SOAR...", 540, 860, 46, NAVY, CYAN, ease(prog(lt, 0.2, 0.4)))
        if lt > 2.6:
            lean = 0.22 * math.sin(t * 2.2)
            bicycle(cr, 540, 1010, 1.6, t, ease(prog(lt, 2.6, 0.4)), AMBER, lean=lean)
            pill(cr, "...BUT NOBODY COULD STEER", 540, 560, 46, NAVY, PINK, ease(prog(lt, 2.8, 0.4)))
            banner = back(prog(lt, 4.4, 0.5))
            cr.save(); cr.translate(540, 1270); cr.scale(banner, banner)
            text(cr, "CONTROL = BALANCE", 0, 0, 84, GREEN, HEAD, spacing=3); cr.restore()

def wings(cr, t, rel, dur):
    k2 = at(rel, 1)
    if t < k2:
        text(cr, "A HOMEMADE WIND TUNNEL", 540, 330, 76, AMBER, HEAD, spacing=2, alpha=ease(prog(t, 0, 0.4)))
        # tunnel box
        cr.new_path(); rrect(cr, 90, 560, 900, 330, 20); cr.set_source_rgba(0.25, 0.18, 0.1, 0.9); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.6); cr.set_line_width(5); cr.stroke()
        cr.new_path(); rrect(cr, 330, 610, 360, 230, 10); cr.set_source_rgba(0.05, 0.08, 0.2, 1); cr.fill()
        # fan
        for b in range(4):
            ang = t * 14 + b * 1.5708
            cr.new_path(); cr.move_to(170, 725); cr.line_to(170 + 60 * math.cos(ang), 725 + 60 * math.sin(ang)); cr.set_source_rgba(*SOFT, 1); cr.set_line_width(14); cr.stroke()
        for i in range(6):
            p = (t * 0.9 + i / 6) % 1; xx = 240 + 700 * p; yy = 640 + i * 34
            cr.new_path(); cr.move_to(xx, yy); cr.line_to(xx + 60, yy); cr.set_source_rgba(*CYAN, 0.7 * min(1, p * 5, (1 - p) * 5)); cr.set_line_width(4); cr.stroke()
        # model wing cycles
        from plane_parts import airfoil
        n = int(max(0, t - 0.8) / 0.35)
        airfoil(cr, 510, 745, 300, 0.12 + 0.05 * math.sin(n), (0.9, 0.85, 0.7) if n % 2 else SOFT, 1)
        cnt = min(200, int(max(0, t - 0.8) * 50))
        text(cr, f"{cnt}" if cnt < 100 else "100+", 540, 1100, 150, WHITE, HEAD, spacing=4)
        text(cr, "MODEL WINGS TESTED", 540, 1180, 52, SOFT)
    else:
        lt = t - k2
        text(cr, "WING WARPING", 540, 330, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(lt, 0, 0.4)))
        w = math.sin(lt * 1.6) * ease(prog(lt, 0.6, 0.6))
        roll = -0.22 * w * ease(prog(lt, 0.6, 0.6))
        flyer(cr, 540, 800, 21, yaw=0.12, pitch=0.25, t=t, warp=w * 1.4, roll=roll)
        lab = "TWIST  →  ROLL RIGHT" if w > 0.2 else ("TWIST  →  ROLL LEFT" if w < -0.2 else "TWIST THE WING TIPS")
        pill(cr, lab, 540, 1210, 48, NAVY, GREEN if abs(w) > 0.2 else CYAN, ease(prog(lt, 0.4, 0.4)))

def flight(cr, t, rel, dur):
    k2 = at(rel, 1)
    text(cr, "DECEMBER 17, 1903", 540, 330, 92, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    gy = 1120
    dune(cr, gy, 1, SAND, W, amp=20, seed=1.2)
    # launch rail
    cr.new_path(); cr.rectangle(60, gy - 8, 330, 10); cr.set_source_rgb(0.45, 0.3, 0.15); cr.fill()
    if t < k2:
        p = ease_io(prog(t, 0.8, 4.4)); x = 220 + 620 * p; y = gy - 110 - 140 * math.sin(math.pi * min(1, p * 1.05))
        flyer(cr, x, y, 11, yaw=1.3, pitch=0.18, t=t, nose=0.04)
        # distance measure
        if p > 0:
            cr.new_path(); cr.move_to(200, gy + 70); cr.line_to(x, gy + 70); cr.set_source_rgba(*CYAN, 1); cr.set_line_width(6); cr.stroke()
            text(cr, f"{int(120 * p)} FT", (200 + x) / 2, gy + 140, 64, WHITE, HEAD, spacing=2)
        timer(cr, 540, 620, 12 * prog(t, 0.8, 4.4), ease(prog(t, 0.5, 0.4)))
        pill(cr, "ORVILLE WRIGHT", 540, 440, 44, NAVY, PINK, ease(prog(t, 1.0, 0.4)))
    else:
        lt = t - k2
        # compare: 120 ft vs 852 ft bars
        for i, (lab, ft, col, tt) in enumerate([("FLIGHT 1  •  12 s", 120, PINK, 0), ("FLIGHT 4  •  59 s", 852, GREEN, 2.2)]):
            b = ease(prog(lt, tt, 1.6)); y = 620 + i * 260
            text(cr, lab, 90, y - 30, 50, col, HEAD, align="l", spacing=2, alpha=ease(prog(lt, tt, 0.3)))
            cr.new_path(); rrect(cr, 90, y, max(1, 900 * ft / 852 * b), 70, 20); cr.set_source_rgba(*col, ease(prog(lt, tt, 0.3))); cr.fill()
            if b > 0: text(cr, f"{int(ft * b)} FT", 90 + 900 * ft / 852 * b + (20 if ft < 500 else -20), y + 52, 50, WHITE if ft < 500 else NAVY, HEAD, align="l" if ft < 500 else "r", alpha=ease(prog(lt, tt, 0.3)))
        flyer(cr, 540 + 300 * math.sin(lt * 0.25), 1010 - 30 * math.sin(lt * 1.3), 9, yaw=1.45, pitch=0.12, t=t)
        pill(cr, "WILBUR WRIGHT", 540, 440, 44, NAVY, GREEN, ease(prog(lt, 2.4, 0.4)))

def lift(cr, t, rel, dur):
    text(cr, "HOW A PLANE FLIES", 540, 330, 96, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    if t < 4.6:
        a = ease(prog(t, 0.2, 0.5))
        airfoil_flow(cr, 520, 760, 560, t, a, rows=8, x0=0, x1=W)
        arrow(cr, 520, 700, 520, 470, GREEN, ease(prog(t, 1.2, 0.5)), w=18, head=44)
        pill(cr, "LIFT", 640, 520, 46, NAVY, GREEN, ease(prog(t, 1.2, 0.5)))
        pill(cr, "AIR PUSHED DOWN", 760, 1120, 42, NAVY, CYAN, ease(prog(t, 2.2, 0.5)))
    else:
        lt = t - 4.6; a = ease(prog(lt, 0, 0.4))
        flyer(cr, 540, 800, 12, yaw=1.35, pitch=0.15, t=t, a=a)
        forces(cr, 540, 800, t, a, which=(prog(lt, 0.2, 0.5), prog(lt, 0.6, 0.5), prog(lt, 1.6, 0.5), prog(lt, 2.0, 0.5)), L=180, size=44, ox=165, oy=95)

def today(cr, t, rel, dur):
    a = back(prog(t, 0, 0.6)); cr.save(); cr.translate(540, 360); cr.scale(a, a)
    text(cr, "1903  →  1969", 0, 0, 120, AMBER, HEAD, spacing=4); cr.restore()
    text(cr, "From 12 seconds to the Moon", 540, 440, 50, WHITE, alpha=ease(prog(t, 0.6, 0.4)))
    moon(cr, 760, 760, 200 * back(prog(t, 0.6, 0.7)))
    # rocket arc carrying the flyer
    p = ease_io(prog(t, 1.4, 3.5))
    x = 220 + 480 * p; y = 1180 - 360 * p - 120 * math.sin(math.pi * p)
    flyer(cr, x, y, 4.5 * (1 - 0.4 * p), yaw=0.7, pitch=0.25, t=t)
    pill(cr, "A PIECE OF THE FLYER WENT TO THE MOON", 540, 1100, 36, NAVY, PINK, ease(prog(t, 4.0, 0.4)))

SCENES = dict(hook=hook, bikes=bikes, wings=wings, flight=flight, lift=lift, today=today)
SERIES = "HOW IT WAS INVENTED #5"
NEXT = "The Camera"
