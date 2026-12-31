"""Thumbnails for Short #11 and Long #11 (black holes). Usage: python3 thumbs_blackhole.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from space_parts import starfield, astronaut
from blackhole_parts import black_hole, eht_ring, bent_ray, stretch_body, VIOLET
from PIL import Image

def headline(cr, lines, x=1400, y=110):
    for s_, col, size in lines:
        y += size * 0.92 + 14
        cr.select_font_face(HEAD); cr.set_font_size(size)
        cr.move_to(x - cr.text_extents(s_)[4] / 2, y); cr.text_path(s_); cr.set_source_rgb(0, 0, 0); cr.set_line_width(16); cr.stroke()
        text(cr, s_, x, y, size, col, HEAD)
    return y

def note(cr, s, x, y, col, size=66):
    cr.save(); cr.translate(x, y); cr.rotate(-0.05); cr.new_path(); cr.select_font_face(HEAD); cr.set_font_size(size)
    w = cr.text_extents(s)[4] + 3 * len(s)
    rrect(cr, -w / 2 - 40, -size * 0.82, w + 80, size * 1.64, 24); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, size * 0.38, size, NAVY, HEAD, spacing=3); cr.restore()

def save(s, out):
    s.write_to_png(out + ".png")
    Image.open(out + ".png").convert("RGB").resize((1280, 720), Image.LANCZOS).save(out + ".jpg", quality=92)

def short_thumb(out):
    s = L.bg_surface(seed=61); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=9)
    bent_ray(cr, -20, 980, 470, 560, 200, 900, (1, 1, 0.8), 1, 0.4, 7)
    black_hole(cr, 470, 560, 170, 1, 1.0, tilt=0.24)
    y = headline(cr, [("WHAT IS A", WHITE, 150), ("BLACK HOLE?", AMBER, 170)])
    pill(cr, "NOT EVEN LIGHT CAN ESCAPE", 1400, y + 100, 44, NAVY, CYAN)
    note(cr, "EARTH AS A MARBLE?!", 1400, y + 240, PINK, 58)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

def long_thumb(out):
    s = L.bg_surface(seed=62); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=10)
    black_hole(cr, 480, 540, 175, 1, 2.0, tilt=0.22)
    cr.save(); cr.translate(250, 250); cr.rotate(-0.6); stretch_body(cr, 0, 0, 0.42, 0.6, 1.9, 1, 0); cr.restore()
    y = headline(cr, [("BLACK HOLES", WHITE, 180), ("EXPLAINED", AMBER, 150)])
    pill(cr, "BENT SPACE   \u2022   SLOW TIME   \u2022   NO ESCAPE", 1400, y + 95, 40, NAVY, CYAN)
    note(cr, "WHERE PHYSICS BREAKS", 1400, y + 240, PINK)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

od = sys.argv[1] if len(sys.argv) > 1 else "."
short_thumb(f"{od}/short_thumb"); long_thumb(f"{od}/long_thumb")
