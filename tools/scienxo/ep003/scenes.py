"""Short #3: The Air-Filled Tyre. Also holds reusable tyre drawings (tyre, wheel_solid, molecules, gatepost)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
from engine import *

RUBBER = (0.13, 0.13, 0.16); TREAD = (0.22, 0.22, 0.27); RIM = (0.75, 0.78, 0.85); WOOD = (0.62, 0.42, 0.22); IRON = (0.45, 0.47, 0.52)

def tyre(cr, x, y, R, rot=0.0, a=1.0, squash=0.0, glow=None, spokes=8, thick=0.24, hub=True):
    """Air tyre with tread blocks; squash flattens the bottom (contact patch)."""
    if a <= 0: return
    cr.new_path(); cr.save(); cr.translate(x, y)
    if glow: glow_circle(cr, 0, 0, R * 1.5, glow, 0.25 * a)
    sy = 1 - 0.12 * squash; cr.save(); cr.translate(0, R * (1 - sy)); cr.scale(1 + 0.05 * squash, sy)
    cr.new_path(); cr.arc(0, 0, R, 0, 6.283); cr.set_source_rgba(*RUBBER, a); cr.fill()
    # tread blocks
    n = 28
    for i in range(n):
        ang = rot + i * 2 * math.pi / n
        cr.save(); cr.rotate(ang); cr.new_path(); rrect(cr, R * 0.9, -R * 0.05, R * 0.12, R * 0.1, R * 0.02)
        cr.set_source_rgba(*TREAD, a); cr.fill(); cr.restore()
    cr.new_path(); cr.arc(0, 0, R * 0.995, 0, 6.283); cr.set_source_rgba(0.3, 0.3, 0.36, a); cr.set_line_width(R * 0.025); cr.stroke()
    ri = R * (1 - thick)
    cr.new_path(); cr.arc(0, 0, ri, 0, 6.283); cr.set_source_rgba(*RIM, a); cr.fill()
    cr.new_path(); cr.arc(0, 0, ri * 0.86, 0, 6.283); cr.set_source_rgba(0.08, 0.1, 0.2, a); cr.fill()
    for i in range(spokes):
        ang = rot + i * 2 * math.pi / spokes; cr.new_path(); cr.move_to(0, 0); cr.line_to(ri * 0.86 * math.cos(ang), ri * 0.86 * math.sin(ang))
        cr.set_source_rgba(*RIM, a); cr.set_line_width(max(2, R * 0.03)); cr.stroke()
    if hub:
        cr.new_path(); cr.arc(0, 0, R * 0.12, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill()
    cr.restore(); cr.restore()

def wheel_solid(cr, x, y, R, rot=0.0, a=1.0, wood=True):
    """Old wooden wheel with an iron rim."""
    if a <= 0: return
    cr.new_path(); cr.save(); cr.translate(x, y)
    cr.new_path(); cr.arc(0, 0, R, 0, 6.283); cr.set_source_rgba(*IRON, a); cr.fill()
    cr.new_path(); cr.arc(0, 0, R * 0.9, 0, 6.283); cr.set_source_rgba(*(WOOD if wood else IRON), a); cr.fill()
    cr.new_path(); cr.arc(0, 0, R * 0.78, 0, 6.283); cr.set_source_rgba(0.06, 0.08, 0.18, a); cr.fill()
    for i in range(10):
        ang = rot + i * 0.6283; cr.new_path(); cr.move_to(0, 0); cr.line_to(R * 0.8 * math.cos(ang), R * 0.8 * math.sin(ang))
        cr.set_source_rgba(*(WOOD if wood else IRON), a); cr.set_line_width(max(3, R * 0.07)); cr.stroke()
    cr.new_path(); cr.arc(0, 0, R * 0.16, 0, 6.283); cr.set_source_rgba(*(WOOD if wood else IRON), a); cr.fill()
    cr.new_path(); cr.arc(0, 0, R * 0.07, 0, 6.283); cr.set_source_rgba(*IRON, a); cr.fill()
    cr.restore()

def cobbles(cr, x0, x1, y, t=0.0, speed=0.0, a=1.0, size=60):
    off = (t * speed) % size
    for i in range(int((x1 - x0) / size) + 2):
        x = x0 + i * size - off
        if x < x0 - size or x > x1: continue
        cr.new_path(); cr.save(); cr.translate(x + size / 2, y); cr.scale(1, 0.45); cr.arc(0, 0, size * 0.46, math.pi, 2 * math.pi); cr.restore()
        cr.set_source_rgba(0.42, 0.42, 0.5, a); cr.fill()

def molecules(cr, cx, cy, r_in, r_out, t, n=40, a=1.0, col=CYAN, squeeze=0.0, seed=3, rad=7):
    """Bouncing air molecules inside the ring between r_in and r_out."""
    rnd = random.Random(seed)
    for i in range(n):
        ang0 = rnd.uniform(0, 6.283); w = rnd.uniform(0.3, 0.9) * rnd.choice([-1, 1])
        rr = r_in + (r_out - r_in) * (0.5 + 0.45 * math.sin(t * rnd.uniform(4, 9) + rnd.uniform(0, 6)))
        ang = ang0 + w * t
        px, py = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        if squeeze and py > cy: py = cy + (py - cy) * (1 - 0.25 * squeeze)
        cr.new_path(); cr.arc(px, py, rad, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()

def gatepost(cr, x, y, h, a=1.0):
    cr.new_path(); rrect(cr, x - 26, y - h, 52, h, 8); cr.set_source_rgba(0.5, 0.35, 0.2, a); cr.fill()
    cr.new_path(); cr.move_to(x - 30, y - h); cr.line_to(x, y - h - 30); cr.line_to(x + 30, y - h); cr.close_path(); cr.fill()

def boy(cr, x, y, s=1.0, a=1.0, shake=0.0):
    """Simple generic child silhouette on a tricycle seat."""
    cr.save(); cr.translate(x, y + shake); cr.scale(s, s); cr.new_path()
    cr.arc(0, -150, 42, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.new_path(); rrect(cr, -40, -105, 80, 110, 30); cr.set_source_rgba(*PINK, a); cr.fill()
    cr.new_path(); cr.move_to(30, -70); cr.line_to(110, -60); cr.set_source_rgba(*SOFT, a); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()

def tricycle(cr, x, y, t, a=1.0, air=False, bump=0.0):
    sh = -abs(math.sin(t * 14)) * 22 * bump if not air else -abs(math.sin(t * 14)) * 4 * bump
    cr.save(); cr.translate(x, y)
    if air: tyre(cr, 160, 0, 120, -t * 3, a, squash=0.4)
    else: wheel_solid(cr, 160, 0, 120, -t * 3, a, wood=False)
    for xx in (-170, -60):
        if air: tyre(cr, xx, 50, 70, -t * 5, a, spokes=6)
        else: wheel_solid(cr, xx, 50, 70, -t * 5, a, wood=False)
    cr.new_path(); cr.move_to(-120, 50 + sh); cr.line_to(160, 0 + sh); cr.line_to(160, -160 + sh); cr.move_to(130, -160 + sh); cr.line_to(200, -160 + sh)
    cr.set_source_rgba(*CYAN, a); cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.new_path(); rrect(cr, -100, -20 + sh, 90, 22, 10); cr.set_source_rgba(*AMBER, a); cr.fill()
    boy(cr, -55, -30 + sh, 0.9, a)
    cr.restore()

def shock_lines(cr, x, y, t, col=PINK, a=1.0):
    if (t * 6) % 1 > 0.5: return
    for k in range(3):
        ang = -2.4 + k * 0.55; cr.new_path(); cr.move_to(x + 70 * math.cos(ang), y + 70 * math.sin(ang)); cr.line_to(x + 120 * math.cos(ang), y + 120 * math.sin(ang))
        cr.set_source_rgba(*col, a); cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

# ---------- Short scenes ----------
def hook(cr, t, rel, dur):
    fix = rel[1][0] if len(rel) > 1 else 1e9
    air = t > fix + 0.6
    text(cr, "1887  •  BELFAST", 540, 330, 64, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    cobbles(cr, 0, W, 1105, t, 0 if air else 300)
    if air:
        cr.new_path(); cr.rectangle(0, 1085, W, 8); cr.set_source_rgb(0.4, 0.4, 0.48); cr.fill()
    cr.save(); cr.translate(540, 1000); cr.scale(1.45, 1.45); tricycle(cr, -20, -70, t, 1, air=air, bump=1); cr.restore()
    if not air: shock_lines(cr, 820, 1010, t)
    if t > fix:
        p = back(prog(t, fix, 0.5)); cr.save(); cr.translate(540, 1228); cr.scale(p, p)
        text(cr, "FILL IT WITH AIR!", 0, 0, 104, WHITE, HEAD, spacing=4); cr.restore()
        if air: pill(cr, "THE AIR-FILLED TYRE", 540, 1300, 40, NAVY, CYAN, ease(prog(t, fix + 0.6, 0.4)))
    else:
        pill(cr, "BUMP!  BUMP!  BUMP!", 540, 1220, 48, NAVY, PINK, ease(prog(t, 0.6, 0.4)))

def yard(cr, t, rel, dur):
    text(cr, "THE YARD TEST", 540, 330, 96, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "JOHN BOYD DUNLOP  •  VET", 540, 430, 40, NAVY, CYAN, ease(prog(t, 0.3, 0.4)))
    go = rel[1][0] + 2.0 if len(rel) > 1 else 1e9
    hit = (rel[2][0] + 4.0 if len(rel) > 2 else 1e9) - go
    gatepost(cr, 990, 1180, 560)
    # back lane: air wheel; front lane: metal wheel
    cr.new_path(); cr.rectangle(40, 890, 1000, 8); cr.set_source_rgba(*SOFT, 0.6); cr.fill()
    cr.new_path(); cr.rectangle(40, 1180, 1000, 8); cr.set_source_rgba(*SOFT, 0.6); cr.fill()
    T = t - go
    pm = ease(prog(T, 0, max(1.0, hit * 0.45))); xm = 160 + 300 * pm
    wheel_solid(cr, xm, 1060, 120, xm / 120, 1, wood=False); pill(cr, "SOLID METAL", xm, 900 + 0, 0, NAVY, PINK, 0)
    text(cr, "SOLID METAL", xm, 1240, 44, PINK, HEAD, spacing=2)
    if T < 0: xa = 160
    elif T < hit: xa = 160 + 680 * ease_io(T / hit)
    else: xa = 840 - 160 * ease(prog(T, hit, 0.9))
    tyre(cr, xa, 770, 120, xa / 120, 1, glow=CYAN); text(cr, "AIR-FILLED", xa, 610, 44, CYAN, HEAD, spacing=2)
    if hit - 0.1 < T < hit + 0.4: glow_circle(cr, 960, 770, 140, AMBER, 0.8)
    if T > hit: pill(cr, "BOING!", 780, 520, 54, NAVY, AMBER, back(prog(T, hit, 0.4)))

def thomson(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.4))
    text(cr, "NOT THE FIRST!", 540, 330, 104, PINK, HEAD, spacing=3, alpha=a)
    b = rel[1][0] if len(rel) > 1 else 1e9
    s = back(prog(t, b, 0.6))
    if s > 0:
        cr.save(); cr.translate(540, 760); cr.scale(s, s)
        cr.new_path(); rrect(cr, -300, -300, 600, 600, 30); cr.set_source_rgb(0.95, 0.9, 0.78); cr.fill()
        text(cr, "PATENT", 0, -200, 70, (0.4, 0.25, 0.1), HEAD, spacing=6)
        tyre(cr, 0, 20, 150, t * 0.5, 1, spokes=10)
        text(cr, "\u201cAERIAL WHEELS\u201d", 0, 240, 44, (0.4, 0.25, 0.1), HEAD, spacing=2)
        cr.restore()
        pill(cr, "ROBERT WILLIAM THOMSON  •  1845", 540, 1150, 40, NAVY, AMBER, ease(prog(t, b + 0.5, 0.4)))
        if len(rel) > 1 and t > rel[1][1] - 2.2:
            text(cr, "TOO EARLY... FORGOTTEN", 540, 1240, 52, SOFT, alpha=ease(prog(t, rel[1][1] - 2.2, 0.5)))

def how(cr, t, rel, dur):
    text(cr, "THE SECRET: AIR", 540, 330, 100, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    st2 = rel[2][0] if len(rel) > 2 else 1e9
    bump = 0.0
    if t > st2:
        ph = ((t - st2) * 0.7) % 1; bump = math.sin(min(1, ph / 0.35) * math.pi) if ph < 0.35 else 0
    cx, cy, R = 540, 760, 300
    # cross-section ring
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgb(*RUBBER); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.92, 0, 6.283); cr.set_source_rgb(0.05, 0.12, 0.25); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.55, 0, 6.283); cr.set_source_rgb(*RUBBER); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.5, 0, 6.283); cr.set_source_rgb(*RIM); cr.fill()
    cr.new_path(); cr.arc(cx, cy, R * 0.42, 0, 6.283); cr.set_source_rgb(0.08, 0.1, 0.2); cr.fill()
    ma = ease(prog(t, rel[1][0] if len(rel) > 1 else 0, 0.5))
    molecules(cr, cx, cy, R * 0.6, R * 0.88, t, n=70, a=ma, squeeze=bump, rad=9)
    if ma > 0:
        for k in range(8):
            ang = k * 0.785 + 0.39; r0 = R * 0.95 + 18 * math.sin(t * 6 + k)
            cr.new_path(); cr.move_to(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)); cr.line_to(cx + (r0 + 60) * math.cos(ang), cy + (r0 + 60) * math.sin(ang))
            cr.set_source_rgba(*AMBER, ma); cr.set_line_width(8); cr.stroke()
        if t < st2: pill(cr, "AIR PUSHES OUTWARD", 540, 1250, 44, NAVY, CYAN, ma)
    if t > st2:
        by = cy + R + 40 - 70 * bump
        cr.new_path(); cr.move_to(cx - 120, cy + R + 80); cr.curve_to(cx - 40, by, cx + 40, by, cx + 120, cy + R + 80); cr.close_path()
        cr.set_source_rgb(*PINK); cr.fill()
        banner_y = 1250; pill(cr, "SQUEEZES LIKE A SPRING", 540, banner_y, 44, NAVY, GREEN, ease(prog(t, st2, 0.4)))

def today(cr, t, rel, dur):
    a = back(prog(t, 0, 0.6)); cr.save(); cr.translate(540, 420); cr.scale(a, a)
    text(cr, "2 BILLION+", 0, 0, 150, AMBER, HEAD, spacing=4); cr.restore()
    text(cr, "tyres made every year", 540, 500, 54, WHITE, alpha=ease(prog(t, 0.4, 0.4)))
    items = [("BIKES", CYAN), ("CARS", PINK), ("TRUCKS", GREEN), ("JETS", AMBER)]
    for i, (s, col) in enumerate(items):
        b = back(prog(t, 0.8 + i * 0.45, 0.45))
        if b <= 0: continue
        x = 290 + (i % 2) * 500; y = 760 + (i // 2) * 330
        cr.save(); cr.translate(x, y); cr.scale(b, b)
        tyre(cr, 0, -20, 110, t * 2 + i, 1, glow=col, spokes=6)
        pill(cr, s, 0, 150, 44, NAVY, col)
        cr.restore()

SCENES = dict(hook=hook, yard=yard, thomson=thomson, how=how, today=today)
SERIES = "HOW IT WAS INVENTED #3"
NEXT = "The Light Bulb"
