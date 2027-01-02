"""Short #13: What Are Saturn's Rings Made Of? Uses saturn_parts.py + space_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from space_parts import starfield, earth, arrow2
from saturn_parts import saturn, globe, ice_chunk, rock_moon, comet, particle_field, ICE, GOLD, CREAM

def stamp(cr, s, y, col, t0, t, size=72, x=540):
    b = back(prog(t, t0, 0.5))
    if b <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(-0.04); cr.scale(b, b)
    cr.select_font_face(HEAD); cr.set_font_size(size); tw = cr.text_extents(s)[4] + 3 * len(s)
    rrect(cr, -tw / 2 - 40, -size * 0.9, tw + 80, size * 1.65, 26); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, size * 0.36, size, NAVY, HEAD, spacing=3); cr.restore()

def counter(cr, s, x, y, size=90, w=620, col=WHITE):
    cr.new_path(); rrect(cr, x - w / 2, y - size * 0.95, w, size * 1.35, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.85); cr.fill()
    text(cr, s, x, y, size, col, HEAD, spacing=3)

def hook(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.6))
    starfield(cr, 0, 250, W, 1100, 40, a, t, seed=13, rmax=3)
    text(cr, "WHAT ARE SATURN'S", 540, 360, 96, WHITE, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    text(cr, "RINGS MADE OF?", 540, 485, 124, AMBER, HEAD, spacing=5, alpha=ease(prog(t, 0.3, 0.4)))
    s = back(prog(t, 0.1, 0.9))
    saturn(cr, 540, 860, 190 * s, a, t, open_=0.34, rot=-0.28 + 0.03 * math.sin(t * 0.8))
    if t > 3.2: stamp(cr, "NOT SOLID!", 1215, PINK, 3.2, t, 70)

def pieces(cr, t, rel, dur):
    text(cr, "ZOOM IN...", 540, 330, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    z = ease_io(prog(t, 0.3, 2.0))
    saturn(cr, 540 - 330 * z, 800 - 330 * z, 190 * (1 - 0.6 * z), 1, t, open_=0.34, rot=-0.28)
    k = ease(prog(t, 1.2, 0.8))
    if k > 0:
        cx, cy, R = 600, 880, 360 * k
        # magnifier line from the ring
        cr.new_path(); cr.move_to(540 - 330 + 120, 800 - 330 + 40); cr.line_to(cx - R * 0.7, cy - R * 0.7); cr.set_source_rgba(1, 1, 1, 0.4 * k); cr.set_line_width(4); cr.stroke()
        cr.save(); cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.clip()
        cr.set_source_rgba(0.02, 0.03, 0.09, 0.95); cr.paint()
        particle_field(cr, cx - R, cy - R, 2 * R, 2 * R, k, t, n=70, seed=5, rmin=4, rmax=46, drift=70)
        cr.restore()
        cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(*CYAN, k); cr.set_line_width(10); cr.stroke()
    if t > 3.6: pill(cr, "EACH PIECE ORBITS SATURN", 540, 1300, 44, NAVY, CYAN, ease(prog(t, 3.6, 0.4)))

def ice(cr, t, rel, dur):
    text(cr, "MOSTLY WATER ICE", 540, 330, 100, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    # composition bar
    k = ease(prog(t, 0.4, 1.2)); bx, by, bw = 110, 440, 860
    cr.new_path(); rrect(cr, bx, by, bw, 70, 35); cr.set_source_rgba(1, 1, 1, 0.1); cr.fill()
    cr.new_path(); rrect(cr, bx, by, bw * 0.95 * k + 1, 70, 35); cr.set_source_rgb(*ICE); cr.fill()
    cr.new_path(); rrect(cr, bx + bw * 0.95, by, bw * 0.05 * k, 70, 20); cr.set_source_rgb(0.6, 0.45, 0.3); cr.fill()
    text(cr, "OVER 95% ICE", bx + 40, by + 50, 40, NAVY, HEAD, align="l", alpha=k, spacing=2)
    text(cr, "ROCK + DUST", bx + bw, by + 125, 34, SOFT, align="r", alpha=k)
    sizes = [(110, 5, "DUST"), (235, 14, "PEBBLE"), (390, 34, "SNOWBALL"), (590, 70, "CAR"), (860, 130, "HOUSE")]
    for i, (x, r, lab) in enumerate(sizes):
        a = back(prog(t, 2.6 + i * 0.5, 0.5))
        ice_chunk(cr, x, 880, r * a, 1, seed=i * 7 + 1, rot=t * 0.2)
        text(cr, lab, x, 1090, 32, WHITE if i < 4 else AMBER, HEAD, alpha=ease(prog(t, 2.6 + i * 0.5, 0.4)), spacing=2)

def thin(cr, t, rel, dur):
    D = dur
    text(cr, "WIDE... BUT THIN", 540, 330, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    op = 0.34 * (1 - ease_io(prog(t, D * 0.45, 1.8)))
    saturn(cr, 540, 760, 180, 1, t, open_=op, rot=0)
    k = ease(prog(t, 0.6, 0.6))
    if k > 0 and op > 0.05:
        cr.new_path(); cr.move_to(540 - 2.27 * 180, 1000); cr.line_to(540 + 2.27 * 180, 1000); cr.set_source_rgba(*CYAN, k); cr.set_line_width(5); cr.stroke()
        for sx in (-1, 1):
            cr.new_path(); cr.move_to(540 + sx * 2.27 * 180, 980); cr.line_to(540 + sx * 2.27 * 180, 1020); cr.stroke()
        counter(cr, "270,000 KM", 540, 1110, 80, 540, CYAN)
    if op <= 0.05:
        kk = ease(prog(t, D * 0.45 + 1.8, 0.5))
        counter(cr, "ABOUT 10 M THICK", 540, 1110, 76, 720, AMBER)
        # tiny building next to the ring edge, zoom inset
        cr.new_path(); rrect(cr, 700, 470, 300, 200, 20); cr.set_source_rgba(0.02, 0.03, 0.1, 0.9 * kk); cr.fill_preserve(); cr.set_source_rgba(*AMBER, kk); cr.set_line_width(4); cr.stroke()
        cr.new_path(); cr.rectangle(715, 590, 270, 26); cr.set_source_rgba(*CREAM, kk); cr.fill()
        cr.new_path(); cr.rectangle(860, 540, 60, 76); cr.set_source_rgba(*SOFT, kk); cr.fill()
        for j in range(3):
            cr.new_path(); cr.rectangle(870, 550 + j * 20, 14, 10); cr.rectangle(896, 550 + j * 20, 14, 10); cr.set_source_rgba(*NAVY, kk); cr.fill()
        text(cr, "RING EDGE", 800, 520, 30, AMBER, HEAD, alpha=kk, spacing=2)
        cr.new_path(); cr.move_to(700, 620); cr.line_to(560, 760); cr.set_source_rgba(*AMBER, 0.6 * kk); cr.set_line_width(3); cr.stroke()

def origin(cr, t, rel, dur):
    text(cr, "A MOON TORN APART?", 540, 330, 100, AMBER, HEAD, spacing=3, alpha=ease(prog(t, 0, 0.4)))
    cx, cy = 540, 820
    p = ease_io(prog(t, 0.5, 3.0))
    th = 0.4 + 2.4 * p; rr = 520 - 150 * p
    br = prog(t, 3.2, 2.5)
    chunks = []
    if br > 0:
        rnd = random.Random(8)
        for i in range(90):
            spread = ease(br) * rnd.uniform(0, 6.283) * 0.9
            ang = th + (rnd.random() - 0.5) * 0.3 + spread + t * 0.25
            rad = 370 + rnd.uniform(-30, 30) * (1 + br)
            chunks.append((cx + rad * math.cos(ang), cy + rad * 0.34 * math.sin(ang), rnd.uniform(3, 12), i, math.sin(ang) < 0))
    for x, y, r, i, behind in chunks:
        if behind: ice_chunk(cr, x, y, r, 1, seed=i, rot=t)
    globe(cr, cx, cy, 150, 1)
    cr.new_path(); cr.save(); cr.translate(cx, cy); cr.scale(1, 0.34); cr.arc(0, 0, 400, 0, 6.283); cr.restore()
    cr.set_source_rgba(*PINK, 0.6 * ease(prog(t, 1.0, 0.5))); cr.set_line_width(4); cr.set_dash([14, 10]); cr.stroke(); cr.set_dash([])
    if t > 1.0: text(cr, "DANGER ZONE", cx, cy - 190, 36, PINK, HEAD, alpha=ease(prog(t, 1.0, 0.5)), spacing=2)
    if br <= 0:
        mx, my = cx + rr * math.cos(th), cy + rr * 0.34 * math.sin(th)
        rock_moon(cr, mx, my, 55, 1, seed=3, col=(0.85, 0.88, 0.92), stretch=1 + 0.5 * prog(t, 2.2, 1.0))
    for x, y, r, i, behind in chunks:
        if not behind: ice_chunk(cr, x, y, r, 1, seed=i, rot=t)
    if br > 0: stamp(cr, "A NEW RING!", 1240, AMBER, 4.6, t, 64)
    if t > 1.4 and br <= 0: pill(cr, "ICY MOON OR COMET", 540, 1240, 44, NAVY, CYAN, ease(prog(t, 1.4, 0.4)))

def rain(cr, t, rel, dur):
    text(cr, "RING RAIN", 540, 330, 120, AMBER, HEAD, spacing=5, alpha=ease(prog(t, 0, 0.4)))
    fade = 1 - 0.75 * ease_io(prog(t, dur - 3.2, 2.2))
    cx, cy, R = 540, 800, 200
    saturn(cr, cx, cy, R, 1, t, open_=0.3, rot=0, rings=fade)
    rnd = random.Random(2)
    for i in range(40):
        side = 1 if i % 2 else -1
        ph = (t * 0.35 + rnd.random()) % 1
        r0 = R * rnd.uniform(1.6, 2.2)
        sx = cx + side * r0; sy = cy + rnd.uniform(-10, 10)
        ex = cx + side * R * rnd.uniform(0.3, 0.7); ey = cy + (R * 0.75 if i % 3 else -R * 0.75)
        x = sx + (ex - sx) * ph; y = sy + (ey - sy) * ph * ph
        glow_circle(cr, x, y, 10, ICE, 0.9 * (1 - ph) * ease(prog(t, 0.8, 0.5)))
    if t > dur - 3.8: counter(cr, "300 MILLION YEARS", 540, 1160, 72, 800, AMBER)
    elif t > 1.6: pill(cr, "ICE FALLS INTO SATURN", 540, 1160, 46, NAVY, CYAN, ease(prog(t, 1.6, 0.4)))

SCENES = dict(hook=hook, pieces=pieces, ice=ice, thin=thin, origin=origin, rain=rain)
SERIES = "SPACE #6"
NEXT = "How Do Rockets Work in Space?"
