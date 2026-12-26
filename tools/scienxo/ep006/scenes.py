"""Short #6: The Camera. Uses camera_parts.py."""
import math, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import *
from camera_parts import (tree, house, rooftops, obscura_box, wood_camera, tripod, kodak_box, sasson_cam, phone, sensor_grid,
                          photon, film_strip, plate, sitter, shutter_click, SEPIA, BRASS)

def at(rel, i, extra=0.0):
    return rel[i][0] + extra if len(rel) > i else 1e9

def counter(cr, x, y, val, size, col=WHITE):
    text(cr, val, x, y, size, col, HEAD, spacing=4)

def hook(cr, t, rel, dur):
    a = ease(prog(t, 0, 0.4))
    # phones snapping
    for i, (x, y, s) in enumerate([(250, 760, 0.62), (540, 700, 0.8), (830, 760, 0.62)]):
        b = back(prog(t, 0.1 + i * 0.2, 0.5))
        phone(cr, x, y, s * b, a)
        p = ((t - 0.6 - i * 0.37) % 1.1) / 1.1
        if t > 0.6: shutter_click(cr, x, y, 150 * s, p, a)
    n = 2_000_000_000_000 * ease_io(prog(t, 0.3, 2.6))
    counter(cr, 540, 330, f"{int(n):,}", 84, AMBER)
    pill(cr, "PHOTOS EVERY YEAR", 540, 410, 40, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
    if t > 3.4:
        b = back(prog(t, 3.4, 0.5))
        cr.save(); cr.translate(540, 1150); cr.rotate(-0.05); cr.scale(b, b)
        rrect(cr, -400, -70, 800, 130, 26); cr.set_source_rgb(*PINK); cr.fill()
        text(cr, "THE FIRST ONE: HOURS!", 0, 22, 66, NAVY, HEAD, spacing=3); cr.restore()

def obscura(cr, t, rel, dur):
    k2 = at(rel, 1)
    text(cr, "A TRICK OF LIGHT", 540, 330, 96, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    # sun
    glow_circle(cr, 150, 520, 120, AMBER, 0.5)
    obscura_box(cr, 560, 560, 440, 600, 190, 1060, 0.9, t, 1.0, rays=prog(t, 1.2, 1.5), img=ease(prog(t, 2.6, 1.0)))
    if t > 0.4: pill(cr, "TINY HOLE", 560, 520, 34, NAVY, AMBER, ease(prog(t, 0.8, 0.4)), pad=18)
    if t > 3.6: pill(cr, "UPSIDE DOWN!", 760, 1230, 42, NAVY, PINK, ease(prog(t, 3.8, 0.4)))
    if t > k2 - 0.2:
        b = back(prog(t, k2 - 0.2, 0.5)); cr.save(); cr.translate(540, 1560); cr.scale(b, b)
        text(cr, "CAMERA OBSCURA", 0, 0, 84, GREEN, HEAD, spacing=4); cr.restore()
        text(cr, "Latin for \"dark room\"", 540, 1640, 44, SOFT, alpha=ease(prog(t, k2 + 0.3, 0.4)))

def niepce(cr, t, rel, dur):
    k2 = at(rel, 1)
    text(cr, "AROUND 1826", 540, 330, 104, AMBER, HEAD, spacing=4, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "NICÉPHORE NIÉPCE  •  FRANCE", 540, 420, 38, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    if t < k2:
        # camera on tripod pointing at a window
        tripod(cr, 380, 820, 1.0, 1)
        wood_camera(cr, 380, 740, 0.9, ease(prog(t, 0.2, 0.5)))
        # window with rooftops
        cr.new_path(); rrect(cr, 640, 560, 330, 380, 14); cr.set_source_rgba(*SOFT, 0.9); cr.set_line_width(10); cr.stroke()
        rooftops(cr, 650, 570, 310, 360, 1, 1.0, (0.6, 0.7, 0.85))
        cr.new_path(); cr.move_to(805, 560); cr.line_to(805, 940); cr.move_to(640, 750); cr.line_to(970, 750); cr.set_source_rgba(*SOFT, 0.9); cr.set_line_width(8); cr.stroke()
        # sun moving across the sky = hours
        sp = prog(t, 1.0, 7.0); sx = 120 + 840 * sp; sy = 1250 - 200 * math.sin(math.pi * sp)
        glow_circle(cr, sx, sy, 70, AMBER, 0.7)
        hrs = int(1 + 8 * sp)
        text(cr, f"{hrs} HOUR{'S' if hrs > 1 else ''}...", 540, 1240 - 0, 64, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 1.0, 0.4)))
        pill(cr, "ASPHALT HARDENS IN LIGHT", 540, 1600, 40, NAVY, AMBER, ease(prog(t, 3.2, 0.4)))
    else:
        lt = t - k2
        dv = ease(prog(lt, 0.2, 1.8))
        plate(cr, 240, 560, 600, 460, 1, lambda cr, x, y, w, h, a: rooftops(cr, x, y, w, h, a * dv, 0.35 + 0.65 * dv))
        b = back(prog(lt, 0.8, 0.5)); cr.save(); cr.translate(540, 1200); cr.rotate(-0.04); cr.scale(b, b)
        rrect(cr, -420, -70, 840, 130, 26); cr.set_source_rgb(*GREEN); cr.fill()
        text(cr, "OLDEST CAMERA PHOTO", 0, 22, 64, NAVY, HEAD, spacing=3); cr.restore()

def daguerre(cr, t, rel, dur):
    text(cr, "1839", 540, 340, 130, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "THE DAGUERREOTYPE", 540, 430, 40, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    a = ease(prog(t, 0.6, 0.6))
    def inner(cr, x, y, w, h, al):
        sitter(cr, x + w / 2, y + h * 0.42, 1.0, al * 0.9, (0.28, 0.3, 0.36), brace=t > 3.6)
        glow_circle(cr, x + w * 0.25, y + h * 0.2, w * 0.5, (1, 1, 1), 0.35 * al)
    plate(cr, 300, 540, 480, 560, a, inner)
    if t > 3.4:
        # stopwatch: minutes
        sec = min(60.0, (t - 3.4) * 20)
        cx, cy = 880, 1230
        cr.new_path(); cr.arc(cx, cy, 90, 0, 6.283); cr.set_source_rgba(0.05, 0.08, 0.2, 0.95); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.6); cr.set_line_width(6); cr.stroke()
        cr.new_path(); cr.arc(cx, cy, 72, -math.pi / 2, -math.pi / 2 + 6.283 * sec / 60); cr.set_source_rgba(*AMBER, 1); cr.set_line_width(14); cr.stroke()
        text(cr, "MINUTES", cx, cy + 14, 30, WHITE, HEAD, spacing=2)
        pill(cr, "DON'T MOVE!", 380, 1230, 54, NAVY, PINK, ease(prog(t, 3.6, 0.4)))

def kodak(cr, t, rel, dur):
    text(cr, "1888", 540, 340, 130, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "GEORGE EASTMAN'S KODAK", 540, 430, 40, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    b = back(prog(t, 0.3, 0.6))
    kodak_box(cr, 540, 720, 1.5 * b, 1, wind=t * 2)
    # film strip with counter
    film_strip(cr, 60, 960, 960, 170, ease(prog(t, 1.4, 0.5)), frames=5, off=t * 120)
    n = min(100, int(max(0, t - 1.4) * 30))
    text(cr, f"{n} PICTURES", 540, 1250, 72, WHITE, HEAD, spacing=3, alpha=ease(prog(t, 1.4, 0.4)))
    if t > 4.0:
        b = back(prog(t, 4.0, 0.5)); cr.save(); cr.translate(540, 1580); cr.scale(b, b)
        text(cr, "YOU PRESS THE BUTTON,", 0, 0, 62, GREEN, HEAD, spacing=2)
        text(cr, "WE DO THE REST.", 0, 80, 62, GREEN, HEAD, spacing=2); cr.restore()

def digital(cr, t, rel, dur):
    text(cr, "1975", 540, 340, 130, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0, 0.4)))
    pill(cr, "THE FIRST DIGITAL CAMERA", 540, 430, 40, NAVY, CYAN, ease(prog(t, 0.4, 0.4)))
    rec = 1.0 if t > 4.4 else 0.0
    sasson_cam(cr, 500, 720, 1.55 * back(prog(t, 0.3, 0.6)), 1, t, rec)
    pill(cr, "STEVEN SASSON  •  KODAK", 540, 960, 38, NAVY, PINK, ease(prog(t, 1.2, 0.4)))
    if t > 4.4:
        sec = min(23.0, (t - 4.4) * 6.0)
        text(cr, f"SAVING... {sec:4.1f} s", 540, 1120, 66, WHITE, HEAD, spacing=3)
        cr.new_path(); rrect(cr, 190, 1160, 700, 30, 15); cr.set_source_rgba(1, 1, 1, 0.15); cr.fill()
        cr.new_path(); rrect(cr, 190, 1160, max(30, 700 * sec / 23), 30, 15); cr.set_source_rgb(*GREEN); cr.fill()
    if t > 2.4:
        # tiny 100x100 picture shown as coarse grid
        a = ease(prog(t, 2.4, 0.5))
        sensor_grid(cr, 120, 1500, 10, 42, a, fill=lambda i, j: 0.2 + 0.7 * (1 if (i - 4.5) ** 2 + (j - 4.5) ** 2 < 12 else 0) * (0.6 + 0.4 * ((i + j) % 2)), gap=3)
        text(cr, "0.01 MEGAPIXELS", 760, 1660, 44, AMBER, HEAD, spacing=2, alpha=a)
        text(cr, "BLACK & WHITE", 760, 1720, 34, SOFT, alpha=a)

