"""Reusable vector drawings for camera / photography episodes (Short #6, Long #6).
All functions take (cr, x, y, s, ...) where s is a scale factor; they work at 9:16 and 16:9.
  tree, house, rooftops (Niepce's view), obscura_box (pinhole + rays + inverted image), wood_camera (daguerreotype-era),
  tripod, kodak_box, sasson_cam (1975 digital), phone, lens_rays, aperture, sensor_grid, photon, film_strip,
  plate (silver plate frame), rgb_circles, eye_diagram, candle, hex_mirror (space telescope)."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import clamp, ease, ease_io, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY
import cairocffi as cairo

WOOD = (0.55, 0.36, 0.2); WOOD_D = (0.38, 0.24, 0.13); BRASS = (0.85, 0.62, 0.25); LEATHER = (0.12, 0.11, 0.12)
SILVER = (0.78, 0.8, 0.84); LEAF = (0.25, 0.7, 0.4); BARK = (0.45, 0.3, 0.18); SKY = (0.45, 0.7, 0.95)
RED = (0.93, 0.27, 0.3); BLUE = (0.25, 0.45, 0.98); SEPIA = (0.72, 0.6, 0.42)

def tree(cr, x, y, s, a=1.0, leaf=LEAF):
    """Tree standing with its base at (x, y); about 300*s tall."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.move_to(-18, 0); cr.line_to(-12, -130); cr.line_to(12, -130); cr.line_to(18, 0); cr.close_path(); cr.set_source_rgba(*BARK, a); cr.fill()
    for (cx, cy, r) in [(0, -190, 85), (-60, -150, 60), (60, -150, 60), (0, -260, 55)]:
        cr.new_path(); cr.arc(cx, cy, r, 0, 6.283); cr.set_source_rgba(*leaf, a); cr.fill()
    cr.new_path(); cr.arc(-25, -215, 22, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.18 * a); cr.fill()
    cr.restore(); cr.new_path()

def house(cr, x, y, s, a=1.0, col=(0.9, 0.85, 0.75), roof=RED):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.rectangle(-80, -110, 160, 110); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(-100, -105); cr.line_to(0, -190); cr.line_to(100, -105); cr.close_path(); cr.set_source_rgba(*roof, a); cr.fill()
    cr.new_path(); cr.rectangle(-20, -60, 40, 60); cr.set_source_rgba(*WOOD_D, a); cr.fill()
    for dx in (-55, 35):
        cr.new_path(); cr.rectangle(dx, -90, 22, 22); cr.set_source_rgba(*SKY, a); cr.fill()
    cr.restore(); cr.new_path()

def rooftops(cr, x, y, w, h, a=1.0, dev=1.0, tone=SEPIA):
    """Simplified 'View from the Window at Le Gras': rooftops, a pigeon-house tower, a tree, sky.
    dev 0..1 = how far the image has 'developed' (contrast)."""
    if a <= 0: return
    cr.save(); cr.translate(x, y)
    def c(v):
        k = 0.5 + (v - 0.5) * dev; return (tone[0] * k * 1.3, tone[1] * k * 1.3, tone[2] * k * 1.3)
    cr.new_path(); cr.rectangle(0, 0, w, h); cr.set_source_rgba(*c(0.75), a); cr.fill()
    # left wing roof (sloped)
    cr.new_path(); cr.move_to(0, h * 0.45); cr.line_to(w * 0.28, h * 0.3); cr.line_to(w * 0.28, h); cr.line_to(0, h); cr.close_path(); cr.set_source_rgba(*c(0.35), a); cr.fill()
    # tower
    cr.new_path(); cr.rectangle(w * 0.3, h * 0.28, w * 0.14, h * 0.72); cr.set_source_rgba(*c(0.55), a); cr.fill()
    cr.new_path(); cr.move_to(w * 0.29, h * 0.3); cr.line_to(w * 0.37, h * 0.18); cr.line_to(w * 0.45, h * 0.3); cr.close_path(); cr.set_source_rgba(*c(0.25), a); cr.fill()
    # tree
    cr.new_path(); cr.arc(w * 0.56, h * 0.45, h * 0.14, 0, 6.283); cr.set_source_rgba(*c(0.3), a); cr.fill()
    # barn on right
    cr.new_path(); cr.move_to(w * 0.62, h * 0.55); cr.line_to(w * 0.8, h * 0.42); cr.line_to(w, h * 0.5); cr.line_to(w, h); cr.line_to(w * 0.62, h); cr.close_path(); cr.set_source_rgba(*c(0.45), a); cr.fill()
    cr.new_path(); cr.rectangle(w * 0.66, h * 0.62, w * 0.3, h * 0.38); cr.set_source_rgba(*c(0.62), a); cr.fill()
    # grain
    rnd = random.Random(4)
    for _ in range(int(w * h / 900)):
        cr.new_path(); cr.rectangle(rnd.uniform(0, w), rnd.uniform(0, h), 3, 3); cr.set_source_rgba(0, 0, 0, 0.12 * a); cr.fill()
    cr.restore(); cr.new_path()

