"""Scienxo 16:9 long-video engine. Script lines carry visual blocks ("v");
each block's scene gets the start times of its lines so it can reveal step by step."""
import math, json, random, subprocess, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, ease_io, back, prog, rrect, text, glow_circle, pill, caption_groups, music,
                    CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo

W, H, FPS = 1920, 1080, 30
BRASS = (0.85, 0.62, 0.25); DARK = (0.12, 0.12, 0.16); GREY = (0.6, 0.65, 0.75)

def bg_surface(seed=11):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, 0.02, 0.04, 0.12); g.add_color_stop_rgb(0.6, 0.05, 0.07, 0.2); g.add_color_stop_rgb(1, 0.02, 0.03, 0.09)
    cr.set_source(g); cr.paint()
    glow_circle(cr, 300, 250, 800, (0.2, 0.15, 0.5), 0.3); glow_circle(cr, 1650, 850, 700, (0.05, 0.35, 0.45), 0.22)
    rnd = random.Random(seed)
    for _ in range(320):
        cr.new_path(); cr.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([1, 1, 1.4, 2, 2.5]), 0, 6.283)
        cr.set_source_rgba(1, 1, 1, rnd.uniform(0.12, 0.5)); cr.fill()
    return s

# ---------- shared drawings ----------
def candlestick(cr, x, y, s=1.0, a=1.0):
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.32); cr.arc(0, 330, 120, 0, 6.283); cr.restore()
    cr.set_source_rgba(*DARK, a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, a); cr.set_line_width(6); cr.stroke()
    rrect(cr, -18, -40, 36, 150, 14); cr.set_source_rgba(*DARK, a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, a); cr.stroke()
    cr.move_to(-20, -40); cr.line_to(-70, -130); cr.line_to(70, -130); cr.line_to(20, -40); cr.close_path(); cr.set_source_rgba(*BRASS, a); cr.fill()
    cr.save(); cr.scale(1, 0.3); cr.new_path(); cr.arc(0, -130 / 0.3, 70, 0, 6.283); cr.restore(); cr.set_source_rgba(0.3, 0.22, 0.1, a); cr.fill()
    cr.move_to(18, 0); cr.line_to(70, 0); cr.set_source_rgba(*BRASS, a); cr.set_line_width(8); cr.stroke()
    cr.save(); cr.translate(95, 40); cr.rotate(0.1); rrect(cr, -20, -70, 40, 140, 18)
    cr.set_source_rgba(*DARK, a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, a); cr.set_line_width(5); cr.stroke(); cr.restore()
    cr.move_to(95, 110); cr.curve_to(140, 200, 60, 260, 40, 300); cr.set_source_rgba(*GREY, a); cr.set_line_width(5); cr.stroke()
    cr.restore()

def waves(cr, x, y, d, t, color, n=4, spacing=38, start=30, alpha=1.0):
    for i in range(n):
        ph = (t * 1.4 + i / n) % 1.0; r = start + ph * spacing * n
        cr.new_path(); c0 = 0 if d > 0 else math.pi
        cr.arc(x, y, r, c0 - 0.6, c0 + 0.6)
        cr.set_source_rgba(*color, alpha * (1 - ph)); cr.set_line_width(7); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

def diaphragm(cr, x, y, t, amp, color, h=150, a=1.0):
    b = amp * math.sin(t * 28); cr.new_path()
    cr.move_to(x, y - h / 2); cr.curve_to(x + b, y - h / 4, x + b, y + h / 4, x, y + h / 2)
    cr.set_source_rgba(*color, a); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    for yy in (y - h / 2 - 8, y + h / 2 + 8):
        rrect(cr, x - 16, yy - 8, 32, 16, 6); cr.set_source_rgba(*GREY, a); cr.fill()

def face(cr, x, y, a=1.0, open_=0.0, s=1.0):
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-60, -110); cr.curve_to(10, -140, 60, -80, 55, -30); cr.line_to(75, 0); cr.line_to(55, 10)
    cr.line_to(58, 20 + 14 * open_); cr.line_to(48, 30 + 14 * open_)
    cr.curve_to(55, 70, 20, 90, -20, 95); cr.line_to(-40, 140); cr.line_to(-90, 140)
    cr.curve_to(-110, 40, -120, -90, -60, -110); cr.close_path(); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.new_path(); cr.arc(25, -45, 7, 0, 6.283); cr.set_source_rgba(*NAVY, a); cr.fill(); cr.restore()

def ear(cr, x, y, a=1.0, glow=0.0, s=1.0):
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(s, s)
    if glow: glow_circle(cr, 0, 0, 110, AMBER, 0.4 * glow)
    cr.new_path(); cr.move_to(20, 70); cr.curve_to(-50, 80, -60, -10, -40, -50); cr.curve_to(-20, -95, 50, -90, 55, -30)
    cr.curve_to(60, 10, 25, 20, 25, 45); cr.curve_to(25, 65, 30, 70, 20, 70)
    cr.set_source_rgba(*SOFT, a); cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.move_to(-5, 20); cr.curve_to(-25, -10, -5, -45, 20, -35); cr.set_line_width(9); cr.stroke(); cr.restore()

