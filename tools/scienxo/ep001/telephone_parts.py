import math, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import *

BRASS = (0.85, 0.62, 0.25); DARK = (0.12, 0.12, 0.16)

def candlestick(cr, x, y, s=1.0, a=1.0, ring=0.0):
    cr.new_path()
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    # base
    cr.save(); cr.scale(1, 0.32); cr.arc(0, 330, 120, 0, 6.283); cr.restore()
    cr.set_source_rgba(*DARK, a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, a); cr.set_line_width(6); cr.stroke()
    # stem
    rrect(cr, -18, -40, 36, 150, 14); cr.set_source_rgba(*DARK, a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, a); cr.stroke()
    # mouthpiece cone
    cr.move_to(-20, -40); cr.line_to(-70, -130); cr.line_to(70, -130); cr.line_to(20, -40); cr.close_path()
    cr.set_source_rgba(*BRASS, a); cr.fill()
    cr.save(); cr.scale(1, 0.3); cr.arc(0, -130 / 0.3, 70, 0, 6.283); cr.restore(); cr.set_source_rgba(0.3, 0.22, 0.1, a); cr.fill()
    # hook + receiver
    sh = math.sin(ring * 40) * 6 * (ring > 0)
    cr.move_to(18, 0); cr.line_to(70, 0); cr.set_source_rgba(*BRASS, a); cr.set_line_width(8); cr.stroke()
    cr.save(); cr.translate(95 + sh, 40); cr.rotate(0.1)
    rrect(cr, -20, -70, 40, 140, 18); cr.set_source_rgba(*DARK, a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, a); cr.set_line_width(5); cr.stroke()
    cr.restore()
    # cord
    cr.move_to(95 + sh, 110); cr.curve_to(140, 200, 60, 260, 40, 300)
    cr.set_source_rgba(0.6, 0.6, 0.65, a); cr.set_line_width(5); cr.stroke()
    cr.restore()

def waves(cr, x, y, direction, t, color, n=4, spacing=38, start=30, height=70, alpha=1.0):
    cr.new_path()
    for i in range(n):
        ph = (t * 1.4 + i / n) % 1.0
        r = start + ph * spacing * n
        a = alpha * (1 - ph)
        cr.save(); cr.translate(x, y)
        ang = 0 if direction > 0 else math.pi
        cr.new_path(); cr.arc(0, 0, r, ang - 0.6, ang + 0.6) if direction > 0 else cr.arc(0, 0, r, math.pi - 0.6, math.pi + 0.6)
        cr.set_source_rgba(*color, a); cr.set_line_width(7); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()

def diaphragm(cr, x, y, t, amp, color, h=150, label=None, a=1.0):
    cr.new_path()
    b = amp * math.sin(t * 28)
    cr.move_to(x, y - h / 2); cr.curve_to(x + b, y - h / 4, x + b, y + h / 4, x, y + h / 2)
    cr.set_source_rgba(*color, a); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    for yy in (y - h / 2 - 8, y + h / 2 + 8):
        rrect(cr, x - 16, yy - 8, 32, 16, 6); cr.set_source_rgba(0.6, 0.65, 0.75, a); cr.fill()

def face(cr, x, y, a=1.0, open_=0.0):
    cr.new_path()
    # simple profile head facing right
    cr.save(); cr.translate(x, y)
    cr.move_to(-60, -110); cr.curve_to(10, -140, 60, -80, 55, -30)
    cr.line_to(75, 0); cr.line_to(55, 10)
    cr.line_to(58, 20 + 14 * open_); cr.line_to(48, 30 + 14 * open_)
    cr.curve_to(55, 70, 20, 90, -20, 95); cr.line_to(-40, 140); cr.line_to(-90, 140)
    cr.curve_to(-110, 40, -120, -90, -60, -110); cr.close_path()
    cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.arc(25, -45, 7, 0, 6.283); cr.set_source_rgba(*NAVY, a); cr.fill()
    cr.restore()

def ear(cr, x, y, a=1.0, glow=0.0):
    cr.new_path()
    cr.save(); cr.translate(x, y)
    if glow: glow_circle(cr, 0, 0, 110, AMBER, 0.4 * glow)
    cr.move_to(20, 70); cr.curve_to(-50, 80, -60, -10, -40, -50); cr.curve_to(-20, -95, 50, -90, 55, -30)
    cr.curve_to(60, 10, 25, 20, 25, 45); cr.curve_to(25, 65, 30, 70, 20, 70)
    cr.set_source_rgba(*SOFT, a); cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.move_to(-5, 20); cr.curve_to(-25, -10, -5, -45, 20, -35)
    cr.set_line_width(9); cr.stroke(); cr.restore()

def label(cr, s, x, y, col, a, size=36):
    pill(cr, s, x, y, size, NAVY, col, a, pad=20)