def obscura_box(cr, bx, by, bw, bh, obj_x, obj_base, obj_s, t, a=1.0, rays=1.0, img=1.0, draw_obj=None, label=True, hole_r=8):
    """Side view of a dark room/box (bx,by,bw,bh) with a pinhole in the middle of its left wall.
    The object (default a tree) stands outside at obj_x with base obj_base. Rays cross at the hole; the image is inverted on the back wall."""
    if a <= 0: return
    draw_obj = draw_obj or (lambda cr, al: tree(cr, obj_x, obj_base, obj_s, al))
    hx, hy = bx, by + bh / 2; wall = bx + bw - 14
    top = obj_base - 300 * obj_s; k = (wall - hx) / (hx - obj_x)
    # box
    cr.new_path(); rrect(cr, bx, by, bw, bh, 18); cr.set_source_rgba(0.03, 0.03, 0.06, 0.95 * a); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.7 * a); cr.set_line_width(6); cr.stroke()
    cr.new_path(); cr.arc(hx, hy, hole_r + 6, 0, 6.283); cr.set_source_rgba(0.03, 0.03, 0.06, a); cr.fill()
    glow_circle(cr, hx, hy, 30, AMBER, 0.8 * a)
    draw_obj(cr, a)
    if rays > 0:
        for (yy, col) in ((top + 40 * obj_s, LEAF), (obj_base - 5, AMBER)):
            iy = hy - k * (yy - hy)
            ln = ease(rays)
            ex, ey = obj_x + (wall - obj_x) * ln, yy + (iy - yy) * ln
            cr.new_path(); cr.move_to(obj_x, yy); cr.line_to(ex, ey); cr.set_source_rgba(*col, 0.85 * a); cr.set_line_width(4); cr.stroke()
            # photon travelling along ray
            p = (t * 0.5) % 1
            glow_circle(cr, obj_x + (wall - obj_x) * p * ln, yy + (iy - yy) * p * ln, 16, col, 0.9 * a)
    if img > 0:
        cr.save(); cr.new_path(); rrect(cr, bx + 6, by + 6, bw - 12, bh - 12, 14); cr.clip()
        glow_circle(cr, wall, hy, bh * 0.45, (1, 1, 1), 0.08 * img * a)
        cr.translate(wall - 160 * obj_s * k * 0.6, hy); cr.scale(-k * 0.6, -k); cr.translate(-obj_x, -hy)
        draw_obj(cr, img * a * 0.85)
        cr.restore(); cr.new_path()
        cr.new_path(); cr.rectangle(wall, by + 20, 8, bh - 40); cr.set_source_rgba(*SOFT, 0.5 * a); cr.fill()

def tripod(cr, x, y, s, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-110, 0, 110):
        cr.new_path(); cr.move_to(0, 0); cr.line_to(dx, 330); cr.set_source_rgba(*WOOD_D, a); cr.set_line_width(16); cr.stroke()
    cr.restore(); cr.new_path()