def bust(cr, x, y, r, a=1.0, col=CYAN):
    glow_circle(cr, x, y, r * 1.5, col, 0.25 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.1, 0.14, 0.3, a); cr.fill_preserve()
    cr.set_source_rgba(*col, a); cr.set_line_width(8); cr.stroke()
    cr.save(); cr.arc(x, y, r - 6, 0, 6.283); cr.clip()
    cr.new_path(); cr.arc(x, y - r * 0.18, r * 0.36, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(x, y + r * 0.75); cr.scale(1, 0.62); cr.arc(0, 0, r * 0.7, 0, 6.283); cr.restore(); cr.fill()
    cr.restore()

def title_block(cr, s, y, t, size=84, col=WHITE):
    a = back(prog(t, 0, 0.5)); cr.save(); cr.translate(W / 2, y); cr.scale(a, a); text(cr, s, 0, 0, size, col, HEAD, spacing=3); cr.restore()

def step_of(t, steps):
    k = 0
    for i, s0 in enumerate(steps):
        if t >= s0 - 0.1: k = i
    return k

def reveal(t, steps, i, d=0.45):
    if i < len(steps): return ease(prog(t, steps[i] - 0.1, d))
    return ease(prog(t, steps[-1] + 0.8 * (i - len(steps) + 1), d))

def banner(cr, s, x, y, col, t0, t, size=64, rot=-0.04):
    b = back(prog(t, t0, 0.4))
    if b <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(b, b)
    cr.select_font_face(HEAD); cr.set_font_size(size); w = cr.text_extents(s)[4] + 3 * len(s)
    rrect(cr, -w / 2 - 40, -size * 0.85, w + 80, size * 1.6, 22); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, size * 0.36, size, NAVY, HEAD, spacing=3); cr.restore()

def bubble(cr, x, y, lines, a, size=40):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(a, a)
    cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = max(cr.text_extents(l)[4] for l in lines) + 70; h = len(lines) * size * 1.25 + 40
    rrect(cr, -w / 2, -h / 2, w, h, 36); cr.set_source_rgb(*WHITE); cr.fill()
    cr.move_to(-30, h / 2 - 2); cr.line_to(-5, h / 2 + 45); cr.line_to(20, h / 2 - 2); cr.fill()
    for i, l in enumerate(lines): text(cr, l, 0, -h / 2 + 20 + size * (i + 0.95) * 1.2, size, NAVY)
    cr.restore()

# ---------- scenes ----------
def sc_title(cr, t, st, dur, v):
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1; cr.new_path(); cr.arc(500, 560, 170 + ph * 330, 0, 6.283)
        cr.set_source_rgba(*CYAN, 0.45 * (1 - ph)); cr.set_line_width(6); cr.stroke()
    glow_circle(cr, 500, 560, 320, AMBER, 0.25); candlestick(cr, 500, 520, 1.25 * back(prog(t, 0, 0.7)))
    a = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1260, 470); cr.scale(a, a)
    text(cr, v["t"], 0, 0, 100, WHITE, HEAD, spacing=3); cr.restore()
    a = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1260, 610); cr.scale(a, a)
    text(cr, v["t2"], 0, 0, 120, AMBER, HEAD, spacing=4); cr.restore()
    pill(cr, v["sub"].upper(), 1260, 700, 40, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))

def sc_chapter(cr, t, st, dur, v):
    a = ease(prog(t, 0, 0.4)); w = 900 * ease(prog(t, 0.2, 0.6))
    pill(cr, "CHAPTER " + v["n"], W / 2, 400, 44, NAVY, AMBER, a)
    title_block(cr, v["t"], 560, t - 0.2, 104)
    cr.new_path(); cr.rectangle(W / 2 - w / 2, 610, w, 6); cr.set_source_rgba(*CYAN, 0.9); cr.fill()

