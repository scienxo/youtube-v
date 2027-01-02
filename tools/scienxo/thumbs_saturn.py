"""Thumbnails for Short #13 and Long #13 (Saturn's rings). Usage: python3 thumbs_saturn.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from space_parts import starfield
from saturn_parts import saturn, ice_chunk, CREAM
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
    s = L.bg_surface(seed=81); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=31)
    saturn(cr, 430, 480, 185, 1, 0, open_=0.36, rot=-0.35)
    # magnifier with ice chunks
    cx, cy, R = 700, 800, 200
    cr.save(); cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.clip(); cr.set_source_rgb(0.02, 0.03, 0.09); cr.paint()
    for i, (dx, dy, r) in enumerate([(-80, -60, 55), (70, -40, 40), (-10, 70, 70), (110, 90, 28), (-120, 90, 24), (20, -130, 30)]):
        ice_chunk(cr, cx + dx, cy + dy, r, 1, seed=i + 3, rot=i)
    cr.restore()
    cr.new_path(); cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgb(*CYAN); cr.set_line_width(14); cr.stroke()
    cr.new_path(); cr.move_to(cx - 140, cy - 140); cr.line_to(430 + 280, 480 + 20); cr.set_source_rgba(1, 1, 1, 0.5); cr.set_line_width(4); cr.stroke()
    y = headline(cr, [("WHAT ARE", WHITE, 130), ("SATURN'S RINGS", AMBER, 130), ("MADE OF?", AMBER, 150)])
    note(cr, "THEY'RE NOT SOLID!", 1400, y + 140, PINK, 62)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

def long_thumb(out):
    s = L.bg_surface(seed=82); cr = cairo.Context(s)
    starfield(cr, 0, 0, 1000, 1080, 80, 1, 0.3, seed=32)
    saturn(cr, 470, 560, 200, 1, 0, open_=0.34, rot=-0.32)
    y = headline(cr, [("SATURN'S", WHITE, 170), ("RINGS", AMBER, 190)])
    pill(cr, "ICE   \u2022   ROCK   \u2022   MYSTERY", 1400, y + 95, 44, NAVY, CYAN)
    note(cr, "THEY'RE DISAPPEARING!", 1400, y + 245, PINK, 60)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    save(s, out)

od = sys.argv[1] if len(sys.argv) > 1 else "."
short_thumb(f"{od}/short_thumb"); long_thumb(f"{od}/long_thumb")