def wood_camera(cr, x, y, s, a=1.0, cloth=True):
    """1839-style sliding-box camera with a brass lens, facing right. (x,y) = centre of the box."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -150, -95, 200, 190, 8); cr.set_source_rgba(*WOOD, a); cr.fill()
    cr.new_path(); rrect(cr, 30, -80, 120, 160, 8); cr.set_source_rgba(*WOOD_D, a); cr.fill()
    for yy in (-60, 0, 60):
        cr.new_path(); cr.move_to(-150, yy); cr.line_to(50, yy); cr.set_source_rgba(0, 0, 0, 0.15 * a); cr.set_line_width(3); cr.stroke()
    cr.new_path(); rrect(cr, 150, -45, 60, 90, 8); cr.set_source_rgba(*BRASS, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(212, 0); cr.scale(0.35, 1); cr.arc(0, 0, 45, 0, 6.283); cr.restore(); cr.set_source_rgba(0.15, 0.25, 0.4, a); cr.fill()
    glow_circle(cr, 214, -12, 18, (1, 1, 1), 0.6 * a)
    if cloth:
        cr.new_path(); cr.move_to(-150, -95); cr.curve_to(-230, -60, -240, 60, -200, 140); cr.line_to(-150, 95); cr.close_path(); cr.set_source_rgba(0.1, 0.1, 0.15, a); cr.fill()
    cr.restore(); cr.new_path()

def kodak_box(cr, x, y, s, a=1.0, wind=0.0):
    """1888 Kodak: small black leather box, lens on the front (facing viewer), winding key on top."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -120, -90, 240, 180, 14); cr.set_source_rgba(*LEATHER, a); cr.fill_preserve(); cr.set_source_rgba(*BRASS, 0.6 * a); cr.set_line_width(4); cr.stroke()
    rnd = random.Random(2)
    for _ in range(60):
        cr.new_path(); cr.arc(rnd.uniform(-110, 110), rnd.uniform(-80, 80), 1.6, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.08 * a); cr.fill()
    cr.new_path(); cr.arc(0, 0, 50, 0, 6.283); cr.set_source_rgba(*BRASS, a); cr.fill()
    cr.new_path(); cr.arc(0, 0, 34, 0, 6.283); cr.set_source_rgba(0.08, 0.12, 0.2, a); cr.fill()
    glow_circle(cr, -10, -10, 16, (1, 1, 1), 0.55 * a)
    cr.save(); cr.translate(70, -98); cr.rotate(wind)
    cr.new_path(); rrect(cr, -26, -10, 52, 20, 8); cr.set_source_rgba(*BRASS, a); cr.fill(); cr.restore()
    cr.new_path(); rrect(cr, -90, -104, 40, 16, 6); cr.set_source_rgba(*BRASS, a); cr.fill()
    text(cr, "KODAK", 0, 78, 26, BRASS, HEAD, alpha=a, spacing=3)
    cr.restore(); cr.new_path()