def today(cr, t, rel, dur):
    text(cr, "TODAY", 540, 340, 130, AMBER, HEAD, spacing=6, alpha=ease(prog(t, 0, 0.4)))
    phone(cr, 290, 800, 1.05 * back(prog(t, 0.1, 0.6)), 1, back_side=True)
    # zoom into sensor with photons
    a = ease(prog(t, 0.8, 0.5))
    cr.new_path(); cr.move_to(330, 640); cr.line_to(560, 560); cr.move_to(330, 640); cr.line_to(560, 1050); cr.set_source_rgba(*SOFT, 0.4 * a); cr.set_line_width(3); cr.stroke()
    def f(i, j):
        return 0.15 + 0.85 * clamp(math.sin(t * 2 + i * 0.7) * 0.5 + math.cos(j * 0.6 - t) * 0.5)
    sensor_grid(cr, 560, 560, 8, 60, a, fill=f, bayer=0.7)
    for k in range(6):
        p = (t * 0.8 + k / 6) % 1
        photon(cr, 1100 - 600 * p * 0.4, 500 + k * 90 + 30 * p, 10, AMBER, a * (1 - p))
    pill(cr, "LIGHT  →  NUMBERS  →  PHOTO", 540, 1240, 44, NAVY, GREEN, ease(prog(t, 2.0, 0.4)))

SCENES = dict(hook=hook, obscura=obscura, niepce=niepce, daguerre=daguerre, kodak=kodak, digital=digital, today=today)
SERIES = "HOW IT WAS INVENTED #6"
NEXT = "The Refrigerator"