def sc_telegraph(cr, t, st, dur, v):
    k = step_of(t, st)
    pill(cr, v["year"], W / 2, 210, 50, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    A, B, y = 330, 1590, 520
    for x, name in ((A, v["a"]), (B, v["b"])):
        cr.new_path(); rrect(cr, x - 70, y - 150, 140, 150, 12); cr.set_source_rgb(0.15, 0.18, 0.3); cr.fill_preserve()
        cr.set_source_rgb(*SOFT); cr.set_line_width(4); cr.stroke()
        for j in range(3): cr.rectangle(x - 45 + j * 35, y - 120, 20, 30); cr.rectangle(x - 45 + j * 35, y - 70, 20, 30)
        cr.set_source_rgba(*AMBER, 0.8); cr.fill()
        text(cr, name, x, y + 70, 44, CYAN, HEAD, spacing=2)
    cr.new_path(); cr.move_to(A + 70, y - 60); cr.line_to(B - 70, y - 60); cr.set_source_rgb(*GREY); cr.set_line_width(5); cr.stroke()
    for px in range(int(A + 200), int(B - 100), 260):
        cr.new_path(); cr.move_to(px, y - 60); cr.line_to(px, y + 40); cr.set_source_rgba(0.5, 0.4, 0.3, 1); cr.set_line_width(10); cr.stroke()
    pattern = [1, 0, 1, 0, 1, 0, 0, 3, 0, 3, 0, 3, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0]
    unit = 34; L = len(pattern) * unit; off = (t * 260) % (L)
    x0 = A + 70
    for rep in range(-1, 6):
        xs = x0 + rep * L + off - L
        for j, p in enumerate(pattern):
            if p == 0: continue
            px = xs + j * unit; w = 22 if p == 1 else 22 + 2 * unit
            if x0 < px < B - 70 - w:
                rrect(cr, px, y - 72, w, 24, 12); cr.set_source_rgb(*AMBER); cr.fill()
    if k >= 2:
        a = ease(prog(t, st[2], 0.4)); on = (t * 2) % 1 < 0.5
        pill(cr, "CURRENT  ON" if on else "CURRENT  OFF", W / 2, 720, 42, NAVY, GREEN if on else PINK, a)
    if k >= 3:
        a = ease(prog(t, st[3], 0.4))
        text(cr, "S  =  • • •      O  =  — — —      S  =  • • •", W / 2, 830, 52, WHITE, alpha=a)

def sc_facts(cr, t, st, dur, v):
    title_block(cr, v["head"], 230, t, 84, AMBER)
    items = v["items"]; n = len(items); y0 = 330; gap = min(125, 520 / max(1, n))
    if len(st) == n + 1: st = st[1:]
    cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(46)
    cw = max(1000, max(cr.text_extents(s)[4] for s in items) + 170)
    for i, s in enumerate(items):
        a = reveal(t, st, i)
        if a <= 0: continue
        y = y0 + i * gap; x = W / 2 - cw / 2 + 60 * (1 - a)
        cr.new_path(); rrect(cr, x, y, cw, gap - 22, 26); cr.set_source_rgba(1, 1, 1, 0.08 * a); cr.fill_preserve()
        cr.set_source_rgba(*CYAN, 0.6 * a); cr.set_line_width(3); cr.stroke()
        cr.new_path(); cr.arc(x + 58, y + (gap - 22) / 2, 30, 0, 6.283); cr.set_source_rgba(*CYAN, a); cr.fill()
        text(cr, str(i + 1), x + 58, y + (gap - 22) / 2 + 14, 40, NAVY, HEAD, alpha=a)
        text(cr, s, x + 115, y + (gap - 22) / 2 + 16, 46, WHITE, align="l", alpha=a)

def sc_harmonic(cr, t, st, dur, v):
    title_block(cr, "HARMONIC TELEGRAPH", 210, t, 84, AMBER)
    x0, x1 = 330, 1650
    cols = [CYAN, AMBER, PINK]; freqs = [0.018, 0.034, 0.055]
    cr.new_path(); cr.move_to(x0, 560); cr.line_to(x1, 560); cr.set_source_rgba(*GREY, 0.6); cr.set_line_width(4); cr.stroke()
    for i, (c, f) in enumerate(zip(cols, freqs)):
        a = ease(prog(t, 0.3 + i * 0.6, 0.5))
        if a <= 0: continue
        cr.new_path()
        for x in range(x0, x1, 4):
            yy = 560 + (i - 1) * 8 + 55 * math.sin((x - t * 300) * f)
            (cr.move_to if x == x0 else cr.line_to)(x, yy)
        cr.set_source_rgba(*c, a * 0.9); cr.set_line_width(5); cr.stroke()
        pill(cr, f"MESSAGE {i + 1}", 200, 420 + i * 140, 30, NAVY, c, a, pad=16)
    a = ease(prog(t, 2.2, 0.5))
    text(cr, "Several messages, one wire", W / 2, 800, 54, WHITE, alpha=a)
    if len(st) > 1: banner(cr, "WHO WILL CRACK IT FIRST?", W / 2, 900, AMBER, st[1] + 0.5, t, 54, rot=0)

def sc_person(cr, t, st, dur, v):
    bust(cr, 480, 540, 230 * back(prog(t, 0, 0.6)), 1.0)
    a = ease(prog(t, 0.3, 0.5)); cr.save(); cr.translate(-40 * (1 - a), 0)
    text(cr, v["name"], 820, 330, 76, WHITE, HEAD, align="l", alpha=a, spacing=2); cr.restore()
    cr.new_path(); cr.rectangle(820, 360, 760 * ease(prog(t, 0.5, 0.6)), 6); cr.set_source_rgb(*AMBER); cr.fill()
    for i, s in enumerate(v["items"]):
        b = reveal(t, st, i)
        if b <= 0: continue
        y = 450 + i * 95
        cr.new_path(); cr.arc(840, y - 15, 12, 0, 6.283); cr.set_source_rgba(*CYAN, b); cr.fill()
        text(cr, s, 875, y, 46, SOFT, align="l", alpha=b)

def sc_bigdate(cr, t, st, dur, v):
    glow_circle(cr, W / 2, 520, 500, AMBER, 0.2)
    a = back(prog(t, 0, 0.6)); cr.save(); cr.translate(W / 2, 580); cr.scale(a, a)
    text(cr, v["d"], 0, 0, 180, WHITE, HEAD, spacing=6); cr.restore()
    pill(cr, v["label"].upper(), W / 2, 700, 46, NAVY, PINK, ease(prog(t, 0.8, 0.5)))

def sc_reed(cr, t, st, dur, v):
    title_block(cr, "THE STUCK REED", 200, t, 84, AMBER)
    k = step_of(t, st); y = 560
    # left: electromagnet + reed
    for x0, lab, col in ((380, "WATSON'S ROOM", CYAN), (1540, "BELL'S ROOM", PINK)):
        cr.new_path(); rrect(cr, x0 - 230, 300, 460, 500, 30); cr.set_source_rgba(1, 1, 1, 0.05); cr.fill_preserve()
        cr.set_source_rgba(*col, 0.7); cr.set_line_width(4); cr.stroke(); text(cr, lab, x0, 770, 36, col, HEAD, spacing=2)
    for x0 in (380, 1540):
        cr.new_path(); rrect(cr, x0 - 60, y + 20, 120, 110, 12); cr.set_source_rgb(0.5, 0.3, 0.15); cr.fill()
        for j in range(6):
            cr.new_path(); cr.move_to(x0 - 60, y + 30 + j * 17); cr.line_to(x0 + 60, y + 30 + j * 17)
            cr.set_source_rgb(*BRASS); cr.set_line_width(5); cr.stroke()
    pl = st[1] if len(st) > 1 else 1e9
    amp = 0 if t < pl else 40 * math.exp(-(t - pl) * 0.8) + 6
    for x0, ph in ((380, 0), (1540, 0.3)):
        b = amp * math.sin((t - pl) * 40 + ph) if t > pl else 0
        cr.new_path(); cr.move_to(x0 - 120, y - 10); cr.curve_to(x0 - 40, y - 10 + b * 0.3, x0 + 40, y - 10 + b * 0.8, x0 + 130, y - 10 + b)
        cr.set_source_rgb(*SOFT); cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.new_path(); cr.move_to(440, y + 130); cr.curve_to(800, 900, 1100, 900, 1480, y + 130)
    cr.set_source_rgba(*GREY, 0.9); cr.set_line_width(5); cr.stroke()
    if t > pl:
        for j in range(6):
            ph = ((t - pl) * 0.6 + j / 6) % 1
            bx = (1 - ph) ** 3 * 440 + 3 * (1 - ph) ** 2 * ph * 800 + 3 * (1 - ph) * ph ** 2 * 1100 + ph ** 3 * 1480
            byy = (1 - ph) ** 3 * (y + 130) + 3 * (1 - ph) ** 2 * ph * 900 + 3 * (1 - ph) * ph ** 2 * 900 + ph ** 3 * (y + 130)
            glow_circle(cr, bx, byy, 26, AMBER, 0.9)
        cr.save(); cr.translate(380, 380); a = ease(prog(t, pl, 0.3))
        text(cr, "PLUCK!", 0, 0, 56, AMBER, HEAD, alpha=a, spacing=2); cr.restore()
    if k >= 2:
        waves(cr, 1640, y - 10, 1, t, AMBER, n=3, spacing=26, start=30)
        banner(cr, "TWANG!", 1540, 400, AMBER, st[2], t, 64)
    if k >= 3:
        text(cr, "A wire can carry every detail of a sound", W / 2, 880, 48, WHITE, alpha=ease(prog(t, st[3], 0.5)))

def doc(cr, x, y, a, col, name, sub, check=0.0, s=1.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -110, -140, 220, 280, 18); cr.set_source_rgba(1, 1, 1, a); cr.fill()
    for k in range(7):
        cr.rectangle(-75, -95 + k * 32, 150 if k % 2 == 0 else 100, 10); cr.set_source_rgba(*GREY, a); cr.fill()
    text(cr, name, 0, 215, 64, col, HEAD, alpha=a, spacing=3); text(cr, sub, 0, 275, 36, SOFT, alpha=a)
    if check > 0:
        glow_circle(cr, 100, -130, 120, GREEN, 0.5 * check)
        cr.new_path(); cr.arc(100, -130, 62 * check, 0, 6.283); cr.set_source_rgb(*GREEN); cr.fill()
        cr.move_to(72, -130); cr.line_to(94, -106); cr.line_to(132, -156)
        cr.set_source_rgba(*NAVY, check); cr.set_line_width(13); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()

def sc_versus(cr, t, st, dur, v):
    pill(cr, v["date"], W / 2, 190, 48, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    win = st[3] if len(st) > 3 else 1e9
    chk = back(prog(t, win, 0.5))
    doc(cr, 620, 480, ease(prog(t, 0.2, 0.5)), CYAN, v["a"], v["al"], chk)
    doc(cr, 1300, 480, reveal(t, st, 1), PINK, v["b"], v["bl"], 0, 1 - 0.08 * chk)
    a = reveal(t, st, 1)
    if a > 0 and chk <= 0: text(cr, "VS", W / 2 - 0, 500, 110, AMBER, HEAD, alpha=a)
    if len(st) > 2 and step_of(t, st) == 2:
        pill(cr, "LIQUID TRANSMITTER IDEA", 1300, 870, 34, NAVY, PINK, ease(prog(t, st[2], 0.4)))
    banner(cr, "U.S. PATENT No. 174,465", W / 2, 900, GREEN, win, t, 58, rot=0)

def sc_call(cr, t, st, dur, v):
    fin = st[4] if len(st) > 4 else 1e9
    pill(cr, "MARCH 10, 1876", W / 2, 180, 46, NAVY, AMBER, ease(prog(t, 0, 0.4)) * (1 - ease(prog(t, fin - 0.3, 0.3))))
    ra = ease(prog(t, 0.2, 0.6))
    for x, name, col in ((260, "BELL", CYAN), (1060, "WATSON", PINK)):
        cr.new_path(); rrect(cr, x, 260, 600, 560, 30); cr.set_source_rgba(1, 1, 1, 0.06 * ra); cr.fill_preserve()
        cr.set_source_rgba(*col, 0.8 * ra); cr.set_line_width(5); cr.stroke()
        text(cr, name, x + 300, 880, 52, col, HEAD, alpha=ra, spacing=3)
    candlestick(cr, 560, 500, 0.9, ra)
    cr.save(); cr.translate(1450, 560); cr.rotate(-0.4); cr.new_path(); rrect(cr, -30, -100, 60, 200, 26)
    cr.set_source_rgba(*DARK, ra); cr.fill_preserve(); cr.set_source_rgba(*BRASS, ra); cr.set_line_width(6); cr.stroke(); cr.restore()
    q = st[2] if len(st) > 2 else 1e9
    ear(cr, 1250, 520, ra, glow=ease(prog(t, q + 0.5, 0.4)) * (1 if t < (st[3] + 1 if len(st) > 3 else 1e9) else 0.4))
    cr.new_path(); cr.move_to(600, 800); cr.curve_to(800, 860, 1000, 860, 1150, 800); cr.line_to(1450, 680)
    cr.set_source_rgba(*GREY, ra); cr.set_line_width(6); cr.stroke()
    if len(st) > 1 and t > st[1]:
        face_a = ease(prog(t, st[1], 0.4)); face(cr, 380, 470, face_a, abs(math.sin(t * 9)) * (st[1] < t < (st[3] if len(st) > 3 else 1e9)), 0.8)
    if t > q:
        pts = [(600, 800), (875, 845), (1150, 800), (1450, 680)]
        for j in range(5):
            ph = ((t - q) * 0.8 + j / 5) % 1; seg = ph * 3; i = int(seg); f = seg - i
            glow_circle(cr, pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f, 30, AMBER, 0.9)
        bubble(cr, 560, 300, ["Mr. Watson, come here.", "I want to see you."], back(prog(t, q, 0.4)) * (1 - prog(t, (st[4] if len(st) > 4 else 1e9), 0.4)), 38)
        waves(cr, 1340, 520, -1, t, AMBER, n=3, spacing=25, start=20, alpha=ease(prog(t, q + 0.4, 0.4)))
    if len(st) > 4: banner(cr, "THE FIRST CLEAR SENTENCE BY TELEPHONE", W / 2, 180, GREEN, st[4], t, 50, rot=0)

def sc_diagram(cr, t, st, dur, v):
    title_block(cr, "HOW A TELEPHONE WORKS", 170, t, 76, AMBER)
    def on(i): return reveal(t, st, i)
    def act(i): return 1.0 if i < len(st) and t >= st[i] - 0.1 else 0.0
    Y = 540
    a = on(0)
    if a:
        face(cr, 170, Y, a, abs(math.sin(t * 9)) * act(0) * (t < (st[1] if len(st) > 1 else 1e9)), 1.0)
        waves(cr, 240, Y, 1, t, CYAN, n=4, spacing=36, start=40, alpha=a); pill(cr, "SOUND WAVES", 330, Y - 170, 32, NAVY, CYAN, a, pad=18)
    a = on(1)
    if a:
        diaphragm(cr, 450, Y, t, 26 * act(1), AMBER, a=a)
        cr.new_path(); rrect(cr, 475, Y - 85, 130, 170, 22); cr.set_source_rgba(0.15, 0.18, 0.3, a); cr.fill_preserve()
        cr.set_source_rgba(*AMBER, a); cr.set_line_width(5); cr.stroke(); pill(cr, "DIAPHRAGM", 500, Y + 160, 32, NAVY, AMBER, a, pad=18)
        text(cr, "TRANSMITTER", 540, Y - 110, 30, AMBER, HEAD, alpha=a, spacing=2)
    a = on(2)
    if a:
        glow_circle(cr, 540, Y, 120, AMBER, 0.3 * a * (0.6 + 0.4 * math.sin(t * 10)))
        cr.new_path()
        for k in range(0, 420, 4):
            amp = 34 * math.sin(k * 0.1 - t * 12) * (0.6 + 0.4 * math.sin(k * 0.025))
            (cr.move_to if k == 0 else cr.line_to)(700 + k, Y - 150 + amp)
        cr.set_source_rgba(*GREEN, a); cr.set_line_width(6); cr.stroke(); pill(cr, "CHANGING CURRENT", 910, Y - 250, 32, NAVY, GREEN, a, pad=18)
    a = max(on(3), 0.35 * on(2))
    if a:
        cr.new_path(); cr.move_to(605, Y); cr.line_to(1300, Y); cr.set_source_rgba(*GREY, a); cr.set_line_width(8); cr.stroke()
        if act(3):
            for j in range(7):
                x = 605 + ((t - st[3]) * 420 + j * 100) % 695; glow_circle(cr, x, Y, 32, GREEN, 0.95)
            pill(cr, "WIRE", 950, Y + 80, 32, NAVY, GREEN, on(3), pad=18)
    a = on(4)
    if a:
        cr.new_path(); rrect(cr, 1300, Y - 85, 150, 170, 22); cr.set_source_rgba(0.15, 0.18, 0.3, a); cr.fill_preserve()
        cr.set_source_rgba(*PINK, a); cr.set_line_width(5); cr.stroke()
        cr.new_path(); rrect(cr, 1330, Y - 45, 60, 90, 10); cr.set_source_rgba(0.5, 0.3, 0.15, a); cr.fill()
        for j in range(5):
            cr.new_path(); cr.move_to(1330, Y - 36 + j * 18); cr.line_to(1390, Y - 36 + j * 18); cr.set_source_rgba(*BRASS, a); cr.set_line_width(4); cr.stroke()
        diaphragm(cr, 1475, Y, t, 26 * act(4), PINK, a=a)
        pill(cr, "ELECTROMAGNET", 1360, Y + 160, 32, NAVY, PINK, a, pad=18); text(cr, "RECEIVER", 1390, Y - 110, 30, PINK, HEAD, alpha=a, spacing=2)
    a = on(5)
    if a:
        waves(cr, 1500, Y, 1, t, CYAN, n=4, spacing=34, start=30, alpha=a); ear(cr, 1760, Y, a, glow=a)
        pill(cr, "YOUR VOICE!", 1700, Y - 170, 32, NAVY, CYAN, a, pad=18)

def sc_timeline(cr, t, st, dur, v):
    title_block(cr, v.get("head", "THE TELEPHONE TAKES OFF"), 200, t, 80, AMBER)
    items = v["items"]; n = len(items); x0, x1, y = 230, 1690, 560
    k = step_of(t, st)
    prog_x = x0 + (x1 - x0) * ease(prog(t, 0, 0.8))
    cr.new_path(); cr.move_to(x0, y); cr.line_to(prog_x, y); cr.set_source_rgba(*GREY, 0.8); cr.set_line_width(6); cr.stroke()
    for i, (yr, lab) in enumerate(items):
        x = x0 + (x1 - x0) * i / (n - 1); a = reveal(t, st, i)
        if a <= 0: continue
        active = i == k
        if active: glow_circle(cr, x, y, 80, AMBER, 0.6)
        cr.new_path(); cr.arc(x, y, 22 * back(prog(t, st[i] if i < len(st) else 0, 0.4)), 0, 6.283); cr.set_source_rgb(*(AMBER if active else CYAN)); cr.fill()
        text(cr, yr, x, y - 60, 64 if active else 52, WHITE if active else SOFT, HEAD, alpha=a, spacing=2)
        words = lab.split(); l1 = " ".join(words[:2]); l2 = " ".join(words[2:])
        text(cr, l1, x, y + 85, 36, WHITE if active else SOFT, alpha=a); text(cr, l2, x, y + 130, 36, WHITE if active else SOFT, alpha=a)

def sc_exchange(cr, t, st, dur, v):
    title_block(cr, "THE SWITCHBOARD", 200, t, 84, AMBER)
    bx, by = 760, 300
    cr.new_path(); rrect(cr, bx, by, 900, 500, 24); cr.set_source_rgb(0.35, 0.22, 0.12); cr.fill()
    rnd = random.Random(5)
    for r in range(5):
        for c in range(10):
            x, y = bx + 80 + c * 82, by + 65 + r * 88
            lit = rnd.random() < 0.25 and (int(t * 2 + r + c) % 3 == 0)
            if lit: glow_circle(cr, x, y - 30, 22, AMBER, 0.9)
            cr.new_path(); cr.arc(x, y, 14, 0, 6.283); cr.set_source_rgb(0.08, 0.08, 0.1); cr.fill()
            cr.new_path(); cr.arc(x, y, 14, 0, 6.283); cr.set_source_rgb(*BRASS); cr.set_line_width(3); cr.stroke()
    # operator
    bust(cr, 420, 580, 170, 1.0, PINK)
    text(cr, "OPERATOR", 420, 820, 44, PINK, HEAD, spacing=3)
    if len(st) > 1:
        p = ease_io(prog(t, st[1] + 0.5, 1.6)); tx, ty = bx + 80 + 6 * 82, by + 65 + 2 * 88
        sx, sy = bx + 120, by + 540
        px, py = sx + (tx - sx) * p, sy + (ty - sy) * p
        cr.new_path(); cr.move_to(sx, sy + 40); cr.curve_to(sx, sy - 100, px - 80, py + 200, px, py + 30)
        cr.set_source_rgb(0.9, 0.2, 0.25); cr.set_line_width(8); cr.stroke()
        cr.new_path(); rrect(cr, px - 10, py, 20, 50, 6); cr.set_source_rgb(*SOFT); cr.fill()
        if p >= 1: banner(cr, "CONNECTED!", 1210, 870, GREEN, st[1] + 2.1, t, 54, rot=0)

def sc_route(cr, t, st, dur, v):
    pill(cr, v["year"], W / 2, 180, 50, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    A, B = (300, 600), (1620, 600)
    a = ease(prog(t, 0.2, 0.5))
    for (x, y), name, col in ((A, v["a"], CYAN), (B, v["b"], PINK)):
        glow_circle(cr, x, y, 70, col, a); cr.new_path(); cr.arc(x, y, 22, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
        text(cr, name, x, y + 90, 48, col, HEAD, alpha=a, spacing=2)
    cr.new_path(); cr.move_to(*A); cr.curve_to(700, 260, 1220, 260, *B); cr.set_source_rgba(*GREY, a); cr.set_line_width(6); cr.stroke()
    text(cr, "about 3,400 miles (5,500 km) of wire", W / 2, 800, 40, SOFT, alpha=a)
    for j in range(6):
        ph = (t * 0.35 + j / 6) % 1
        x = (1 - ph) ** 3 * A[0] + 3 * (1 - ph) ** 2 * ph * 700 + 3 * (1 - ph) * ph ** 2 * 1220 + ph ** 3 * B[0]
        y = (1 - ph) ** 3 * A[1] + 3 * (1 - ph) ** 2 * ph * 260 + 3 * (1 - ph) * ph ** 2 * 260 + ph ** 3 * B[1]
        glow_circle(cr, x, y, 24, AMBER, a)
    if len(st) > 1: bubble(cr, 420, 400, ["Mr. Watson, come here,", "I want you."], back(prog(t, st[1], 0.4)), 36)
    if len(st) > 2: bubble(cr, 1500, 400, ["That will take", "me a week!"], back(prog(t, st[2], 0.4)), 36)

def phone_icon(cr, kind, x, y, a):
    cr.save(); cr.translate(x, y)
    if kind == 0: candlestick(cr, 0, -40, 0.55, a)
    elif kind == 1:
        cr.new_path(); rrect(cr, -90, -20, 180, 110, 26); cr.set_source_rgba(0.1, 0.1, 0.12, a); cr.fill()
        cr.new_path(); cr.arc(0, 35, 42, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
        for j in range(10):
            ang = -1.2 + j * 0.42; cr.new_path(); cr.arc(30 * math.cos(ang), 35 + 30 * math.sin(ang), 6, 0, 6.283); cr.set_source_rgba(0.1, 0.1, 0.12, a); cr.fill()
        cr.new_path(); rrect(cr, -110, -60, 220, 40, 20); cr.set_source_rgba(0.1, 0.1, 0.12, a); cr.fill()
    elif kind == 2:
        cr.new_path(); rrect(cr, -90, -20, 180, 110, 18); cr.set_source_rgba(0.85, 0.85, 0.8, a); cr.fill()
        for r in range(4):
            for c in range(3):
                cr.new_path(); rrect(cr, -36 + c * 26, -5 + r * 22, 20, 16, 4); cr.set_source_rgba(0.3, 0.3, 0.35, a); cr.fill()
        cr.new_path(); rrect(cr, -110, -60, 220, 40, 20); cr.set_source_rgba(0.85, 0.85, 0.8, a); cr.fill()
    elif kind == 3:
        cr.new_path(); rrect(cr, -38, -100, 76, 210, 14); cr.set_source_rgba(0.75, 0.75, 0.78, a); cr.fill()
        cr.new_path(); rrect(cr, -6, -160, 12, 70, 5); cr.fill()
        cr.new_path(); rrect(cr, -26, -80, 52, 30, 4); cr.set_source_rgba(0.3, 0.8, 0.5, a); cr.fill()
        for r in range(4):
            for c in range(3):
                cr.new_path(); rrect(cr, -26 + c * 19, -35 + r * 26, 14, 16, 3); cr.set_source_rgba(0.3, 0.3, 0.35, a); cr.fill()
    else:
        cr.new_path(); rrect(cr, -55, -110, 110, 220, 20); cr.set_source_rgba(*SOFT, a); cr.fill()
        cr.new_path(); rrect(cr, -46, -96, 92, 192, 12); g = cairo.LinearGradient(0, -96, 0, 96)
        g.add_color_stop_rgba(0, *CYAN, a); g.add_color_stop_rgba(1, *PINK, a); cr.set_source(g); cr.fill()
    cr.restore()

def sc_evolution(cr, t, st, dur, v):
    title_block(cr, "THE PHONE KEEPS CHANGING", 200, t, 80, AMBER)
    labels = [("1876", "Candlestick"), ("1920s", "Rotary dial"), ("1960s", "Push-button"), ("1973", "First mobile"), ("TODAY", "Smartphone")]
    when = [0.2, st[1] if len(st) > 1 else 2, st[2] if len(st) > 2 else 4, st[3] if len(st) > 3 else 6, st[4] if len(st) > 4 else 8]
    for i, (yr, lab) in enumerate(labels):
        x = 260 + i * 350; a = ease(prog(t, when[i], 0.5))
        if a <= 0: continue
        b = back(prog(t, when[i], 0.5))
        cr.save(); cr.translate(x, 560); cr.scale(b, b); phone_icon(cr, i, 0, 0, a); cr.restore()
        text(cr, yr, x, 780, 56, AMBER, HEAD, alpha=a, spacing=2); text(cr, lab, x, 835, 38, SOFT, alpha=a)
        if i > 0:
            cr.new_path(); cr.move_to(x - 230, 560); cr.line_to(x - 130, 560); cr.set_source_rgba(*CYAN, a); cr.set_line_width(5); cr.stroke()
            cr.move_to(x - 145, 548); cr.line_to(x - 128, 560); cr.line_to(x - 145, 572); cr.stroke()

def sc_count(cr, t, st, dur, v):
    cx, cy, R = W / 2, 400, 190; s = back(prog(t, 0, 0.6))
    glow_circle(cr, cx, cy, R * 1.6 * s, CYAN, 0.3)
    cr.new_path(); cr.arc(cx, cy, R * s, 0, 6.283); cr.set_source_rgb(0.08, 0.25, 0.55); cr.fill()
    cr.save(); cr.new_path(); cr.arc(cx, cy, R * s, 0, 6.283); cr.clip()
    for (ox, oy, rr) in [(-80, -60, 100), (90, 70, 80), (-20, 140, 60), (150, -100, 55), (-170, 60, 50)]:
        x = cx + ((ox + t * 40 + 400) % 800 - 400) * s
        cr.new_path(); cr.arc(x, cy + oy * s, rr * s, 0, 6.283); cr.set_source_rgb(0.2, 0.65, 0.45); cr.fill()
    cr.restore()
    for k in range(8):
        ang = t * 0.7 + k * 0.785; x, y = cx + math.cos(ang) * (R + 110), cy + math.sin(ang) * (R + 60) * 0.8
        cr.new_path(); rrect(cr, x - 20, y - 36, 40, 72, 8); cr.set_source_rgb(*SOFT); cr.fill()
        cr.new_path(); rrect(cr, x - 15, y - 28, 30, 52, 4); cr.set_source_rgb(*CYAN); cr.fill()
    a = back(prog(t, 0.4, 0.5)); cr.save(); cr.translate(W / 2, 740); cr.scale(a, a)
    text(cr, v["n"], 0, 0, 110, AMBER, HEAD, spacing=6); cr.restore()
    text(cr, v["label"], W / 2, 800, 44, WHITE, alpha=ease(prog(t, 0.8, 0.4)))
    if len(st) > 1: pill(cr, "SOUND  →  ELECTRICITY  →  SOUND", W / 2, 875, 40, NAVY, CYAN, ease(prog(t, st[1], 0.4)))

def sc_end(cr, t, st, dur, v):
    cx, cy = 560, 540; a = ease(prog(t, 0, 0.5))
    glow_circle(cr, cx, cy, 330, CYAN, 0.25 * a)
    cr.save(); cr.translate(cx, cy); cr.set_line_width(10)
    for k in range(3):
        cr.save(); cr.rotate(k * math.pi / 3 + t * 0.9); cr.scale(1, 0.36); cr.new_path()
        cr.arc(0, 0, 230 * back(prog(t, 0, 0.6)), 0, 6.283); cr.restore(); cr.set_source_rgba(*CYAN, a); cr.stroke()
        ang = t * 2.2 + k * 2.1; cr.save(); cr.rotate(k * math.pi / 3 + t * 0.9)
        glow_circle(cr, 230 * math.cos(ang), 230 * 0.36 * math.sin(ang), 28, PINK, a); cr.restore()
    glow_circle(cr, 0, 0, 80, AMBER, a); cr.new_path(); cr.arc(0, 0, 38, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill(); cr.restore()
    s = back(prog(t, 0.3, 0.6)); cr.save(); cr.translate(1300, 420); cr.scale(s, s); text(cr, "SCIENXO", 0, 0, 150, WHITE, HEAD, spacing=6); cr.restore()
    text(cr, "A new science video every day", 1300, 500, 44, SOFT, alpha=ease(prog(t, 0.6, 0.5)))
    pulse = 1 + 0.05 * math.sin(t * 6)
    for i, (lab, col) in enumerate([("FOLLOW", PINK), ("SHARE", CYAN)]):
        b = back(prog(t, 0.9 + i * 0.25, 0.5)); x = 1110 + 380 * i
        cr.save(); cr.translate(x, 640); cr.scale(b * pulse, b * pulse)
        cr.new_path(); rrect(cr, -160, -55, 320, 110, 55); cr.set_source_rgb(*col); cr.fill()
        text(cr, lab, 0, 22, 60, NAVY, HEAD, spacing=2); cr.restore()
    if v.get("next"): text(cr, "TOMORROW:  " + v["next"], 1300, 780, 50, AMBER, alpha=ease(prog(t, 1.6, 0.5)))

SCENES = dict(title=sc_title, chapter=sc_chapter, telegraph=sc_telegraph, facts=sc_facts, harmonic=sc_harmonic, person=sc_person,
              bigdate=sc_bigdate, reed=sc_reed, versus=sc_versus, call=sc_call, diagram=sc_diagram, timeline=sc_timeline,
              exchange=sc_exchange, route=sc_route, evolution=sc_evolution, count=sc_count, end=sc_end)

# ---------- chrome ----------
def header(cr, t, chapter):
    cr.new_path(); cx, cy = 80, 70; cr.save(); cr.translate(cx, cy); cr.set_line_width(3.5)
    for k in range(3):
        cr.save(); cr.rotate(k * math.pi / 3 + t * 0.6); cr.scale(1, 0.38); cr.new_path(); cr.arc(0, 0, 32, 0, 6.283); cr.restore()
        cr.set_source_rgba(*CYAN, 0.9); cr.stroke()
    cr.new_path(); cr.arc(0, 0, 7, 0, 6.283); cr.set_source_rgb(*AMBER); cr.fill(); cr.restore()
    text(cr, "SCIENXO", 128, 88, 46, WHITE, HEAD, align="l", spacing=3)
    if chapter:
        cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(26)
        w = cr.text_extents(chapter)[4]; pill(cr, chapter, W - 60 - w / 2 - 20, 72, 26, NAVY, AMBER, 0.95, pad=20)

def caption(cr, t, groups, y=1000, size=50):
    for g in groups:
        if g["start"] - 0.05 <= t < g["end"]:
            cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
            sp = cr.text_extents(" ")[4]; ws = [cr.text_extents(w[0])[4] for w in g["words"]]; tw = sum(ws) + sp * (len(ws) - 1)
            sc = min(1.0, 1700 / tw); cr.save(); cr.translate(W / 2, y); cr.scale(sc, sc)
            cr.new_path(); rrect(cr, -tw / 2 - 30, -size * 0.95, tw + 60, size * 1.42, 24); cr.set_source_rgba(0.02, 0.03, 0.1, 0.8); cr.fill()
            x = -tw / 2
            for (w, a, b), ww in zip(g["words"], ws):
                cr.move_to(x, size * 0.3); cr.text_path(w); cr.set_source_rgba(0, 0, 0, 0.9); cr.set_line_width(6); cr.stroke()
                cr.move_to(x, size * 0.3); cr.set_source_rgb(*(AMBER if a <= t < b + 0.05 else WHITE)); cr.show_text(w); cr.new_path()
                x += ww + sp
            cr.restore(); return

def blocks_of(lines, D):
    blocks = []
    for ln in lines:
        if ln.get("v") or not blocks: blocks.append(dict(v=ln.get("v") or {"type": "title"}, lines=[ln]))
        else: blocks[-1]["lines"].append(ln)
    for i, b in enumerate(blocks):
        b["a"] = 0 if i == 0 else b["lines"][0]["start"] - 0.2
        b["b"] = D if i + 1 == len(blocks) else blocks[i + 1]["lines"][0]["start"] - 0.2
    chap = ""
    for b in blocks:
        if b["v"]["type"] == "chapter": chap = b["v"]["t"]
        b["chapter"] = chap
    return blocks

def draw(cr, t, blocks, groups, bg, D):
    cr.set_source_surface(bg, 0, 0); cr.paint()
    for b in blocks:
        if b["a"] <= t < b["b"]:
            lt = t - b["a"]; st = [ln["start"] - b["a"] for ln in b["lines"]]
            cr.save(); SCENES[b["v"]["type"]](cr, lt, st, b["b"] - b["a"], b["v"]); cr.restore(); cr.new_path()
            fi = prog(lt, 0, 0.3); fo = prog(t, b["b"] - 0.25, 0.25)
            k = max(1 - fi if b["a"] > 0 else 0, fo if b["b"] < D else 0)
            if k > 0: cr.set_source_rgba(0.02, 0.04, 0.12, k); cr.paint()
            header(cr, t, b["chapter"] if b["v"]["type"] not in ("title", "chapter", "end") else "")
    caption(cr, t, groups)
    cr.new_path(); cr.rectangle(0, H - 6, W * t / D, 6); cr.set_source_rgba(*AMBER, 0.85); cr.fill()

def load(epdir):
    tl = json.load(open(f"{epdir}/voice.json")); D = tl["duration"]; lines = tl["lines"]
    return D, lines, blocks_of(lines, D), caption_groups(lines, maxw=7, maxc=44)

def stills(epdir, times, prefix):
    D, lines, blocks, groups = load(epdir); bg = bg_surface()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    for t in times:
        draw(cr, t, blocks, groups, bg, D); s.write_to_png(f"{prefix}_{t:06.1f}.png")

def render(epdir, out):
    D, lines, blocks, groups = load(epdir); bg = bg_surface()
    music(D, f"{epdir}/music.wav", seed=3)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", f"{epdir}/voice.wav", "-i", f"{epdir}/music.wav", "-filter_complex",
        "[1:a]aresample=44100,aformat=channel_layouts=stereo,asplit[vo1][vo2];[2:a]volume=0.18[mu];[mu][vo1]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=400[md];[vo2][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    nf = int(D * FPS)
    for f in range(nf):
        draw(cr, f / FPS, blocks, groups, bg, D); s.flush(); ff.stdin.write(bytes(s.get_data()))
        if f % 1800 == 0: print("frame", f, "/", nf, flush=True)
    ff.stdin.close(); ff.wait(); return D
