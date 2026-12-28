"""Thumbnails for Short #8 and Long #8 (why is space dark?). Usage: python3 thumbs_space.py <outdir>"""
import sys, math, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from space_parts import starfield, galaxy, eye, star, SUNC, STAR_COLS
from PIL import Image

def make(out, lines, pills, note, note_col=PINK, bright=0.0):
    s = L.bg_surface(seed=41); cr = cairo.Context(s)
    cx, cy = 480, 560
    starfield(cr, 0, 0, 980, 1080, 150, 1, 0.3, seed=5)
    galaxy(cr, 700, 260, 120, 0.9, rot=0.4, seed=3)
    rnd = random.Random(2)
    for i in range(22):
        ang = i / 22 * 6.283 + 0.1; L_ = 170 + (i * 97 % 260)
        x1, y1 = cx + math.cos(ang) * L_, cy + math.sin(ang) * L_
        cr.new_path(); cr.move_to(cx, cy); cr.line_to(x1, y1); cr.set_source_rgba(*AMBER, 0.75); cr.set_line_width(4); cr.stroke()
        star(cr, x1, y1, 9, AMBER, 1, 0)
    if bright: glow_circle(cr, cx, cy, 380, SUNC, bright)
    glow_circle(cr, cx, cy, 160, CYAN, 0.4); eye(cr, cx, cy, 2.6, 1)
    if note:
        cr.save(); cr.translate(480, 960); cr.rotate(-0.05); cr.new_path(); cr.select_font_face(HEAD); cr.set_font_size(72)
        w = cr.text_extents(note)[4] + 3 * len(note)
        rrect(cr, -w / 2 - 40, -56, w + 80, 112, 24); cr.set_source_rgb(*note_col); cr.fill()
        text(cr, note, 0, 27, 72, NAVY, HEAD, spacing=3); cr.restore()
    y = 110
    for s_, col, size in lines:
        y += size * 0.92 + 14
        cr.select_font_face(HEAD); cr.set_font_size(size)
        cr.move_to(1430 - cr.text_extents(s_)[4] / 2, y); cr.text_path(s_); cr.set_source_rgb(0, 0, 0); cr.set_line_width(16); cr.stroke()
        text(cr, s_, 1430, y, size, col, HEAD)
    for i, (p, col) in enumerate(pills):
        pill(cr, p, 1430, y + 95 + i * 100, 44, NAVY, col)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    s.write_to_png(out + ".png")
    Image.open(out + ".png").convert("RGB").resize((1280, 720), Image.LANCZOS).save(out + ".jpg", quality=92)

od = sys.argv[1] if len(sys.argv) > 1 else "."
make(f"{od}/short_thumb", [("WHY IS", WHITE, 170), ("SPACE", WHITE, 190), ("DARK?", AMBER, 230)], [("OLBERS' PARADOX IN 60 SECONDS", CYAN)], "BILLIONS OF STARS...")
make(f"{od}/long_thumb", [("THE MYSTERY", WHITE, 150), ("OF THE", WHITE, 120), ("DARK SKY", AMBER, 200)], [("OLBERS' PARADOX EXPLAINED", CYAN), ("THE UNIVERSE HAD A BEGINNING", PINK)], "WHY ISN'T IT BRIGHT?", AMBER)