def sasson_cam(cr, x, y, s, a=1.0, t=0.0, rec=0.0):
    """1975 digital camera prototype: a boxy chassis, movie-camera lens, a cassette deck on the side, circuit boards."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -170, -110, 300, 220, 10); cr.set_source_rgba(0.55, 0.58, 0.62, a); cr.fill_preserve(); cr.set_source_rgba(0.3, 0.32, 0.36, a); cr.set_line_width(5); cr.stroke()
    for i in range(4):
        cr.new_path(); rrect(cr, -150 + i * 62, -90, 48, 120, 4); cr.set_source_rgba(0.15, 0.45, 0.25, a); cr.fill()
        for j in range(5):
            cr.new_path(); cr.rectangle(-142 + i * 62, -80 + j * 22, 32, 8); cr.set_source_rgba(0.1, 0.1, 0.1, a); cr.fill()
    cr.new_path(); rrect(cr, 130, -55, 90, 110, 10); cr.set_source_rgba(0.12, 0.12, 0.14, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(222, 0); cr.scale(0.35, 1); cr.arc(0, 0, 48, 0, 6.283); cr.restore(); cr.set_source_rgba(0.15, 0.25, 0.4, a); cr.fill()
    glow_circle(cr, 224, -14, 16, (1, 1, 1), 0.5 * a)
    # cassette
    cr.new_path(); rrect(cr, -150, 42, 170, 58, 6); cr.set_source_rgba(0.1, 0.1, 0.12, a); cr.fill()
    for cx in (-110, -20):
        cr.save(); cr.translate(cx, 71); cr.rotate(t * 6 * rec)
        cr.new_path(); cr.arc(0, 0, 18, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
        for k in range(6):
            cr.new_path(); cr.move_to(0, 0); cr.line_to(14 * math.cos(k * 1.047), 14 * math.sin(k * 1.047)); cr.set_source_rgba(0.1, 0.1, 0.12, a); cr.set_line_width(3); cr.stroke()
        cr.restore()
    if rec > 0 and (t * 2) % 1 < 0.6:
        cr.new_path(); cr.arc(100, 72, 12, 0, 6.283); cr.set_source_rgba(*RED, a); cr.fill()
    cr.restore(); cr.new_path()

def phone(cr, x, y, s, a=1.0, screen=None, back_side=False):
    """Modern smartphone, (x,y) centre, ~ 260x520 * s."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -130, -260, 260, 520, 40); cr.set_source_rgba(0.12, 0.13, 0.18, a); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.8 * a); cr.set_line_width(6); cr.stroke()
    if back_side:
        cr.new_path(); rrect(cr, -110, -240, 130, 150, 34); cr.set_source_rgba(0.2, 0.21, 0.27, a); cr.fill()
        for (cx, cy) in ((-75, -205), (-75, -125), (-15, -165)):
            cr.new_path(); cr.arc(cx, cy, 26, 0, 6.283); cr.set_source_rgba(0.05, 0.05, 0.08, a); cr.fill()
            cr.new_path(); cr.arc(cx, cy, 15, 0, 6.283); cr.set_source_rgba(0.15, 0.25, 0.45, a); cr.fill()
            glow_circle(cr, cx - 5, cy - 5, 7, (1, 1, 1), 0.6 * a)
    else:
        cr.new_path(); rrect(cr, -112, -240, 224, 480, 26)
        if screen: cr.save(); cr.clip(); screen(cr, a); cr.restore()
        else:
            g = cairo.LinearGradient(0, -240, 0, 240); g.add_color_stop_rgba(0, *CYAN, a); g.add_color_stop_rgba(1, *PINK, a); cr.set_source(g); cr.fill()
        cr.new_path(); rrect(cr, -30, -232, 60, 14, 7); cr.set_source_rgba(0, 0, 0, a); cr.fill()
    cr.restore(); cr.new_path()

def lens_shape(cr, x, y, h, a=1.0, col=CYAN):
    cr.new_path(); cr.move_to(x, y - h / 2); cr.curve_to(x + h * 0.28, y - h / 4, x + h * 0.28, y + h / 4, x, y + h / 2)
    cr.curve_to(x - h * 0.28, y + h / 4, x - h * 0.28, y - h / 4, x, y - h / 2); cr.close_path()
    cr.set_source_rgba(*col, 0.35 * a); cr.fill_preserve(); cr.set_source_rgba(*col, a); cr.set_line_width(4); cr.stroke()

