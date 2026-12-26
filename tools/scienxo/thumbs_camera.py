"""Thumbnails for Short #6 and Long #6 (the camera). Usage: python3 thumbs_camera.py <outdir>"""
import sys, math
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from camera_parts import wood_camera, tripod, phone, rooftops, plate, kodak_box
from PIL import Image

def make(out, lines, pills, note, note_col=PINK, kind="wood"):
    s = L.bg_surface(seed=29); cr = cairo.Context(s)
    glow_circle(cr, 520, 500, 640, AMBER, 0.32)
    # flash burst
    for k in range(16):
        ang = k * math.pi / 8
        cr.new_path(); cr.move_to(520, 470); cr.line_to(520 + 900 * math.cos(ang - 0.05), 470 + 900 * math.sin(ang - 0.05)); cr.line_to(520 + 900 * math.cos(ang + 0.05), 470 + 900 * math.sin(ang + 0.05)); cr.close_path()
        cr.set_source_rgba(1, 0.9, 0.6, 0.07); cr.fill()
    if kind == "wood":
        tripod(cr, 470, 560, 1.3, 1); wood_camera(cr, 470, 460, 1.7, 1)
    else:
        plate(cr, 150, 230, 380, 300, 1, lambda cr, x, y, w, h, a: rooftops(cr, x, y, w, h, a, 1.0))
        phone(cr, 720, 560, 1.15, 1, back_side=True)
        cr.new_path(); cr.move_to(560, 400); cr.curve_to(600, 330, 640, 330, 660, 360); cr.set_source_rgb(*AMBER); cr.set_line_width(10); cr.stroke()
    if note:
        cr.save(); cr.translate(330, 920); cr.rotate(-0.08); cr.new_path(); cr.select_font_face(HEAD); cr.set_font_size(84)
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
make(f"{od}/short_thumb", [("THE FIRST", WHITE, 170), ("PHOTO TOOK", WHITE, 150), ("HOURS!", AMBER, 220)], [("HOW THE CAMERA WAS INVENTED", CYAN)], "1826")
make(f"{od}/long_thumb", [("FROM DARK", WHITE, 160), ("ROOMS TO", WHITE, 160), ("SMARTPHONES", AMBER, 150)], [("THE CAMERA: FULL STORY", CYAN), ("+ HOW CAMERAS WORK", PINK)], "1826 → TODAY", AMBER, kind="phone")
