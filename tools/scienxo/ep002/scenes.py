import math, sys
sys.path.insert(0, "/home/claude/scienxo"); sys.path.insert(0, "/home/claude/scienxo/ep001")
from engine import *
from telephone_parts import waves, label, face, ear, BRASS, DARK

def note(cr, x, y, size, col, alpha=1.0):
    if alpha <= 0: return
    s = size / 70.0; cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.rotate(-0.4); cr.scale(1.3, 1); cr.arc(0, 0, 14, 0, 6.283); cr.restore(); cr.set_source_rgba(*col, alpha); cr.fill()
    cr.new_path(); cr.move_to(16, -4); cr.line_to(16, -62); cr.curve_to(30, -52, 40, -45, 38, -30); cr.set_line_width(6); cr.stroke()
    cr.restore()

def radio_set(cr, x, y, s=1.0, a=1.0, t=0.0):
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -200, -130, 400, 260, 40); cr.set_source_rgba(0.45, 0.25, 0.12, a); cr.fill()
    rrect(cr, -175, -105, 210, 210, 30); cr.set_source_rgba(0.85, 0.7, 0.45, a); cr.fill()
    for k in range(7):
        cr.new_path(); cr.move_to(-160, -80 + k * 27); cr.line_to(20, -80 + k * 27); cr.set_source_rgba(0.45, 0.25, 0.12, a); cr.set_line_width(7); cr.stroke()
    for j, yy in enumerate((-50, 50)):
        cr.new_path(); cr.arc(115, yy, 38, 0, 6.283); cr.set_source_rgba(*BRASS, a); cr.fill()
        cr.new_path(); cr.move_to(115, yy); cr.line_to(115 + 30 * math.cos(t * (1 + j) + j), yy + 30 * math.sin(t * (1 + j) + j))
        cr.set_source_rgba(*DARK, a); cr.set_line_width(6); cr.stroke()
    cr.new_path(); cr.move_to(120, -130); cr.line_to(230, -300); cr.set_source_rgba(*SOFT, a); cr.set_line_width(7); cr.stroke()
    cr.restore()

def mast(cr, x, y, h, a=1.0, col=SOFT):
    cr.new_path(); cr.move_to(x - 60, y); cr.line_to(x, y - h); cr.line_to(x + 60, y)
    for k in range(1, 6):
        yy = y - h * k / 6; w = 60 * (1 - k / 6); cr.move_to(x - w, yy); cr.line_to(x + w, yy)
    cr.set_source_rgba(*col, a); cr.set_line_width(5); cr.stroke()
    glow_circle(cr, x, y - h, 30, PINK, a)

def rings(cr, x, y, t, col, a=1.0, maxr=420, n=4, speed=0.6):
    for i in range(n):
        ph = (t * speed + i / n) % 1; cr.new_path(); cr.arc(x, y, 20 + ph * maxr, 0, 6.283)
        cr.set_source_rgba(*col, a * 0.7 * (1 - ph)); cr.set_line_width(6); cr.stroke()

def hook(cr, t, rel, dur):
    rings(cr, 540, 650, t, CYAN, maxr=480)
    glow_circle(cr, 540, 700, 320, AMBER, 0.25)
    radio_set(cr, 540, 720, 1.25 * back(prog(t, 0, 0.7)), t=t)
    for k in range(5):
        ph = (t * 0.5 + k / 5) % 1; x = 220 + k * 160; y = 420 - ph * 120
        note(cr, x, y, 70, AMBER, (1 - ph) * ease(prog(t, 0.6, 0.5)))
    ts = back(prog(t, 0.3, 0.6)); cr.save(); cr.translate(540, 1110); cr.scale(ts, ts)
    text(cr, "THE RADIO", 0, 0, 140, WHITE, HEAD, spacing=5); cr.restore()
    pill(cr, "CHRISTMAS EVE, 1906", 540, 1200, 40, NAVY, AMBER, ease(prog(t, 0.8, 0.5)))

def wavesc(cr, t, rel, dur):
    # sine wave across with labels
    a0 = ease(prog(t, 0, 0.4))
    text(cr, "INVISIBLE WAVES", 540, 330, 96, AMBER, HEAD, spacing=3, alpha=a0)
    cr.new_path()
    for x in range(60, 1020, 4):
        y = 700 + 120 * math.sin((x - t * 260) * 0.012) * math.exp(-((x - 540) / 600) ** 2 * 0.5)
        (cr.move_to if x == 60 else cr.line_to)(x, y)
    cr.set_source_rgba(*CYAN, a0); cr.set_line_width(9); cr.stroke()
    cr.new_path()
    for x in range(60, 1020, 4):
        y = 700 + 120 * math.sin((x - t * 260) * 0.012 + 1.57) * 0.6
        (cr.move_to if x == 60 else cr.line_to)(x, y)
    cr.set_source_rgba(*PINK, a0 * 0.7); cr.set_line_width(6); cr.stroke()
    for i, (yr, who, col) in enumerate([("1860s", "MAXWELL: PREDICTED", CYAN), ("1887", "HERTZ: PROVED", GREEN)]):
        a = back(prog(t, rel[i][0], 0.45)) if i < len(rel) else 0
        if a <= 0: continue
        cr.save(); cr.translate(540, 920 + i * 130); cr.scale(a, a)
        rrect(cr, -420, -52, 840, 104, 30); cr.set_source_rgba(1, 1, 1, 0.08); cr.fill_preserve(); cr.set_source_rgb(*col); cr.set_line_width(4); cr.stroke()
        text(cr, yr, -300, 18, 52, col, HEAD); text(cr, who, 90, 16, 44, WHITE); cr.restore()