def lens_rays(cr, ox, oy_top, oy_bot, lx, ly, lh, fx, t, a=1.0, n=3, focus=1.0):
    """Rays from an object (vertical arrow at ox from oy_top to oy_bot) through a lens at lx bend to meet at an
    inverted image at x=fx. focus<1 draws the sensor at a wrong distance (blurry spread)."""
    if a <= 0: return
    lens_shape(cr, lx, ly, lh, a)
    for (oy, col) in ((oy_top, AMBER), (oy_bot, PINK)):
        iy = ly - (oy - ly) * (fx - lx) / (lx - ox)
        for i in range(n):
            ly_hit = ly - lh * 0.38 + lh * 0.76 * i / max(1, n - 1)
            cr.new_path(); cr.move_to(ox, oy); cr.line_to(lx, ly_hit); cr.line_to(fx, iy)
            cr.set_source_rgba(*col, 0.75 * a); cr.set_line_width(3.5); cr.stroke()
        glow_circle(cr, fx, iy, 22, col, 0.8 * a)
    # object arrow
    cr.new_path(); cr.move_to(ox, oy_bot); cr.line_to(ox, oy_top); cr.set_source_rgba(*GREEN, a); cr.set_line_width(10); cr.stroke()
    cr.new_path(); cr.move_to(ox - 24, oy_top + 30); cr.line_to(ox, oy_top); cr.line_to(ox + 24, oy_top + 30); cr.stroke()

def aperture(cr, x, y, r, open_, t=0.0, a=1.0, blades=7):
    """Iris diaphragm: open_ 0 (tiny) .. 1 (wide)."""
    if a <= 0: return
    inner = r * (0.12 + 0.75 * open_)
    cr.save(); cr.translate(x, y)
    cr.new_path(); cr.arc(0, 0, r + 22, 0, 6.283); cr.set_source_rgba(0.1, 0.1, 0.13, a); cr.fill()
    cr.new_path(); cr.arc(0, 0, r + 22, 0, 6.283); cr.set_source_rgba(*SOFT, 0.6 * a); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.arc(0, 0, r, 0, 6.283); cr.set_source_rgba(0.22, 0.24, 0.3, a); cr.fill()
    # bright opening
    pts = []
    rot = open_ * 0.6
    for i in range(blades):
        ang = rot + i * 2 * math.pi / blades; pts.append((inner * math.cos(ang), inner * math.sin(ang)))
    cr.new_path(); cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.close_path(); cr.set_source_rgba(0.75, 0.9, 1.0, a); cr.fill()
    glow_circle(cr, 0, 0, inner * 1.2, (1, 1, 1), 0.5 * a)
    for i in range(blades):
        ang = rot + i * 2 * math.pi / blades
        p1 = pts[i]; p2 = pts[(i + 1) % blades]
        cr.new_path(); cr.move_to(*p1); cr.line_to((r) * math.cos(ang + 0.5), (r) * math.sin(ang + 0.5)); cr.set_source_rgba(0.05, 0.05, 0.07, 0.8 * a); cr.set_line_width(2.5); cr.stroke()
    cr.restore(); cr.new_path()

def photon(cr, x, y, r=12, col=AMBER, a=1.0):
    glow_circle(cr, x, y, r * 2.2, col, 0.7 * a)
    cr.new_path(); cr.arc(x, y, r * 0.5, 0, 6.283); cr.set_source_rgba(1, 1, 1, a); cr.fill()

def sensor_grid(cr, x, y, n, cell, a=1.0, fill=None, bayer=0.0, gap=4):
    """n x n photosites, top-left at (x,y). fill(i,j) -> 0..1 brightness. bayer 0..1 tints with an RGGB colour filter."""
    if a <= 0: return
    for i in range(n):
        for j in range(n):
            v = fill(i, j) if fill else 0.15
            px, py = x + j * cell, y + i * cell
            base = (v, v, v)
            if bayer > 0:
                tint = (RED if (i % 2 == 0 and j % 2 == 0) else BLUE if (i % 2 == 1 and j % 2 == 1) else GREEN)
                base = tuple(base[k] * (1 - bayer) + tint[k] * (0.35 + 0.65 * v) * bayer for k in range(3))
            cr.new_path(); rrect(cr, px + gap / 2, py + gap / 2, cell - gap, cell - gap, min(8, cell * 0.15)); cr.set_source_rgba(*base, a); cr.fill()

