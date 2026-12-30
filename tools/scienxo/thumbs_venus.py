"""Thumbnails for Short #10 and Long #10 (Venus). Usage: python3 thumbs_venus.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from space_parts import starfield, sun
from venus_parts import venus, venus_radar, spin_arrow, landscape, volcano, LAVA, ACID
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
    s = L.bg_surface(seed=51); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=7)
    sun(cr, -40, 120, 110, 1, 0.5)
    venus(cr, 470, 560, 380, 1, 1.0, night=0.45, lit_from=(-0.9, -0.6))
    spin_arrow(cr, 470, 575, 450, 110, True, 1, PINK, width=12)
    y = headline(cr, [("ON VENUS", WHITE, 140), ("A DAY IS LONGER", AMBER, 120), ("THAN A YEAR", AMBER, 120)])
    pill(cr, "1 SPIN: 243 DAYS   |   1 YEAR: 225 DAYS", 1400, y + 90, 38, NAVY, CYAN)
    note(cr, "THE SUN RISES IN THE WEST!", 1400, y + 220, PINK, 54)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

def long_thumb(out):
    s = L.bg_surface(seed=52); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=8)
    cx, cy, R = 480, 560, 400
    venus(cr, cx, cy, R, 1, 2.0, night=0.2)
    cr.save(); cr.new_path(); cr.rectangle(cx, cy - R - 10, R + 20, 2 * R + 20); cr.clip()   # right half: radar view under the clouds
    venus_radar(cr, cx, cy, R, 1, rot=0.4); cr.restore()
    cr.new_path(); cr.move_to(cx, cy - R - 20); cr.line_to(cx, cy + R + 20); cr.set_source_rgb(1, 1, 1); cr.set_line_width(5); cr.stroke()
    pill(cr, "CLOUDS", cx - 200, cy + R - 20, 34, NAVY, AMBER); pill(cr, "SURFACE", cx + 200, cy + R - 20, 34, NAVY, PINK)
    y = headline(cr, [("VENUS", WHITE, 220), ("EARTH'S EVIL TWIN", AMBER, 110)])
    pill(cr, "460°C   \u2022   ACID CLOUDS   \u2022   VOLCANOES", 1400, y + 95, 42, NAVY, CYAN)
    note(cr, "THE STRANGEST PLANET", 1400, y + 240, PINK)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

od = sys.argv[1] if len(sys.argv) > 1 else "."
short_thumb(f"{od}/short_thumb"); long_thumb(f"{od}/long_thumb")
