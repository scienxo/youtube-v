"""Thumbnails for Short #12 and Long #12 (the Moon). Usage: python3 thumbs_moon.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from space_parts import starfield, earth, sun
from moon_parts import moon, COPPER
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
    s = L.bg_surface(seed=71); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=21)
    for i, f in enumerate([0.12, 0.5, 0.85, 1.0]):
        x = 130 + i * 240; moon(cr, x, 880, 95, 1, f, lit_right=True, earthshine=0.5, glow=False)
    glow_circle(cr, 470, 420, 420, (0.7, 0.75, 1.0), 0.25)
    moon(cr, 470, 420, 300, 1, 0.38, lit_right=True, earthshine=1.0)
    cr.new_path(); cr.arc(470, 420, 301, 0, 6.283); cr.set_source_rgba(0.7, 0.78, 1.0, 0.45); cr.set_line_width(4); cr.stroke()
    y = headline(cr, [("WHY DOES THE", WHITE, 130), ("MOON CHANGE", AMBER, 150), ("SHAPE?", AMBER, 150)])
    note(cr, "IT NEVER DOES!", 1400, y + 150, PINK, 64)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

def long_thumb(out):
    s = L.bg_surface(seed=72); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=22)
    earth(cr, 250, 820, 170, 1, 0.5)
    moon(cr, 560, 430, 280, 1, 1.0)
    moon(cr, 830, 840, 110, 1, 1.0, red=1.0)
    y = headline(cr, [("THE MOON", WHITE, 190), ("EXPLAINED", AMBER, 150)])
    pill(cr, "PHASES   \u2022   TIDES   \u2022   ECLIPSES", 1400, y + 95, 44, NAVY, CYAN)
    note(cr, "IT'S DRIFTING AWAY!", 1400, y + 245, PINK)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

od = sys.argv[1] if len(sys.argv) > 1 else "."
short_thumb(f"{od}/short_thumb"); long_thumb(f"{od}/long_thumb")