def film_strip(cr, x, y, w, h, a=1.0, frames=5, off=0.0, content=None):
    if a <= 0: return
    cr.save(); cr.new_path(); cr.rectangle(x, y, w, h); cr.clip()
    cr.new_path(); cr.rectangle(x, y, w, h); cr.set_source_rgba(0.28, 0.18, 0.08, a); cr.fill()
    fw = w / frames; hole = h * 0.08
    for i in range(-1, frames + 1):
        fx = x + i * fw + (off % fw)
        cr.new_path(); rrect(cr, fx + fw * 0.08, y + h * 0.18, fw * 0.84, h * 0.64, 6); cr.set_source_rgba(0.55, 0.4, 0.25, a); cr.fill()
        if content: content(cr, fx + fw * 0.08, y + h * 0.18, fw * 0.84, h * 0.64, i, a)
        for k in range(4):
            for yy in (y + h * 0.04, y + h * 0.88):
                cr.new_path(); rrect(cr, fx + k * fw / 4 + fw * 0.06, yy, fw * 0.12, hole, 3); cr.set_source_rgba(0.95, 0.92, 0.85, a); cr.fill()
    cr.restore(); cr.new_path()

def plate(cr, x, y, w, h, a=1.0, inner=None, frame=BRASS):
    """Cased photograph / silver plate. inner(cr, x, y, w, h, a) draws the picture."""
    if a <= 0: return
    cr.new_path(); rrect(cr, x - 24, y - 24, w + 48, h + 48, 18); cr.set_source_rgba(0.22, 0.08, 0.1, a); cr.fill()
    cr.new_path(); rrect(cr, x - 10, y - 10, w + 20, h + 20, 30); cr.set_source_rgba(*frame, a); cr.fill()
    cr.save(); cr.new_path(); rrect(cr, x, y, w, h, 26); cr.clip()
    g = cairo.LinearGradient(x, y, x + w, y + h); g.add_color_stop_rgba(0, 0.75, 0.77, 0.8, a); g.add_color_stop_rgba(0.5, 0.55, 0.57, 0.62, a); g.add_color_stop_rgba(1, 0.8, 0.82, 0.86, a)
    cr.set_source(g); cr.paint()
    if inner: inner(cr, x, y, w, h, a)
    cr.restore(); cr.new_path()