# ---------------- scenes ----------------
def hook(cr, t, rel, dur):
    cr.new_path()
    s = back(prog(t, 0.0, 0.7))
    for i in range(3):
        ph = (t * 0.7 + i / 3) % 1
        cr.arc(540, 650, 160 + ph * 320, 0, 6.283); cr.set_source_rgba(*CYAN, 0.5 * (1 - ph)); cr.set_line_width(6); cr.stroke()
    glow_circle(cr, 540, 650, 300, CYAN, 0.25)
    candlestick(cr, 540, 600, 1.15 * s, ring=t)
    ts = back(prog(t, 0.6, 0.6))
    cr.save(); cr.translate(540, 1100); cr.scale(ts, ts)
    text(cr, "THE TELEPHONE", 0, 0, 132, WHITE, HEAD, spacing=4); cr.restore()
    text(cr, "How it was invented", 540, 1185, 52, AMBER, alpha=ease(prog(t, 1.1, 0.5)))

def call(cr, t, rel, dur):
    cr.new_path()
    # date pill
    da = ease(prog(t, 0.0, 0.5)) * (1 - ease(prog(t, rel[2][0] - 0.3, 0.4)) * 0.0)
    pill(cr, "MARCH 10, 1876  •  BOSTON", 540, 330 - 40 * (1 - da), 44, NAVY, AMBER, da)
    # rooms
    ra = ease(prog(t, 0.2, 0.6))
    for i, (x, name) in enumerate([(70, "BELL"), (580, "WATSON")]):
        rrect(cr, x, 470, 430, 520, 30); cr.set_source_rgba(1, 1, 1, 0.06 * ra); cr.fill_preserve()
        cr.set_source_rgba(*(CYAN if i == 0 else PINK), 0.8 * ra); cr.set_line_width(5); cr.stroke()
        text(cr, name, x + 215, 1050, 50, CYAN if i == 0 else PINK, HEAD, alpha=ra, spacing=3)
    candlestick(cr, 280, 700, 0.75, ra)
    # receiver in Watson's room
    rec_a = ra
    cr.save(); cr.translate(860, 730); cr.rotate(-0.4)
    rrect(cr, -28, -95, 56, 190, 24); cr.set_source_rgba(*DARK, rec_a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, rec_a); cr.set_line_width(6); cr.stroke(); cr.restore()
    ear(cr, 700, 690, ra, glow=ease(prog(t, rel[3][0], 0.4)) if len(rel) > 3 else 0)
    # wire
    q0 = rel[2][0]
    wa = ra
    cr.move_to(310, 960); cr.curve_to(420, 1010, 560, 1010, 640, 960); cr.line_to(860, 840)
    cr.set_source_rgba(0.6, 0.65, 0.75, wa); cr.set_line_width(6); cr.stroke()
    if t > q0:
        pts = [(310, 960), (475, 1003), (640, 960), (860, 840)]
        for k in range(5):
            ph = ((t - q0) * 0.8 + k / 5) % 1
            seg = ph * 3; i = int(seg); f = seg - i
            x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
            glow_circle(cr, x, y, 30, AMBER, 0.9)
        # speech bubble
        b = back(prog(t, q0, 0.4)) * (1 - prog(t, rel[3][1] + 0.5, 0.4))
        if b > 0:
            cr.save(); cr.translate(285, 520); cr.scale(b, b)
            rrect(cr, -190, -70, 380, 120, 40); cr.set_source_rgb(*WHITE); cr.fill()
            cr.move_to(-20, 48); cr.line_to(10, 95); cr.line_to(30, 48); cr.fill()
            text(cr, "Mr. Watson,", 0, -16, 40, NAVY); text(cr, "come here!", 0, 32, 40, NAVY)
            cr.restore()
        waves(cr, 790, 690, -1, t, AMBER, n=3, spacing=25, start=20, alpha=ease(prog(t, q0 + 0.4, 0.4)))
    if len(rel) > 4:
        st = back(prog(t, rel[4][0], 0.35))
        if st > 0:
            cr.save(); cr.translate(540, 1200); cr.rotate(-0.06); cr.scale(st, st)
            rrect(cr, -330, -62, 660, 124, 20); cr.set_source_rgb(*GREEN); cr.fill()
            text(cr, "FIRST PHONE CALL!", 0, 24, 68, NAVY, HEAD, spacing=2); cr.restore()