def atlantic(cr, t, rel, dur):
    text(cr, "ACROSS THE ATLANTIC", 540, 330, 86, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    # ocean
    cr.new_path(); rrect(cr, 60, 500, 960, 520, 40); cr.set_source_rgba(0.08, 0.25, 0.5, 0.6); cr.fill()
    for k in range(6):
        cr.new_path()
        for x in range(80, 1000, 6): (cr.move_to if x == 80 else cr.line_to)(x, 560 + k * 80 + 8 * math.sin(x * 0.04 + t * 2 + k))
        cr.set_source_rgba(1, 1, 1, 0.12); cr.set_line_width(3); cr.stroke()
    mast(cr, 900, 900, 260, 1, SOFT); text(cr, "ENGLAND", 900, 960, 40, CYAN, HEAD, spacing=2)
    mast(cr, 230, 900, 260, 1, SOFT); text(cr, "NEWFOUNDLAND", 250, 960, 40, PINK, HEAD, spacing=2)
    if len(rel) > 1 and t > rel[1][0]:
        p = ease_io(prog(t, rel[1][0], 2.2)); rings(cr, 900, 640, t, AMBER, maxr=300, n=3)
        x = 900 - 670 * p; y = 640 - 220 * math.sin(p * math.pi)
        glow_circle(cr, x, y, 50, AMBER, 1)
        pill(cr, "1901", 540, 440, 50, NAVY, AMBER, ease(prog(t, rel[1][0], 0.4)))
        if p >= 1: banner_s(cr, "SIGNAL RECEIVED!", 540, 1180, GREEN, rel[1][0] + 2.2, t)

def banner_s(cr, s, x, y, col, t0, t):
    b = back(prog(t, t0, 0.4))
    if b <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(-0.04); cr.scale(b, b)
    rrect(cr, -330, -62, 660, 124, 22); cr.set_source_rgb(*col); cr.fill(); text(cr, s, 0, 24, 66, NAVY, HEAD, spacing=2); cr.restore()

def how(cr, t, rel, dur):
    text(cr, "HOW RADIO WORKS", 540, 330, 92, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    def on(i): return ease(prog(t, rel[i][0] - 0.1, 0.4)) if i < len(rel) else 0
    a1 = on(1)
    if a1:
        mast(cr, 230, 1000, 380, a1, SOFT); label(cr, "TRANSMITTER", 230, 1060, CYAN, a1)
        # current bouncing in antenna
        yy = 1000 - 190 + 170 * math.sin(t * 8)
        glow_circle(cr, 230, yy, 40, GREEN, a1)
    a2 = on(2)
    if a2:
        for i in range(5):
            ph = (t * 0.7 + i / 5) % 1; r = 40 + ph * 560
            cr.new_path(); cr.arc(230, 620, r, -0.5, 0.5); cr.set_source_rgba(*AMBER, a2 * (1 - ph)); cr.set_line_width(8); cr.stroke()
        label(cr, "RADIO WAVES", 540, 520, AMBER, a2)
    a3 = on(3)
    if a3:
        radio_set(cr, 800, 900, 0.7, a3, t)
        label(cr, "YOUR RADIO", 800, 1060, PINK, a3)
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1; note(cr, 700 + k * 90, 720 - ph * 120, 60, AMBER, a3 * (1 - ph))

def today(cr, t, rel, dur):
    text(cr, "THE SAME WAVES", 540, 330, 96, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    items = [("RADIO", CYAN), ("TV", PINK), ("WI-FI", GREEN), ("PHONES", AMBER)]
    rings(cr, 540, 760, t, CYAN, maxr=380, n=4)
    for i, (s, col) in enumerate(items):
        a = back(prog(t, 0.3 + i * 0.5, 0.4)); ang = -math.pi / 2 + i * math.pi / 2 + 0.785
        x, y = 540 + 300 * math.cos(ang), 760 + 300 * math.sin(ang)
        if a > 0:
            cr.save(); cr.translate(x, y); cr.scale(a, a); rrect(cr, -150, -50, 300, 100, 50); cr.set_source_rgb(*col); cr.fill()
            text(cr, s, 0, 20, 54, NAVY, HEAD, spacing=2); cr.restore()
    glow_circle(cr, 540, 760, 70, AMBER, 1); cr.new_path(); cr.arc(540, 760, 30, 0, 6.283); cr.set_source_rgb(*AMBER); cr.fill()

SCENES = dict(hook=hook, waves=wavesc, atlantic=atlantic, how=how, today=today)
SERIES = "HOW IT WAS INVENTED #2"
NEXT = "The Air-Filled Tyre"
