"""Extra 16:9 scenes for the radio long video (and reusable later)."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo"); sys.path.insert(0, "/home/claude/scienxo/ep002")
import long as L
from long import *
from engine import ease_io
import importlib.util
_spec = importlib.util.spec_from_file_location("radio_parts", "/home/claude/scienxo/ep002/scenes.py")
R = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(R)

def sc_title(cr, t, st, dur, v):
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1; cr.new_path(); cr.arc(500, 560, 170 + ph * 330, 0, 6.283)
        cr.set_source_rgba(*CYAN, 0.45 * (1 - ph)); cr.set_line_width(6); cr.stroke()
    glow_circle(cr, 500, 560, 320, AMBER, 0.25)
    if v.get("icon") == "radio":
        R.radio_set(cr, 500, 600, 1.2 * back(prog(t, 0, 0.7)), t=t)
        for k in range(4):
            ph = (t * 0.5 + k / 4) % 1; R.note(cr, 300 + k * 130, 330 - ph * 100, 70, AMBER, (1 - ph))
    else:
        candlestick(cr, 500, 520, 1.25 * back(prog(t, 0, 0.7)))
    a = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1280, 470); cr.scale(a, a)
    text(cr, v["t"], 0, 0, 130, WHITE, HEAD, spacing=4); cr.restore()
    a = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1280, 610); cr.scale(a, a)
    text(cr, v["t2"], 0, 0, 120, AMBER, HEAD, spacing=4); cr.restore()
    pill(cr, v["sub"].upper(), 1280, 700, 40, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))

def sc_emwave(cr, t, st, dur, v):
    title_block(cr, "ELECTROMAGNETIC WAVE", 200, t, 80, AMBER)
    a = ease(prog(t, 0.2, 0.5)); y0 = 560
    cr.new_path(); cr.move_to(200, y0); cr.line_to(1720, y0); cr.set_source_rgba(*GREY, 0.5 * a); cr.set_line_width(3); cr.stroke()
    # electric (vertical) and magnetic (oblique, drawn flattened)
    for x in range(200, 1720, 40):
        e = 170 * math.sin((x - t * 300) * 0.009)
        cr.new_path(); cr.move_to(x, y0); cr.line_to(x, y0 - e); cr.set_source_rgba(*CYAN, 0.35 * a); cr.set_line_width(3); cr.stroke()
    cr.new_path()
    for x in range(200, 1720, 4): (cr.move_to if x == 200 else cr.line_to)(x, y0 - 170 * math.sin((x - t * 300) * 0.009))
    cr.set_source_rgba(*CYAN, a); cr.set_line_width(7); cr.stroke()
    cr.new_path()
    for x in range(200, 1720, 4):
        m = 120 * math.sin((x - t * 300) * 0.009); (cr.move_to if x == 200 else cr.line_to)(x + m * 0.5, y0 + m * 0.45)
    cr.set_source_rgba(*PINK, a * 0.85); cr.set_line_width(6); cr.stroke()
    pill(cr, "ELECTRIC FIELD", 330, 330, 32, NAVY, CYAN, a, pad=18); pill(cr, "MAGNETIC FIELD", 330, 780, 32, NAVY, PINK, a, pad=18)
    cr.new_path(); cr.move_to(1600, 860); cr.line_to(1760, 860); cr.set_source_rgba(*AMBER, a); cr.set_line_width(6); cr.stroke()
    cr.move_to(1735, 840); cr.line_to(1762, 860); cr.line_to(1735, 880); cr.stroke(); text(cr, "speed of light", 1600, 840, 34, AMBER, align="r", alpha=a)
    if len(st) > 1:
        b = ease(prog(t, st[1], 0.5)); bands = [("RADIO", (0.8, 0.3, 0.3)), ("MICROWAVE", (0.9, 0.55, 0.2)), ("INFRARED", (0.9, 0.8, 0.2)),
                                               ("VISIBLE", (0.3, 0.85, 0.4)), ("ULTRAVIOLET", (0.3, 0.6, 0.95)), ("X-RAY", (0.55, 0.4, 0.95)), ("GAMMA", (0.85, 0.35, 0.85))]
        if b > 0:
            for i, (n, c) in enumerate(bands):
                x = 230 + i * 210; cr.new_path(); rrect(cr, x, 880, 200, 56, 12); cr.set_source_rgba(*c, b * (1 if n in ("VISIBLE", "RADIO") else 0.55)); cr.fill()
                text(cr, n, x + 100, 918, 26, NAVY, alpha=b)

def sc_spark(cr, t, st, dur, v):
    title_block(cr, "HERTZ'S EXPERIMENT", 200, t, 80, AMBER)
    k = step_of(t, st); flash = (t * 1.3) % 1 < 0.12 and k >= 1
    # transmitter: two rods with balls
    cr.new_path(); cr.move_to(280, 560); cr.line_to(520, 560); cr.move_to(580, 560); cr.line_to(820, 560)
    cr.set_source_rgb(*BRASS); cr.set_line_width(12); cr.stroke()
    for x in (280, 820): cr.new_path(); cr.arc(x, 560, 50, 0, 6.283); cr.set_source_rgb(*BRASS); cr.fill()
    for x in (520, 580): cr.new_path(); cr.arc(x, 560, 16, 0, 6.283); cr.set_source_rgb(*SOFT); cr.fill()
    text(cr, "BIG SPARK", 550, 680, 40, CYAN, HEAD, spacing=2)
    if flash:
        glow_circle(cr, 550, 560, 120, WHITE, 0.9)
        cr.new_path(); cr.move_to(522, 560); cr.line_to(540, 545); cr.line_to(552, 572); cr.line_to(578, 556)
        cr.set_source_rgb(1, 1, 0.8); cr.set_line_width(5); cr.stroke()
    # receiver loop
    lx, ly = 1450, 560
    cr.new_path(); cr.arc(lx, ly, 150, -1.45, 4.59 + 0.03); cr.set_source_rgb(*SOFT); cr.set_line_width(9); cr.stroke()
    text(cr, "WIRE LOOP, NO BATTERY", lx, ly + 230, 36, PINK, HEAD, spacing=2)
    if k >= 2:
        for i in range(5):
            ph = (t * 0.9 + i / 5) % 1; cr.new_path(); cr.arc(550, 560, 60 + ph * 760, -0.35, 0.35)
            cr.set_source_rgba(*AMBER, 0.8 * (1 - ph)); cr.set_line_width(6); cr.stroke()
    if k >= 3 and flash:
        glow_circle(cr, lx + 6, ly - 150, 60, AMBER, 1)
    if k >= 3: banner(cr, "TINY SPARK!", lx, 330, GREEN, st[3] + 0.3, t, 56, rot=0)

def sc_route(cr, t, st, dur, v):
    pill(cr, v["year"], W / 2, 180, 46, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    A, B = (300, 640), (1620, 640); a = ease(prog(t, 0.2, 0.5))
    # ocean band
    cr.new_path(); rrect(cr, 380, 560, 1160, 200, 40); cr.set_source_rgba(0.08, 0.25, 0.5, 0.45 * a); cr.fill()
    for (x, y), name, col in ((A, v["a"], PINK), (B, v["b"], CYAN)):
        R.mast(cr, x, y, 230, a, SOFT); text(cr, name, x, y + 70, 42, col, HEAD, alpha=a, spacing=2)
    text(cr, v.get("dist", ""), W / 2, 830, 40, SOFT, alpha=a)
    on = len(st) > 2 and t > st[2]
    if on:
        for j in range(3):
            ph = ((t - st[2]) * 0.45 + j / 3) % 1
            x = B[0] + (A[0] - B[0]) * ph; y = 410 - 200 * math.sin(ph * math.pi)
            for d in range(3): glow_circle(cr, x + d * 26, y, 14, AMBER, 1)
    if len(st) > 3 and v.get("q1"): bubble(cr, 360, 300, v["q1"], back(prog(t, st[3], 0.4)), 36)

def ship(cr, x, y, s, col, a=1.0, tilt=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(tilt); cr.scale(s, s); cr.new_path()
    cr.move_to(-260, 0); cr.line_to(260, 0); cr.line_to(220, 70); cr.line_to(-230, 70); cr.close_path(); cr.set_source_rgba(0.1, 0.1, 0.14, a); cr.fill()
    cr.new_path(); cr.rectangle(-200, -50, 380, 50); cr.set_source_rgba(0.9, 0.9, 0.88, a); cr.fill()
    for i in range(4 if s > 0.8 else 1):
        cr.new_path(); cr.rectangle(-150 + i * 90, -130, 46, 80); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(-240, -40); cr.line_to(-240, -200); cr.move_to(240, -40); cr.line_to(240, -200)
    cr.move_to(-240, -190); cr.line_to(240, -190); cr.set_source_rgba(*SOFT, a); cr.set_line_width(3); cr.stroke()
    cr.restore()

def sc_titanic(cr, t, st, dur, v):
    k = step_of(t, st)
    cr.new_path(); cr.rectangle(0, 720, W, 360); cr.set_source_rgba(0.04, 0.1, 0.25, 1); cr.fill()
    for j in range(5):
        cr.new_path()
        for x in range(0, W, 8): (cr.move_to if x == 0 else cr.line_to)(x, 740 + j * 40 + 6 * math.sin(x * 0.02 + t * 1.5 + j))
        cr.set_source_rgba(1, 1, 1, 0.08); cr.set_line_width(3); cr.stroke()
    tilt = 0.0 if k < 1 else -0.05 * ease(prog(t, st[1], 3))
    ship(cr, 560, 700, 1.0, (0.85, 0.6, 0.2), tilt=tilt)
    text(cr, "TITANIC", 560, 830, 44, WHITE, HEAD, spacing=3)
    if k >= 1:
        cr.new_path(); cr.move_to(140, 720); cr.line_to(220, 560); cr.line_to(300, 720); cr.close_path(); cr.set_source_rgba(0.85, 0.95, 1, 0.9); cr.fill()
        pill(cr, "APRIL 14, 1912", 960, 180, 44, NAVY, AMBER, ease(prog(t, st[1], 0.4)))
    if k >= 2:
        for i in range(4):
            ph = (t * 0.6 + i / 4) % 1; cr.new_path(); cr.arc(800, 500, 30 + ph * 700, -0.9, 0.4)
            cr.set_source_rgba(*PINK, 0.8 * (1 - ph)); cr.set_line_width(6); cr.stroke()
        text(cr, "SOS   • • •  — — —  • • •", 960, 330, 56, PINK, HEAD, alpha=ease(prog(t, st[2], 0.4)), spacing=2)
    if k >= 3:
        p = ease_io(prog(t, st[3], 4)); ship(cr, 1700 - 400 * p, 720, 0.55, (0.9, 0.3, 0.25))
        text(cr, "CARPATHIA", 1700 - 400 * p, 820, 36, CYAN, HEAD, spacing=2)
        banner(cr, "ABOUT 700 RESCUED", 1350, 450, GREEN, st[3] + 1.5, t, 52, rot=0)

def sc_broadcast(cr, t, st, dur, v):
    pill(cr, "NOVEMBER 2, 1920", W / 2, 180, 44, NAVY, AMBER, ease(prog(t, 0, 0.4)))
    R.mast(cr, 300, 860, 480, 1, SOFT); text(cr, "KDKA, PITTSBURGH", 300, 920, 40, CYAN, HEAD, spacing=2)
    R.rings(cr, 300, 380, t, AMBER, maxr=900, n=5, speed=0.35)
    rnd = random.Random(2); k = step_of(t, st)
    homes = [(700 + (i % 6) * 190, 560 + (i // 6) * 200) for i in range(12)]
    for i, (x, y) in enumerate(homes):
        lit = ease(prog(t, 0.6 + i * (0.4 if k < 2 else 0.12) + (0 if k < 2 else 0), 0.4)) if i < (4 if k < 2 else 12) else 0
        cr.new_path(); cr.move_to(x - 70, y); cr.line_to(x, y - 60); cr.line_to(x + 70, y); cr.close_path(); cr.set_source_rgb(0.55, 0.25, 0.25); cr.fill()
        cr.new_path(); cr.rectangle(x - 60, y, 120, 100); cr.set_source_rgb(0.25, 0.28, 0.4); cr.fill()
        cr.new_path(); cr.rectangle(x - 35, y + 25, 70, 45); cr.set_source_rgba(0.98 * lit + 0.1, 0.8 * lit + 0.1, 0.3 * lit + 0.15, 1); cr.fill()
        if lit > 0.5: R.note(cr, x + 40, y - 70 - 20 * math.sin(t * 3 + i), 40, AMBER, lit)
    if k >= 3: banner(cr, "FAMILY RADIO NIGHT", 1240, 350, PINK, st[3], t, 50, rot=0)

def wavepath(cr, x0, x1, y, f, amp, t, col, a, width=5):
    cr.new_path()
    for x in range(int(x0), int(x1), 3): (cr.move_to if x == int(x0) else cr.line_to)(x, y + amp(x) * math.sin(f(x)))
    cr.set_source_rgba(*col, a); cr.set_line_width(width); cr.stroke()

def sc_radiohow(cr, t, st, dur, v):
    title_block(cr, "FROM STUDIO TO SPEAKER", 170, t, 76, AMBER)
    def on(i): return reveal(t, st, i)
    Y = 560
    a = on(0)
    if a:
        cr.new_path(); rrect(cr, 150, Y - 90, 70, 130, 35); cr.set_source_rgba(*SOFT, a); cr.fill()
        cr.new_path(); cr.move_to(185, Y + 40); cr.line_to(185, Y + 120); cr.set_source_rgba(*SOFT, a); cr.set_line_width(8); cr.stroke()
        pill(cr, "MICROPHONE", 185, Y + 170, 30, NAVY, CYAN, a, pad=16)
        wavepath(cr, 240, 470, Y - 20, lambda x: x * 0.05 - t * 5, lambda x: 35, t, CYAN, a)
    a = on(1)
    if a:
        cr.new_path(); rrect(cr, 480, Y - 110, 220, 200, 24); cr.set_source_rgba(0.15, 0.18, 0.3, a); cr.fill_preserve(); cr.set_source_rgba(*AMBER, a); cr.set_line_width(5); cr.stroke()
        text(cr, "TRANSMITTER", 590, Y - 130, 30, AMBER, HEAD, alpha=a, spacing=2)
        wavepath(cr, 500, 680, Y - 10, lambda x: x * 0.5 - t * 20, lambda x: 40, t, AMBER, a, 3)
        pill(cr, "CARRIER WAVE", 590, Y + 150, 30, NAVY, AMBER, a, pad=16)
    a = on(2)
    if a:
        wavepath(cr, 720, 900, Y - 10, lambda x: x * 0.5 - t * 20, lambda x: 20 + 25 * (1 + math.sin(x * 0.05 - t * 5)) / 2 * 1.4, t, GREEN, a, 3)
        R.mast(cr, 960, Y + 120, 330, a, SOFT)
    a = on(3)
    if a:
        glow_circle(cr, 960, Y + 120 - 165 + 150 * math.sin(t * 9), 36, GREEN, a)
        for i in range(5):
            ph = (t * 0.7 + i / 5) % 1; cr.new_path(); cr.arc(960, Y - 210, 40 + ph * 520, -0.6, 0.6)
            cr.set_source_rgba(*AMBER, a * (1 - ph)); cr.set_line_width(7); cr.stroke()
        pill(cr, "RADIO WAVES", 1230, Y - 300, 30, NAVY, AMBER, a, pad=16)
    a = on(4)
    if a: banner(cr, "7.5 TIMES AROUND EARTH PER SECOND", 1200, 870, CYAN, st[4] if len(st) > 4 else 0, t, 40, rot=0)
    a = on(5)
    if a:
        R.radio_set(cr, 1600, Y + 40, 0.75, a, t)
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1; R.note(cr, 1500 + k * 90, Y - 120 - ph * 100, 50, AMBER, a * (1 - ph))
        pill(cr, "YOUR RADIO", 1600, Y + 190, 30, NAVY, PINK, a, pad=16)

def sc_amfm(cr, t, st, dur, v):
    title_block(cr, "AM vs FM", 190, t, 90, AMBER)
    a1 = reveal(t, st, 1); a2 = reveal(t, st, 2)
    for i, (lab, col, a, y) in enumerate([("AM: STRENGTH CHANGES", CYAN, a1, 420), ("FM: SPEED CHANGES", PINK, a2, 720)]):
        if a <= 0: continue
        cr.new_path(); rrect(cr, 260, y - 120, 1400, 240, 30); cr.set_source_rgba(1, 1, 1, 0.06 * a); cr.fill()
        text(cr, lab, 300, y - 80, 40, col, HEAD, align="l", alpha=a, spacing=2)
        if i == 0:
            wavepath(cr, 300, 1620, y + 20, lambda x: x * 0.25 - t * 10, lambda x: 25 + 50 * (1 + math.sin(x * 0.012 - t)) / 2, t, col, a, 4)
        else:
            wavepath(cr, 300, 1620, y + 20, lambda x: x * 0.18 + 6 * math.sin(x * 0.012 - t) - t * 10, lambda x: 60, t, col, a, 4)
    if len(st) > 3: pill(cr, "FM: LESS STATIC, CLEARER MUSIC", W / 2, 900, 36, NAVY, GREEN, ease(prog(t, st[3], 0.4)))

def sc_tuning(cr, t, st, dur, v):
    title_block(cr, "TUNING IN", 200, t, 90, AMBER)
    stations = [88.1, 91.5, 95.3, 98.7, 101.9, 104.3, 107.5]
    x0, x1 = 260, 1660; y = 560
    cr.new_path(); rrect(cr, x0 - 40, y - 90, x1 - x0 + 80, 180, 30); cr.set_source_rgb(0.85, 0.7, 0.45); cr.fill()
    for f in range(88, 109):
        x = x0 + (f - 88) / 20 * (x1 - x0); h = 40 if f % 2 == 0 else 22
        cr.new_path(); cr.move_to(x, y - 60); cr.line_to(x, y - 60 + h); cr.set_source_rgb(0.3, 0.18, 0.1); cr.set_line_width(4); cr.stroke()
        if f % 4 == 0: text(cr, str(f), x, y + 60, 34, (0.3, 0.18, 0.1))
    k = step_of(t, st)
    target = 98.7 if k >= 2 else 88 + 20 * (0.5 + 0.5 * math.sin(t * 0.8))
    if k >= 2: target = 88 + (98.7 - 88) * ease(prog(t, st[2], 1.5)) + (1 - ease(prog(t, st[2], 1.5))) * (88 + 20 * (0.5 + 0.5 * math.sin(st[2] * 0.8)) - 88)
    nx = x0 + (target - 88) / 20 * (x1 - x0)
    cr.new_path(); cr.move_to(nx, y - 100); cr.line_to(nx, y + 100); cr.set_source_rgb(0.85, 0.15, 0.2); cr.set_line_width(7); cr.stroke()
    for f in stations:
        x = x0 + (f - 88) / 20 * (x1 - x0); near = max(0, 1 - abs(f - target) / 1.2)
        glow_circle(cr, x, 330, 40 + 50 * near, AMBER if near > 0.5 else CYAN, 0.3 + 0.7 * near)
        if k >= 1: text(cr, f"{f}", x, 260, 32, WHITE, alpha=0.5 + 0.5 * near)
    if k >= 2 and prog(t, st[2], 1.5) >= 1:
        banner(cr, "ONE STATION, LOUD AND CLEAR", W / 2, 820, GREEN, st[2] + 1.5, t, 48, rot=0)
        for j in range(3):
            ph = (t * 0.6 + j / 3) % 1; R.note(cr, 880 + j * 80, 760 - ph * 60, 0, AMBER, 0)

def sc_waveuses(cr, t, st, dur, v):
    title_block(cr, "RADIO WAVES ARE EVERYWHERE", 200, t, 76, AMBER)
    items = [("PHONES", CYAN, 0), ("WI-FI", GREEN, 1), ("BLUETOOTH", PINK, 1), ("GPS", AMBER, 1), ("RADIO TELESCOPES", CYAN, 2)]
    R.rings(cr, W / 2, 580, t, CYAN, maxr=420, n=4)
    for i, (s, col, step) in enumerate(items):
        a = back(prog(t, (st[step] if step < len(st) else st[-1]) + 0.25 * (i % 3), 0.45))
        if a <= 0: continue
        ang = -math.pi / 2 + i * 2 * math.pi / 5; x, y = W / 2 + 470 * math.cos(ang), 580 + 270 * math.sin(ang)
        cr.select_font_face(HEAD); cr.set_font_size(50); w = cr.text_extents(s)[4] + 30
        cr.save(); cr.translate(x, y); cr.scale(a, a); cr.new_path(); rrect(cr, -w / 2 - 25, -48, w + 50, 96, 48); cr.set_source_rgb(*col); cr.fill()
        text(cr, s, 0, 18, 50, NAVY, HEAD, spacing=2); cr.restore()
    glow_circle(cr, W / 2, 580, 70, AMBER, 1)

def sc_deepspace(cr, t, st, dur, v):
    # Earth left, Voyager right
    glow_circle(cr, 260, 560, 200, CYAN, 0.35); cr.new_path(); cr.arc(260, 560, 110, 0, 6.283); cr.set_source_rgb(0.1, 0.35, 0.7); cr.fill()
    cr.new_path(); cr.arc(230, 530, 45, 0, 6.283); cr.set_source_rgb(0.2, 0.65, 0.45); cr.fill()
    text(cr, "EARTH", 260, 720, 40, CYAN, HEAD, spacing=2)
    vx, vy = 1580, 520; s = back(prog(t, 0.3, 0.6))
    cr.save(); cr.translate(vx, vy); cr.scale(s, s); cr.new_path()
    cr.arc(0, 0, 90, 0.2, math.pi - 0.2); cr.close_path(); cr.set_source_rgb(*SOFT); cr.fill()
    cr.new_path(); cr.rectangle(-30, 20, 60, 50); cr.set_source_rgb(*BRASS); cr.fill()
    cr.new_path(); cr.move_to(0, 70); cr.line_to(0, 200); cr.move_to(-30, 60); cr.line_to(-200, 140); cr.set_source_rgb(*SOFT); cr.set_line_width(5); cr.stroke()
    cr.restore(); text(cr, "VOYAGER 1", vx, 760, 44, AMBER, HEAD, spacing=3)
    for j in range(4):
        ph = (t * 0.25 + j / 4) % 1; x = vx - 80 - (vx - 450) * ph
        cr.new_path(); cr.arc(x, 540, 40, math.pi - 0.6, math.pi + 0.6); cr.set_source_rgba(*AMBER, 0.9); cr.set_line_width(6); cr.stroke()
    k = step_of(t, st)
    if k >= 1: pill(cr, "LAUNCHED 1977  •  24+ BILLION KM AWAY", W / 2, 250, 40, NAVY, AMBER, ease(prog(t, st[1], 0.4)))
    if k >= 2: banner(cr, "SIGNAL TRAVEL TIME: ALMOST 1 DAY", W / 2, 880, PINK, st[2], t, 48, rot=0)

L.SCENES.update(title=sc_title, emwave=sc_emwave, spark=sc_spark, route=sc_route, titanic=sc_titanic, broadcast=sc_broadcast,
                radiohow=sc_radiohow, amfm=sc_amfm, tuning=sc_tuning, waveuses=sc_waveuses, deepspace=sc_deepspace)
