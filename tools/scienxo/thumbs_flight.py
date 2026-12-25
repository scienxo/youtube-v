"""Thumbnails for Short #5 and Long #5 (airplane / Wright brothers). Usage: python3 thumbs_flight.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from plane_parts import flyer, dune, SAND
from PIL import Image

def make(out, lines, pills, note, note_col=PINK):
    s = L.bg_surface(seed=23); cr = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgba(0, 0.1, 0.25, 0.55, 0.85); g.add_color_stop_rgba(1, 0.02, 0.04, 0.12, 0); cr.set_source(g); cr.paint()
    glow_circle(cr, 520, 470, 620, AMBER, 0.3)
    dune(cr, 900, 1, SAND, 1920, amp=50, seed=0.4)
    for i in range(9):
        y = 220 + i * 70; x = 40 + (i * 137) % 300
        cr.new_path(); cr.move_to(x, y); cr.line_to(x + 220, y); cr.set_source_rgba(1, 1, 1, 0.35); cr.set_line_width(6); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    flyer(cr, 540, 500, 24, yaw=0.62, pitch=0.25, t=0.35, roll=0.05)
    if note:
        cr.save(); cr.translate(300, 900); cr.rotate(-0.08); cr.new_path(); cr.select_font_face(HEAD); cr.set_font_size(84)
        w = cr.text_extents(note)[4] + 3 * len(note)
        rrect(cr, -w / 2 - 40, -62, w + 80, 124, 24); cr.set_source_rgb(*note_col); cr.fill()
        text(cr, note, 0, 30, 84, NAVY, HEAD, spacing=3); cr.restore()
    y = 110
    for s_, col, size in lines:
        y += size * 0.92 + 14
        cr.select_font_face(HEAD); cr.set_font_size(size)
        cr.move_to(1420 - cr.text_extents(s_)[4] / 2, y); cr.text_path(s_); cr.set_source_rgb(0, 0, 0); cr.set_line_width(16); cr.stroke()
        text(cr, s_, 1420, y, size, col, HEAD)
    for i, (p, col) in enumerate(pills):
        pill(cr, p, 1420, y + 95 + i * 100, 44, NAVY, col)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    s.write_to_png(out + ".png")
    Image.open(out + ".png").convert("RGB").resize((1280, 720), Image.LANCZOS).save(out + ".jpg", quality=92)

od = sys.argv[1] if len(sys.argv) > 1 else "."
make(f"{od}/short_thumb", [("12 SECONDS", WHITE, 190), ("THAT CHANGED", WHITE, 130), ("TRAVEL", AMBER, 200)], [("THE FIRST AIRPLANE", CYAN)], "1903")
make(f"{od}/long_thumb", [("HOW HUMANS", WHITE, 160), ("LEARNED", WHITE, 160), ("TO FLY", AMBER, 210)], [("THE WRIGHT BROTHERS", CYAN), ("FULL STORY + SCIENCE", PINK)], "KITTY HAWK", AMBER)
