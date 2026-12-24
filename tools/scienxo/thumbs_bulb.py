"""Thumbnails for Short #4 and Long #4 (light bulb). Usage: python3 thumbs_bulb.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from bulb_parts import bulb
from PIL import Image

def make(out, lines, pills, note):
    s = L.bg_surface(seed=21); cr = cairo.Context(s)
    glow_circle(cr, 480, 520, 650, AMBER, 0.35)
    for j in range(12):
        ang = j * 0.5236 + 0.26; r0 = 400
        cr.new_path(); cr.move_to(480 + r0 * math.cos(ang), 430 + r0 * math.sin(ang)); cr.line_to(480 + (r0 + 80) * math.cos(ang), 430 + (r0 + 80) * math.sin(ang))
        cr.set_source_rgb(*AMBER); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    bulb(cr, 480, 400, 2.6, heat=1.0, filament="loop")
    if note:
        cr.save(); cr.translate(250, 860); cr.rotate(-0.1); cr.new_path(); rrect(cr, -170, -60, 340, 120, 24); cr.set_source_rgb(*PINK); cr.fill()
        text(cr, note, 0, 30, 84, NAVY, HEAD, spacing=3); cr.restore()
    y = 120
    for s_, col, size in lines:
        y += size * 0.92 + 14
        cr.select_font_face(HEAD); cr.set_font_size(size)
        cr.move_to(1400 - cr.text_extents(s_)[4] / 2, y); cr.text_path(s_); cr.set_source_rgb(0, 0, 0); cr.set_line_width(14); cr.stroke()
        text(cr, s_, 1400, y, size, col, HEAD)
    for i, (p, col) in enumerate(pills):
        pill(cr, p, 1400, y + 90 + i * 100, 44, NAVY, col)
    text(cr, "SCIENXO", 1880, 1040, 50, WHITE, HEAD, align="r", spacing=3)
    s.write_to_png(out + ".png")
    Image.open(out + ".png").convert("RGB").resize((1280, 720), Image.LANCZOS).save(out + ".jpg", quality=92)

od = sys.argv[1] if len(sys.argv) > 1 else "."
make(f"{od}/short_thumb", [("NIGHT", WHITE, 200), ("INTO DAY!", AMBER, 190)], [("THE LIGHT BULB", CYAN), ("A GLOWING THREAD, 1879", PINK)], "1879")
make(f"{od}/long_thumb", [("WHO REALLY", WHITE, 150), ("INVENTED THE", WHITE, 150), ("LIGHT BULB?", AMBER, 180)], [("THE FULL STORY + SCIENCE", CYAN)], "EDISON?")