def how(cr, t, rel, dur):
    cr.new_path()
    def on(i): return ease(prog(t, rel[i][0] - 0.1, 0.4)) if i < len(rel) else 0
    def act(i): return 1.0 if i < len(rel) and rel[i][0] - 0.1 <= t else 0.0
    ts = back(prog(t, 0, 0.5))
    cr.save(); cr.translate(540, 340); cr.scale(ts, ts); text(cr, "HOW IT WORKS", 0, 0, 96, WHITE, HEAD, spacing=4); cr.restore()
    Y1, Y2 = 560, 940
    # step 1: face + sound waves
    a1 = on(1)
    face(cr, 140, Y1, a1, open_=abs(math.sin(t * 9)) * act(1))
    if a1: waves(cr, 200, Y1, 1, t, CYAN, n=4, spacing=40, start=40, alpha=a1)
    if a1: label(cr, "SOUND WAVES", 300, Y1 - 150, CYAN, a1)
    # step 2: diaphragm 1 + transmitter
    a2 = on(2)
    diaphragm(cr, 420, Y1, t, 28 * act(2), AMBER, a=a2)
    if a2:
        rrect(cr, 445, Y1 - 85, 130, 170, 22); cr.set_source_rgba(0.15, 0.18, 0.3, a2); cr.fill_preserve()
        cr.set_source_rgba(*AMBER, a2); cr.set_line_width(5); cr.stroke()
        label(cr, "DIAPHRAGM", 470, Y1 + 150, AMBER, a2)
    # step 3: current waveform
    a3 = on(3)
    if a3:
        glow_circle(cr, 510, Y1, 120, AMBER, 0.35 * a3 * (0.6 + 0.4 * math.sin(t * 10)))
        cr.move_to(620, Y1 - 110)
        for k in range(0, 300, 4):
            amp = 30 * math.sin(k * 0.12 - t * 12) * (0.6 + 0.4 * math.sin(k * 0.03))
            cr.line_to(620 + k, Y1 - 110 + amp)
        cr.set_source_rgba(*GREEN, a3); cr.set_line_width(6); cr.stroke()
        label(cr, "ELECTRIC CURRENT", 770, Y1 - 185, GREEN, a3)
    # step 4: wire with pulses
    a4 = max(on(4), 0.35 * a3)
    pts = [(575, Y1), (960, Y1), (960, Y2), (640, Y2)]
    if a4:
        cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]
        cr.set_source_rgba(0.6, 0.65, 0.75, a4); cr.set_line_width(8); cr.stroke()
        if act(4):
            L = [math.dist(pts[i], pts[i + 1]) for i in range(3)]; T = sum(L)
            for k in range(7):
                d = ((t - rel[4][0]) * 420 + k * T / 7) % T
                for i in range(3):
                    if d <= L[i]:
                        f = d / L[i]; x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f; break
                    d -= L[i]
                glow_circle(cr, x, y, 34, GREEN, 0.95)
            label(cr, "WIRE", 960, (Y1 + Y2) / 2, GREEN, on(4), size=40)
    # step 5: receiver diaphragm
    a5 = on(5)
    if a5:
        rrect(cr, 510, Y2 - 85, 130, 170, 22); cr.set_source_rgba(0.15, 0.18, 0.3, a5); cr.fill_preserve()
        cr.set_source_rgba(*PINK, a5); cr.set_line_width(5); cr.stroke()
        diaphragm(cr, 490, Y2, t, 28 * act(5), PINK, a=a5)
        label(cr, "2ND DIAPHRAGM", 560, Y2 + 150, PINK, a5)
    # step 6: sound to ear
    a6 = on(6)
    if a6:
        waves(cr, 470, Y2, -1, t, CYAN, n=4, spacing=38, start=30, alpha=a6)
        ear(cr, 170, Y2, a6, glow=a6)
        label(cr, "SOUND!", 190, Y2 - 150, CYAN, a6)

def doc(cr, x, y, a, col, name, check=0.0):
    cr.new_path()
    cr.save(); cr.translate(x, y)
    rrect(cr, -70, -90, 140, 180, 14); cr.set_source_rgba(1, 1, 1, a); cr.fill()
    for k in range(5):
        cr.rectangle(-45, -55 + k * 26, 90 if k % 2 == 0 else 60, 8); cr.set_source_rgba(0.6, 0.65, 0.75, a); cr.fill()
    text(cr, name, 0, 140, 46, col, HEAD, alpha=a, spacing=2)
    if check > 0:
        glow_circle(cr, 60, -80, 90, GREEN, 0.5 * check)
        cr.arc(60, -80, 48 * check, 0, 6.283); cr.set_source_rgb(*GREEN); cr.fill()
        cr.move_to(38, -80); cr.line_to(55, -62); cr.line_to(84, -100)
        cr.set_source_rgba(*NAVY, check); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()