def sitter(cr, x, y, s, a=1.0, col=(0.25, 0.27, 0.32), brace=False):
    """Generic seated portrait silhouette (no likeness): head + shoulders, centred at head (x,y)."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.arc(0, 0, 60, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(-150, 260); cr.curve_to(-150, 120, -90, 80, 0, 80); cr.curve_to(90, 80, 150, 120, 150, 260); cr.close_path(); cr.fill()
    if brace:
        cr.new_path(); cr.move_to(70, 230); cr.line_to(70, -10); cr.curve_to(70, -50, 40, -60, 35, -30); cr.set_source_rgba(*BRASS, a); cr.set_line_width(9); cr.stroke()
    cr.restore(); cr.new_path()

def rgb_circles(cr, x, y, r, sep, a=1.0, merge=0.0):
    """Additive colour: three circles; merge 0..1 slides them together into white."""
    if a <= 0: return
    cr.save(); cr.set_operator(cairo.OPERATOR_ADD)
    d = sep * (1 - merge)
    for k, col in enumerate((RED, GREEN, BLUE)):
        ang = -math.pi / 2 + k * 2 * math.pi / 3
        cr.new_path(); cr.arc(x + d * math.cos(ang), y + d * math.sin(ang), r, 0, 6.283); cr.set_source_rgba(*col, 0.9 * a); cr.fill()
    cr.restore(); cr.new_path()

def candle(cr, x, y, s, t, a=1.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -18, -90, 36, 90, 6); cr.set_source_rgba(0.95, 0.92, 0.82, a); cr.fill()
    fl = 1 + 0.08 * math.sin(t * 13) + 0.05 * math.sin(t * 7.3)
    glow_circle(cr, 0, -120, 70 * fl, AMBER, 0.45 * a)
    cr.new_path(); cr.move_to(0, -150 * fl); cr.curve_to(18, -120, 14, -98, 0, -96); cr.curve_to(-14, -98, -18, -120, 0, -150 * fl); cr.set_source_rgba(1, 0.85, 0.35, a); cr.fill()
    cr.restore(); cr.new_path()

def eye_diagram(cr, x, y, r, t, a=1.0, open_=0.6):
    """Side-section of an eye looking left: cornea + lens at left, retina at right."""
    if a <= 0: return
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.95, 0.93, 0.92, 0.95 * a); cr.fill()
    cr.new_path(); cr.arc(x, y, r - 16, 0, 6.283); cr.set_source_rgba(0.1, 0.12, 0.22, a); cr.fill()
    cr.new_path(); cr.arc(x, y, r - 16, -1.0, 1.0); cr.set_source_rgba(*PINK, a); cr.set_line_width(14); cr.stroke()  # retina
    ih = r * (0.3 + 0.25 * open_)
    for sg in (-1, 1):
        cr.new_path(); cr.move_to(x - r + 30, y + sg * ih); cr.line_to(x - r + 30, y + sg * r * 0.75); cr.set_source_rgba(*CYAN, a); cr.set_line_width(14); cr.stroke()  # iris
    lens_shape(cr, x - r + 70, y, ih * 1.8, a, (0.8, 0.9, 1.0))
    cr.new_path(); cr.arc(x - r + 10, y, r * 0.55, math.pi * 0.62, math.pi * 1.38); cr.set_source_rgba(0.8, 0.9, 1.0, 0.8 * a); cr.set_line_width(6); cr.stroke()  # cornea

def hex_mirror(cr, x, y, s, a=1.0):
    """Gold hexagonal-segment space telescope mirror (generic)."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    R = 40; dx = R * 1.5; dy = R * math.sqrt(3)
    cells = [(0, 0)] + [(dx * c, dy * (r + (0.5 if c % 2 else 0))) for c, r in [(1, -1), (1, 0), (-1, -1), (-1, 0), (0, -1), (0, 1)]]
    cells += [(dx * c, dy * (r + (0.5 if c % 2 else 0))) for c, r in [(2, -1), (2, 0), (2, 1), (-2, -1), (-2, 0), (-2, 1), (1, -2), (1, 1), (-1, -2), (-1, 1), (0, -2), (0, 2)]]
    for (cx, cy) in cells:
        if (cx, cy) == (0, 0): continue
        cr.new_path()
        for k in range(6):
            ang = k * math.pi / 3; px, py = cx + (R - 3) * math.cos(ang), cy + (R - 3) * math.sin(ang)
            (cr.move_to if k == 0 else cr.line_to)(px, py)
        cr.close_path(); g = cairo.LinearGradient(cx - R, cy - R, cx + R, cy + R)
        g.add_color_stop_rgba(0, 1.0, 0.85, 0.4, a); g.add_color_stop_rgba(1, 0.75, 0.5, 0.12, a); cr.set_source(g); cr.fill()
    cr.restore(); cr.new_path()

def galaxy(cr, x, y, r, t, a=1.0, col=PINK, seed=1):
    rnd = random.Random(seed)
    glow_circle(cr, x, y, r * 0.5, (1, 0.95, 0.8), 0.7 * a)
    for i in range(160):
        arm = i % 2; d = rnd.uniform(0.05, 1) * r; ang = d / r * 4 + arm * math.pi + t * 0.15 + rnd.uniform(-0.3, 0.3)
        cr.new_path(); cr.arc(x + d * math.cos(ang), y + d * math.sin(ang) * 0.55, rnd.choice([1.5, 2, 3]), 0, 6.283); cr.set_source_rgba(*col, a * rnd.uniform(0.3, 0.9)); cr.fill()

def shutter_click(cr, x, y, r, p, a=1.0):
    """Flash ring for a shutter press; p = 0..1 progress."""
    if a <= 0 or p <= 0 or p >= 1: return
    cr.new_path(); cr.arc(x, y, r * (0.5 + p), 0, 6.283); cr.set_source_rgba(1, 1, 1, (1 - p) * 0.8 * a); cr.set_line_width(10); cr.stroke()
