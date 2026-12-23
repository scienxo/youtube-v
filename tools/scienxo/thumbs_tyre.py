"""Thumbnails for Short #3 and Long #3 (air-filled tyre). Usage: python3 thumbs_tyre.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import scenes_tyre as ST
import long as L
from long import *
from PIL import Image

def make(out, lines, pills, note, squash=0.0):
    s = L.bg_surface(seed=21); cr = cairo.Context(s)
    glow_circle(cr, 470, 560, 560, AMBER, 0.28)
    for i in range(3):
        cr.new_path(); cr.arc(470, 560, 380 + i * 70, 0, 6.283); cr.set_source_rgba(*CYAN, 0.35 - i * 0.1); cr.set_line_width(8); cr.stroke()
    ST.tyre(cr, 470, 560, 360, 0.2, 1, spokes=12)
    ST.molecules(cr, 470, 560, 360 * 0.8, 360 * 0.97, 1.3, n=0)
    # air arrows
    for j in range(10):
        ang = j * 0.628 + 0.3; r0 = 375
        cr.new_path(); cr.move_to(470 + r0 * math.cos(ang), 560 + r0 * math.sin(ang)); cr.line_to(470 + (r0 + 70) * math.cos(ang), 560 + (r0 + 70) * math.sin(ang))
        cr.set_source_rgb(*AMBER); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    if note:
        cr.save(); cr.translate(470, 560); cr.rotate(-0.12); cr.new_path(); rrect(cr, -170, -60, 340, 120, 24); cr.set_source_rgb(*PINK); cr.fill()
        text(cr, note, 0, 30, 84, NAVY, HEAD, spacing=3); cr.restore()
    y = 110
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
make(f"{od}/short_thumb", [("FILLED", WHITE, 190), ("WITH AIR!", AMBER, 190)], [("THE AIR-FILLED TYRE", CYAN), ("A BOY'S BUMPY RIDE, 1887", PINK)], "1887")
make(f"{od}/long_thumb", [("WHO INVENTED", WHITE, 150), ("THE AIR", AMBER, 190), ("TYRE?", AMBER, 190)], [("THE FULL STORY + SCIENCE", CYAN)], "1845?")
