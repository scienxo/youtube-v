"""Thumbnails for Short #9 and Long #9 (the Sun). Usage: python3 thumbs_sun.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from space_parts import starfield, earth, SUNC
from sun_parts import sun_disc, corona, sun_cutaway, prominence
from PIL import Image

def headline(cr, lines, x=1430, y=110):
    for s_, col, size in lines:
        y += size * 0.92 + 14
        cr.select_font_face(HEAD); cr.set_font_size(size)
        cr.move_to(x - cr.text_extents(s_)[4] / 2, y); cr.text_path(s_); cr.set_source_rgb(0, 0, 0); cr.set_line_width(16); cr.stroke()
        text(cr, s_, x, y, size, col, HEAD)
    return y

def note(cr, s, x, y, col):
    cr.save(); cr.translate(x, y); cr.rotate(-0.05); cr.new_path(); cr.select_font_face(HEAD); cr.set_font_size(66)
    w = cr.text_extents(s)[4] + 3 * len(s)
    rrect(cr, -w / 2 - 40, -54, w + 80, 108, 24); cr.set_source_rgb(*col); cr.fill()
    text(cr, s, 0, 25, 66, NAVY, HEAD, spacing=3); cr.restore()

def save(s, out):
    s.write_to_png(out + ".png")
    Image.open(out + ".png").convert("RGB").resize((1280, 720), Image.LANCZOS).save(out + ".jpg", quality=92)

def short_thumb(out):
    s = L.bg_surface(seed=43); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 90, 1, 0.3, seed=5)
    corona(cr, 470, 540, 400, 0.6, 2.0); sun_disc(cr, 470, 540, 400, 1, 2.0, spots=[(0.3, -0.4, 0.05), (-0.2, 0.3, 0.04)])
    earth(cr, 470, 540, 400 / 109, 1, 0, atmo=0)          # Earth at true scale, circled
    cr.new_path(); cr.arc(470, 540, 40, 0, 6.283); cr.set_source_rgb(1, 1, 1); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.move_to(500, 570); cr.line_to(640, 700); cr.set_line_width(5); cr.stroke()
    pill(cr, "EARTH (TO SCALE)", 700, 730, 40, NAVY, CYAN)
    y = headline(cr, [("HOW BIG IS", WHITE, 160), ("THE SUN", AMBER, 230), ("REALLY?", WHITE, 160)])
    pill(cr, "1.3 MILLION EARTHS FIT INSIDE", 1430, y + 95, 44, NAVY, CYAN)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

def long_thumb(out):
    s = L.bg_surface(seed=44); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 90, 1, 0.3, seed=6)
    corona(cr, 480, 560, 380, 0.6, 1.0)
    sun_cutaway(cr, 480, 560, 380, 1, 1.0, hi=None, cut=(-1.3, 0.35))

    for i, (lab, col, yy) in enumerate([("CORE", (1, 0.95, 0.75), 470), ("15 MILLION °C", PINK, 560)]):
        pill(cr, lab, 760, yy, 40, NAVY, col)
    y = headline(cr, [("INSIDE", WHITE, 150), ("THE SUN", AMBER, 220)])
    pill(cr, "FROM CORE TO SURFACE", 1430, y + 95, 46, NAVY, CYAN)
    pill(cr, "FUSION  \u2022  SUNSPOTS  \u2022  SOLAR STORMS", 1430, y + 195, 40, NAVY, PINK)
    note(cr, "OUR STAR EXPLAINED", 1430, y + 330, AMBER)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

od = sys.argv[1] if len(sys.argv) > 1 else "."
short_thumb(f"{od}/short_thumb"); long_thumb(f"{od}/long_thumb")