def race(cr, t, rel, dur):
    cr.new_path()
    ts = back(prog(t, 0, 0.5))
    cr.save(); cr.translate(540, 350); cr.scale(ts, ts); text(cr, "THE PATENT RACE", 0, 0, 92, WHITE, HEAD, spacing=3); cr.restore()
    ca = ease(prog(t, rel[1][0], 0.5))
    pill(cr, "FEBRUARY 14, 1876", 540, 440, 42, NAVY, AMBER, ca)
    # building
    bx, by = 860, 760
    cr.move_to(bx - 150, by - 160); cr.line_to(bx, by - 250); cr.line_to(bx + 150, by - 160); cr.close_path()
    cr.set_source_rgb(*SOFT); cr.fill()
    for k in range(4):
        cr.rectangle(bx - 120 + k * 72, by - 150, 30, 260); cr.fill()
    cr.rectangle(bx - 150, by + 110, 300, 30); cr.fill()
    text(cr, "PATENT", bx, by + 200, 42, SOFT, HEAD, spacing=2); text(cr, "OFFICE", bx, by + 245, 42, SOFT, HEAD, spacing=2)
    # docs racing
    mv = ease_io(prog(t, rel[1][0], max(1.0, rel[1][1] - rel[1][0] - 0.5)))
    jig = math.sin(t * 14) * 6 * (0 < mv < 1)
    fade_gray = 1 - 0.65 * ease(prog(t, rel[2][0] + 0.3, 0.5))
    check = back(prog(t, rel[2][0], 0.5))
    doc(cr, 150 + 430 * mv, 640 + jig, 1, CYAN, "BELL", check)
    doc(cr, 150 + 410 * mv, 920 - jig, fade_gray, PINK, "GRAY")
    if check > 0:
        cr.save(); cr.translate(540, 1210); cr.rotate(-0.05); cr.scale(check, check)
        rrect(cr, -300, -60, 600, 120, 20); cr.set_source_rgb(*GREEN); cr.fill()
        text(cr, "PATENT: BELL", 0, 24, 66, NAVY, HEAD, spacing=2); cr.restore()

def today(cr, t, rel, dur):
    cr.new_path()
    cx, cy, R = 540, 700, 270
    s = back(prog(t, 0, 0.6))
    glow_circle(cr, cx, cy, R * 1.5 * s, CYAN, 0.3)
    cr.arc(cx, cy, R * s, 0, 6.283); cr.set_source_rgb(0.08, 0.25, 0.55); cr.fill()
    cr.save(); cr.arc(cx, cy, R * s, 0, 6.283); cr.clip()
    # land blobs drifting
    for k, (ox, oy, rr) in enumerate([(-80, -60, 110), (90, 70, 90), (-20, 150, 70), (150, -110, 60), (-170, 60, 55)]):
        x = cx + ((ox + t * 40 + 400) % 800 - 400) * s
        cr.arc(x, cy + oy * s, rr * s, 0, 6.283); cr.set_source_rgb(0.2, 0.65, 0.45); cr.fill()
    for k in range(-3, 4):
        cr.save(); cr.translate(cx, cy); cr.scale(abs(math.cos((k / 4 + t * 0.15) * math.pi)) + 0.01, 1)
        cr.arc(0, 0, R * s, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 1, 1, 0.12); cr.set_line_width(2); cr.stroke()
    cr.restore()
    # connection arcs
    import random as _r
    rnd = _r.Random(3)
    nodes = [(cx + rnd.uniform(-0.8, 0.8) * R, cy + rnd.uniform(-0.8, 0.8) * R) for _ in range(9)]
    for i in range(9):
        p = prog(t, 0.3 + i * 0.15, 0.6)
        if p <= 0: continue
        a, b = nodes[i], nodes[(i * 4 + 3) % 9]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 140
        cr.move_to(*a); cr.curve_to(mx, my, mx, my, *b)
        cr.set_source_rgba(*AMBER, 0.9 * ease(p)); cr.set_line_width(4); cr.stroke()
        glow_circle(cr, a[0], a[1], 22, AMBER, 1); glow_circle(cr, b[0], b[1], 22, AMBER, 1)
    # orbiting phones
    for k in range(6):
        ang = t * 0.8 + k * 1.047
        x, y = cx + math.cos(ang) * (R + 90), cy + math.sin(ang) * (R + 90) * 0.85
        rrect(cr, x - 24, y - 42, 48, 84, 10); cr.set_source_rgb(*SOFT); cr.fill()
        rrect(cr, x - 18, y - 33, 36, 60, 5); cr.set_source_rgb(*CYAN); cr.fill()
    a0 = back(prog(t, 0.4, 0.5))
    cr.save(); cr.translate(540, 1120); cr.scale(a0, a0); text(cr, "BILLIONS OF PHONES", 0, 0, 88, WHITE, HEAD, spacing=3); cr.restore()
    if len(rel) > 1:
        a1 = ease(prog(t, rel[1][0], 0.5))
        text(cr, "SOUND  >  ELECTRICITY  >  SOUND", 540, 1215, 46, AMBER, alpha=a1)

SCENES = dict(hook=hook, call=call, how=how, race=race, today=today)
SERIES = "HOW IT WAS INVENTED #1"
NEXT = "The Radio"
