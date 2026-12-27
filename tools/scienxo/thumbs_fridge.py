"""Thumbnails for Short #7 and Long #7 (the refrigerator). Usage: python3 thumbs_fridge.py <outdir>"""
import sys, math, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from fridge_parts import fridge, snowflake, heat_wave, COLD, HOT
from PIL import Image

def make(out, lines, pills, note, note_col=PINK):
    s = L.bg_surface(seed=31); cr = cairo.Context(s)
    glow_circle(cr, 470, 560, 600, COLD, 0.4)
    glow_circle(cr, 760, 500, 380, HOT, 0.3)
    rnd = random.Random(4)
    for i in range(18): snowflake(cr, rnd.uniform(60, 900), rnd.uniform(140, 1000), rnd.uniform(12, 30), 0.55, rnd.random())
    fridge(cr, 440, 930, 1.2, 1, door=0.75, t=0.6, coils=1.0, cold=1.0)
    for i in range(3): heat_wave(cr, 700, 420 + i * 150, 900, 380 + i * 150, HOT, i * 0.7, 1, 10, 14)
    if note:
        cr.save(); cr.translate(470, 985); cr.rotate(-0.05); cr.new_path(); cr.select_font_face(HEAD); cr.set_font_size(76)
        w = cr.text_extents(note)[4] + 3 * len(note)
        rrect(cr, -w / 2 - 40, -58, w + 80, 116, 24); cr.set_source_rgb(*note_col); cr.fill()
        text(cr, note, 0, 28, 76, NAVY, HEAD, spacing=3); cr.restore()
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
make(f"{od}/short_thumb", [("YOUR FRIDGE", WHITE, 150), ("DOESN'T", WHITE, 170), ("MAKE COLD!", AMBER, 180)], [("HOW THE FRIDGE WAS INVENTED", CYAN)], "IT MOVES HEAT")
make(f"{od}/long_thumb", [("THE SCIENCE", WHITE, 160), ("OF MAKING", WHITE, 160), ("COLD", AMBER, 240)], [("THE REFRIGERATOR: FULL STORY", CYAN), ("HOW EVERY FRIDGE WORKS", PINK)], "ICE TO FREON", AMBER)
