"""Extra 16:9 scenes for Long #6 (the camera / photography). Import alone after long (overrides title for icon "camera" and count).
Blocks: obscura, alhazen, artist, silver, heliograph, legras, dprocess, boulevard, portrait, negpos, kodak, rgb, lens, aperture,
eye, ccd, sasson, bayer, phonecam, space; title icon "camera"; count (photo cloud). Drawings live in camera_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
from engine import ease_io
import cairocffi as cairo
from camera_parts import (tree, house, rooftops, obscura_box, wood_camera, tripod, kodak_box, sasson_cam, phone, lens_shape, lens_rays,
                          aperture, photon, sensor_grid, film_strip, plate, sitter, rgb_circles, candle, eye_diagram, hex_mirror, galaxy,
                          shutter_click, WOOD, WOOD_D, LEATHER, SILVER, LEAF, BARK, SKY, RED, BLUE, SEPIA)
BRASS = L.BRASS

def s_at(st, i): return st[i] if i < len(st) else 1e9
def on(t, st, i, d=0.45): return ease(prog(t, s_at(st, i) - 0.1, d))

def card(cr, x, y, w, h, a, col, num, title):
    if a <= 0: return
    cr.new_path(); rrect(cr, x, y, w, h, 24); cr.set_source_rgba(1, 1, 1, 0.07 * a); cr.fill_preserve(); cr.set_source_rgba(*col, 0.8 * a); cr.set_line_width(4); cr.stroke()
    cr.new_path(); cr.arc(x + 44, y + 44, 26, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    text(cr, str(num), x + 44, y + 57, 34, NAVY, HEAD, alpha=a)
    text(cr, title, x + w / 2, y + h - 30, 34, WHITE, HEAD, alpha=a, spacing=2)

def sun(cr, x, y, r, t, a=1.0):
    glow_circle(cr, x, y, r * 2.4, AMBER, 0.45 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(1, 0.85, 0.3, a); cr.fill()
    for k in range(12):
        ang = k * 0.5236 + t * 0.3
        cr.new_path(); cr.move_to(x + (r + 12) * math.cos(ang), y + (r + 12) * math.sin(ang)); cr.line_to(x + (r + 36) * math.cos(ang), y + (r + 36) * math.sin(ang))
        cr.set_source_rgba(1, 0.85, 0.3, 0.8 * a); cr.set_line_width(6); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

# ---------- title ----------
_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "camera": return _old_title(cr, t, st, dur, v)
    for i in range(3):
        ph = (t * 0.5 + i / 3) % 1; cr.new_path(); cr.arc(520, 520, 160 + ph * 340, 0, 6.283)
        cr.set_source_rgba(*CYAN, 0.4 * (1 - ph)); cr.set_line_width(6); cr.stroke()
    glow_circle(cr, 520, 520, 330, AMBER, 0.22)
    s = back(prog(t, 0, 0.8))
    tripod(cr, 470, 600, 1.0 * s, 1)
    wood_camera(cr, 470, 520, 1.25 * s, 1)
    p = ((t - 1.2) % 4.0) / 0.8
    if t > 1.2 and p < 1:
        cr.new_path(); cr.rectangle(0, 0, W, H); cr.set_source_rgba(1, 1, 1, 0.35 * (1 - p)); cr.fill()
    a = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1380, 440); cr.scale(a, a)
    text(cr, v["t"], 0, 0, 140, WHITE, HEAD, spacing=6); cr.restore()
    a = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1380, 560); cr.scale(a, a)
    text(cr, v["t2"], 0, 0, 62, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1380, 660, 30, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))

# ---------- ch1 ----------
def sc_obscura(cr, t, st, dur, v):
    title_block(cr, "THE CAMERA OBSCURA", 190, t, 80, AMBER)
    sun(cr, 170, 300, 50, t)
    house(cr, 600, 830, 0.8, ease(prog(t, 0.2, 0.5)))
    obscura_box(cr, 960, 330, 700, 520, 360, 830, 1.2, t, 1.0, rays=prog(t, s_at(st, 3), 2.0), img=ease(prog(t, s_at(st, 1), 1.2)))
    pill(cr, "TINY HOLE", 960, 290, 32, NAVY, AMBER, on(t, st, 0), pad=18)
    pill(cr, "DARK ROOM", 1310, 905, 32, NAVY, CYAN, on(t, st, 0), pad=18)
    if t > s_at(st, 2): banner(cr, "UPSIDE DOWN!", 1310, 290, PINK, s_at(st, 2), t, 50, rot=0)
    if t > s_at(st, 3): pill(cr, "LIGHT TRAVELS IN STRAIGHT LINES", 560, 905, 32, NAVY, GREEN, on(t, st, 3), pad=18)

def sc_alhazen(cr, t, st, dur, v):
    k = step_of(t, st)
    if k == 0:
        title_block(cr, "NOTICED LONG AGO", 190, t, 80, AMBER)
        bust(cr, 620, 540, 190 * back(prog(t, 0.1, 0.6)), 1, CYAN)
        pill(cr, "MOZI  •  CHINA", 620, 790, 40, NAVY, CYAN, ease(prog(t, 0.5, 0.4)))
        pill(cr, "MORE THAN 2,000 YEARS AGO", 620, 870, 34, NAVY, AMBER, ease(prog(t, 0.9, 0.4)))
        # small pinhole diagram
        a = ease(prog(t, 1.2, 0.5))
        cr.new_path(); cr.move_to(1200, 340); cr.line_to(1200, 500); cr.move_to(1200, 530); cr.line_to(1200, 760); cr.set_source_rgba(*SOFT, a); cr.set_line_width(10); cr.stroke()
        cr.new_path(); cr.move_to(1060, 380); cr.line_to(1500, 640); cr.move_to(1060, 680); cr.line_to(1500, 420); cr.set_source_rgba(*AMBER, 0.8 * a); cr.set_line_width(4); cr.stroke()
        cr.new_path(); cr.move_to(1060, 680); cr.line_to(1060, 380); cr.set_source_rgba(*GREEN, a); cr.set_line_width(12); cr.stroke()
        cr.new_path(); cr.move_to(1500, 420); cr.line_to(1500, 640); cr.set_source_rgba(*GREEN, a); cr.set_line_width(12); cr.stroke()
        return
    title_block(cr, "IBN AL-HAYTHAM'S CANDLES", 190, t - st[1], 76, AMBER)
    pill(cr, "CAIRO  •  AROUND 1000 AD", W / 2, 285, 34, NAVY, CYAN, ease(prog(t, st[1], 0.4)))
    wall_x, hole = 1000, (1000, 560)
    cr.new_path(); cr.move_to(wall_x, 360); cr.line_to(wall_x, 545); cr.move_to(wall_x, 575); cr.line_to(wall_x, 860); cr.set_source_rgba(*SOFT, 1); cr.set_line_width(14); cr.stroke()
    cr.new_path(); rrect(cr, wall_x + 10, 360, 640, 500, 10); cr.set_source_rgba(0.03, 0.03, 0.06, 0.9); cr.fill()
    cr.new_path(); cr.rectangle(1600, 380, 14, 460); cr.set_source_rgba(*SOFT, 0.5); cr.fill()
    covered = 1 if k >= 2 else -1
    cols = [AMBER, PINK, CYAN]
    for i, cy in enumerate((430, 560, 690)):
        cx = 520
        lit = not (i == covered)
        candle(cr, cx, cy + 60, 0.8, t + i, 1.0 if lit else 0.25)
        fy = cy - 40
        iy = hole[1] - (fy - hole[1]) * (1600 - hole[0]) / (hole[0] - cx)
        if lit:
            cr.new_path(); cr.move_to(cx, fy); cr.line_to(1600, iy); cr.set_source_rgba(*cols[i], 0.6); cr.set_line_width(4); cr.stroke()
            glow_circle(cr, 1590, iy, 50, cols[i], 0.9)
        else:
            cr.new_path(); rrect(cr, cx - 70, cy - 120, 140, 200, 16); cr.set_source_rgba(0.3, 0.3, 0.38, 1); cr.fill()
            pill(cr, "COVERED", cx, cy - 20, 28, NAVY, PINK, ease(prog(t, st[2], 0.4)), pad=14)
            cr.new_path(); cr.arc(1590, iy, 40, 0, 6.283); cr.set_source_rgba(*PINK, 0.8); cr.set_line_width(4); cr.set_dash([10, 8]); cr.stroke(); cr.set_dash([])
    if k >= 2: pill(cr, "BOOK OF OPTICS", W / 2, 920, 36, NAVY, GREEN, ease(prog(t, st[2] + 1.5, 0.4)))

def sc_artist(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "A BOX FOR ARTISTS", 190, t, 80, AMBER)
    if k == 0:
        # pinhole vs lens comparison
        for i, (lab, lens, col) in enumerate((("PINHOLE: DIM", False, PINK), ("LENS: BRIGHT + SHARP", True, GREEN))):
            x = 560 + i * 800; a = ease(prog(t, 0.3 + i * 1.5, 0.5))
            cr.new_path(); rrect(cr, x - 300, 330, 600, 420, 20); cr.set_source_rgba(0.03, 0.03, 0.06, a); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.5 * a); cr.set_line_width(4); cr.stroke()
            cr.save(); cr.new_path(); rrect(cr, x - 290, 340, 580, 400, 16); cr.clip()
            house(cr, x, 640, 1.3, a * (0.95 if lens else 0.3))
            tree(cr, x - 200, 720, 0.9, a * (0.95 if lens else 0.3))
            cr.restore()
            if not lens:
                cr.new_path(); rrect(cr, x - 290, 340, 580, 400, 16); cr.set_source_rgba(0.05, 0.05, 0.1, 0.35 * a); cr.fill()
            pill(cr, lab, x, 820, 36, NAVY, col, a)
        return
    lt = t - st[1]
    # portable camera obscura: lens at left, 45-degree mirror, image up on glass, artist's pencil
    bx, by = 650, 420; a = ease(prog(lt, 0, 0.5))
    tree(cr, 260, 820, 1.1, a)
    cr.new_path(); rrect(cr, bx, by, 620, 330, 12); cr.set_source_rgba(*WOOD, a); cr.fill()
    cr.new_path(); rrect(cr, bx - 70, by + 110, 80, 110, 10); cr.set_source_rgba(*WOOD_D, a); cr.fill()
    lens_shape(cr, bx - 75, by + 165, 100, a)
    cr.new_path(); cr.move_to(bx + 360, by + 320); cr.line_to(bx + 600, by + 20); cr.set_source_rgba(0.8, 0.9, 1.0, a); cr.set_line_width(10); cr.stroke()
    pill(cr, "MIRROR", bx + 470, by + 250, 26, NAVY, CYAN, a, pad=14)
    # light path
    cr.new_path(); cr.move_to(260, 600); cr.line_to(bx - 75, by + 165); cr.line_to(bx + 480, by + 170); cr.line_to(bx + 480, by - 20)
    cr.set_source_rgba(*AMBER, 0.85 * a); cr.set_line_width(5); cr.stroke()
    # glass on top with image
    cr.new_path(); rrect(cr, bx + 300, by - 40, 320, 34, 6); cr.set_source_rgba(0.7, 0.85, 1.0, 0.6 * a); cr.fill()
    cr.save(); cr.translate(bx + 460, by - 42); cr.scale(0.25, -0.12); tree(cr, 0, 0, 1.0, a); cr.restore()
    pill(cr, "GLASS", bx + 230, by - 25, 26, NAVY, AMBER, a, pad=14)
    if k >= 2:
        b = ease(prog(t, st[2], 0.5))
        px = bx + 400 + 90 * math.sin(t * 2.5); py = by - 60 - 10 * math.sin(t * 5)
        cr.new_path(); cr.move_to(px, py); cr.line_to(px + 80, py - 140); cr.set_source_rgba(*AMBER, b); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        pill(cr, "TRACE IT... BUT IT WON'T STAY", W / 2, 900, 38, NAVY, PINK, b)

# ---------- ch2 ----------
def sc_silver(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "SILVER SALTS + LIGHT", 190, t, 80, AMBER)
    if k <= 1:
        # jar/plate of crystals with stencil, sun darkening exposed half
        sun(cr, 330, 360, 60, t)
        dark = ease(prog(t, 1.0, 3.0))
        rnd = random.Random(3)
        for i in range(14):
            for j in range(9):
                x = 760 + i * 62; y = 330 + j * 62
                exposed = i < 7
                v_ = 0.9 - (0.75 * dark if exposed else 0) + rnd.uniform(-0.05, 0.05)
                cr.new_path(); cr.save(); cr.translate(x, y); cr.rotate(rnd.uniform(0, 1))
                cr.rectangle(-22, -22, 44, 44); cr.restore(); cr.set_source_rgba(v_, v_, v_ * 0.97, 1); cr.fill()
        cr.new_path(); cr.rectangle(1190, 290, 470, 600); cr.set_source_rgba(0.05, 0.05, 0.1, 0.55); cr.fill()
        pill(cr, "IN SHADOW: STAYS PALE", 1425, 920, 34, NAVY, SOFT, 1)
        for r in range(5):
            p = (t * 0.6 + r / 5) % 1
            photon(cr, 380 + (900 - 380) * p, 400 + r * 90 * p, 12, AMBER, 1 - p * 0.5)
        pill(cr, "IN LIGHT: DARKENS", 975, 920, 34, NAVY, AMBER, ease(prog(t, 1.2, 0.4)))
        if k == 1:
            # zoom bubble: photon breaks compound, silver speck
            lt = t - st[1]; a = ease(prog(lt, 0, 0.4))
            cr.new_path(); cr.arc(450, 680, 190, 0, 6.283); cr.set_source_rgba(0.06, 0.08, 0.2, 0.95 * a); cr.fill_preserve(); cr.set_source_rgba(*CYAN, a); cr.set_line_width(5); cr.stroke()
            sp = ease(prog(lt, 1.0, 1.0))
            cr.new_path(); cr.arc(420 - 40 * sp, 690, 46, 0, 6.283); cr.set_source_rgba(*SILVER, a); cr.fill()
            text(cr, "Ag", 420 - 40 * sp, 705, 34, NAVY, HEAD, alpha=a)
            cr.new_path(); cr.arc(500 + 50 * sp, 690, 40, 0, 6.283); cr.set_source_rgba(*GREEN, a); cr.fill()
            text(cr, "salt", 500 + 50 * sp, 702, 26, NAVY, alpha=a)
            pp = prog(lt, 0.2, 0.8)
            if pp < 1: photon(cr, 300 + 160 * pp, 540 + 140 * pp, 14, AMBER, a)
            if sp > 0.5: pill(cr, "DARK SILVER SPECK", 450, 830, 28, NAVY, AMBER, a, pad=14)
        return
    lt = t - st[2]
    # Wedgwood: leaf silhouette on paper
    a = ease(prog(lt, 0, 0.5))
    cr.new_path(); rrect(cr, 610, 300, 700, 560, 12); cr.set_source_rgba(0.25, 0.2, 0.15, a); cr.fill()
    cr.save(); cr.translate(960, 590); cr.rotate(-0.4)
    cr.new_path(); cr.move_to(0, -230); cr.curve_to(170, -120, 150, 120, 0, 230); cr.curve_to(-150, 120, -170, -120, 0, -230); cr.set_source_rgba(0.95, 0.92, 0.85, a); cr.fill()
    cr.new_path(); cr.move_to(0, -220); cr.line_to(0, 300); cr.set_source_rgba(0.25, 0.2, 0.15, a); cr.set_line_width(8); cr.stroke()
    for i in range(5):
        y = -150 + i * 70
        for sg in (-1, 1):
            cr.new_path(); cr.move_to(0, y); cr.line_to(sg * 100, y - 60); cr.set_line_width(5); cr.stroke()
    cr.restore()
    pill(cr, "THOMAS WEDGWOOD  •  AROUND 1800", W / 2, 920, 34, NAVY, CYAN, a)

# ---------- ch3 ----------
def sc_heliograph(cr, t, st, dur, v):
    title_block(cr, "HELIOGRAPHY: SUN DRAWING", 180, t, 76, AMBER)
    labs = [("COAT WITH BITUMEN", AMBER), ("LIGHT HARDENS IT", CYAN), ("WASH AWAY THE SOFT", PINK), ("A LASTING IMAGE", GREEN)]
    for i, (lab, col) in enumerate(labs):
        a = on(t, st, i)
        x = 90 + i * 445; y = 280
        card(cr, x, y, 405, 560, a, col, i + 1, lab)
        if a <= 0: continue
        px, py, pw, ph = x + 52, y + 120, 300, 300
        cr.new_path(); rrect(cr, px, py, pw, ph, 8); cr.set_source_rgba(0.62, 0.64, 0.68, a); cr.fill()  # pewter
        if i == 0:
            cov = ease(prog(t, s_at(st, 0) + 0.3, 1.5))
            cr.new_path(); rrect(cr, px, py, pw * cov, ph, 8); cr.set_source_rgba(0.25, 0.18, 0.1, 0.9 * a); cr.fill()
            cr.new_path(); cr.rectangle(px + pw * cov - 8, py - 20, 16, ph + 40); cr.set_source_rgba(*SOFT, a); cr.fill()
        elif i == 1:
            cr.new_path(); rrect(cr, px, py, pw, ph, 8); cr.set_source_rgba(0.25, 0.18, 0.1, 0.9 * a); cr.fill()
            hard = ease(prog(t, s_at(st, 1) + 0.5, 2.0))
            for (rx, ry, rw, rh) in ((0, 0, 1, 0.35), (0.55, 0.35, 0.45, 0.25)):
                cr.new_path(); cr.rectangle(px + rx * pw, py + ry * ph, rw * pw, rh * ph); cr.set_source_rgba(0.75, 0.68, 0.5, hard * a); cr.fill()
            for r in range(4):
                p = (t * 0.7 + r / 4) % 1
                photon(cr, px + 40 + r * 70, py - 60 + 100 * p, 9, AMBER, a * (1 - p))
        elif i == 2:
            wash = ease(prog(t, s_at(st, 2) + 0.4, 2.0))
            cr.new_path(); cr.rectangle(px, py + 0.35 * ph, pw, 0.65 * ph); cr.set_source_rgba(0.25, 0.18, 0.1, 0.9 * a * (1 - wash)); cr.fill()
            for (rx, ry, rw, rh) in ((0, 0, 1, 0.35), (0.55, 0.35, 0.45, 0.25)):
                cr.new_path(); cr.rectangle(px + rx * pw, py + ry * ph, rw * pw, rh * ph); cr.set_source_rgba(0.75, 0.68, 0.5, a); cr.fill()
            for d in range(6):
                p = (t * 0.9 + d / 6) % 1
                cr.new_path(); cr.arc(px + 30 + d * 48, py + ph * p, 8, 0, 6.283); cr.set_source_rgba(0.7, 0.55, 0.9, 0.7 * a * (1 - wash * 0.7)); cr.fill()
        else:
            rooftops(cr, px, py, pw, ph, a, 1.0)
            glow_circle(cr, px + pw / 2, py + ph / 2, 200, GREEN, 0.15 * a)

def sc_legras(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE VIEW FROM THE WINDOW", 180, t, 76, AMBER)
    if k <= 1:
        # window frame with rooftops and a camera on the sill
        cr.new_path(); rrect(cr, 900, 280, 760, 600, 16); cr.set_source_rgba(0.75, 0.85, 1.0, 0.25); cr.fill()
        rooftops(cr, 920, 300, 720, 560, 1, 1.0, (0.65, 0.72, 0.85))
        cr.new_path(); rrect(cr, 900, 280, 760, 600, 16); cr.set_source_rgba(*WOOD, 1); cr.set_line_width(22); cr.stroke()
        cr.new_path(); cr.move_to(1280, 280); cr.line_to(1280, 880); cr.move_to(900, 580); cr.line_to(1660, 580); cr.set_line_width(14); cr.stroke()
        wood_camera(cr, 600, 640, 1.05, 1)
        cr.new_path(); cr.rectangle(300, 760, 620, 30); cr.set_source_rgba(*WOOD_D, 1); cr.fill()
        pill(cr, "LE GRAS, FRANCE  •  1826–27", 600, 860, 32, NAVY, CYAN, ease(prog(t, 0.6, 0.4)))
        if k == 1:
            lt = t - st[1]
            sp = (lt * 0.25) % 1
            sx = 950 + 660 * sp; sy = 340 - 60 * math.sin(math.pi * sp)
            sun(cr, sx, sy, 34, t, 0.9)
            hrs = int(min(8, lt * 1.6))
            text(cr, f"{max(1, hrs)} HOUR{'S' if hrs > 1 else ''}..." if hrs < 8 else "8 HOURS... OR DAYS?", 600, 360, 60, WHITE, HEAD, spacing=3, alpha=ease(prog(lt, 0, 0.4)))
            pill(cr, "SUN ON BOTH SIDES", 600, 440, 32, NAVY, AMBER, ease(prog(lt, 2.5, 0.4)))
        return
    lt = t - st[2]; dv = ease(prog(lt, 0.2, 2.5))
    plate(cr, 560, 270, 800, 560, 1, lambda cr, x, y, w, h, a: rooftops(cr, x, y, w, h, a * (0.3 + 0.7 * dv), 0.3 + 0.7 * dv))
    banner(cr, "OLDEST SURVIVING CAMERA PHOTOGRAPH", W / 2, 900, GREEN, st[2] + 1.2, t, 46, rot=0)

# ---------- ch4 ----------
def sc_dprocess(cr, t, st, dur, v):
    title_block(cr, "HOW A DAGUERREOTYPE WAS MADE", 180, t, 72, AMBER)
    labs = [("SILVER + IODINE", AMBER), ("EXPOSE: HIDDEN IMAGE", CYAN), ("MERCURY VAPOUR", PINK), ("FIX WITH SALT", GREEN)]
    for i, (lab, col) in enumerate(labs):
        a = on(t, st, i)
        x = 90 + i * 445; y = 280
        card(cr, x, y, 405, 560, a, col, i + 1, lab)
        if a <= 0: continue
        px, py, pw, ph = x + 62, y + 110, 280, 320
        def portrait(cr, xx, yy, ww, hh, al, vis=1.0):
            sitter(cr, xx + ww / 2, yy + hh * 0.4, 0.75, al * vis, (0.3, 0.32, 0.38))
        if i == 0:
            plate(cr, px, py, pw, ph, a)
            for f in range(5):
                p = (t * 0.5 + f / 5) % 1
                glow_circle(cr, px + 40 + f * 50, py + ph - ph * p, 26, (0.75, 0.45, 0.9), 0.6 * a * (1 - p))
        elif i == 1:
            plate(cr, px, py, pw, ph, a)
            text(cr, "?", px + pw / 2, py + ph / 2 + 40, 120, (0.4, 0.42, 0.5), HEAD, alpha=a * 0.7)
            text(cr, "LATENT IMAGE", px + pw / 2, py + ph + 40, 26, SOFT, alpha=a)
        elif i == 2:
            appear = ease(prog(t, s_at(st, 2) + 0.6, 2.0))
            plate(cr, px, py, pw, ph, a, lambda cr, xx, yy, ww, hh, al: portrait(cr, xx, yy, ww, hh, al, appear))
            for f in range(5):
                p = (t * 0.4 + f / 5) % 1
                glow_circle(cr, px + 40 + f * 50, py + ph + 40 - 120 * p, 22, SILVER, 0.5 * a * (1 - p))
            text(cr, "POISONOUS!", px + pw / 2, py + ph + 40, 26, PINK, HEAD, alpha=a, spacing=2)
        else:
            plate(cr, px, py, pw, ph, a, lambda cr, xx, yy, ww, hh, al: portrait(cr, xx, yy, ww, hh, al))
            text(cr, "PERMANENT", px + pw / 2, py + ph + 40, 26, GREEN, HEAD, alpha=a, spacing=2)

def person_fig(cr, x, y, s, a, col=(0.15, 0.16, 0.2), walk=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.new_path(); cr.arc(0, -150, 18, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(0, -130); cr.line_to(0, -60); cr.set_line_width(16); cr.stroke()
    sw = 20 * math.sin(walk)
    cr.new_path(); cr.move_to(0, -60); cr.line_to(-sw, 0); cr.move_to(0, -60); cr.line_to(sw, 0); cr.set_line_width(12); cr.stroke()
    cr.new_path(); cr.move_to(0, -120); cr.line_to(sw, -75); cr.move_to(0, -120); cr.line_to(-sw, -75); cr.set_line_width(10); cr.stroke()
    cr.restore(); cr.new_path()

def sc_boulevard(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "BOULEVARD DU TEMPLE, 1838", 180, t, 72, AMBER)
    x0, y0, w, h = 260, 260, 1400, 640
    cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 20); cr.clip()
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgb(0, 0.82, 0.78, 0.68); g.add_color_stop_rgb(1, 0.55, 0.48, 0.38); cr.set_source(g); cr.paint()
    # buildings
    for i in range(6):
        bx = x0 + 30 + i * 230; bh = 280 + (i * 53) % 120
        cr.new_path(); cr.rectangle(bx, y0 + 380 - bh, 210, bh); cr.set_source_rgb(0.45 - i % 2 * 0.06, 0.4, 0.33); cr.fill()
        for r in range(3):
            for c in range(4):
                cr.new_path(); cr.rectangle(bx + 18 + c * 48, y0 + 410 - bh + r * 70, 26, 40); cr.set_source_rgb(0.3, 0.27, 0.22); cr.fill()
    # trees along the boulevard
    for i in range(7):
        tree(cr, x0 + 80 + i * 210, y0 + 520, 0.5, 1, (0.35, 0.33, 0.25))
    cr.new_path(); cr.rectangle(x0, y0 + 520, w, h - 520); cr.set_source_rgb(0.68, 0.62, 0.5); cr.fill()
    # moving people / carriages fade when k>=1
    fade = 1 - ease(prog(t, s_at(st, 1), 1.5))
    for i in range(7):
        px = x0 + ((t * (90 + i * 25) + i * 260) % (w + 200)) - 100
        person_fig(cr, px, y0 + 610 + (i % 3) * 12, 0.8, 0.85 * fade, walk=t * 6 + i)
    for i in range(2):
        cx_ = x0 + ((t * 160 + i * 700) % (w + 300)) - 150
        cr.new_path(); rrect(cr, cx_, y0 + 500, 170, 90, 12); cr.set_source_rgba(0.2, 0.15, 0.1, 0.85 * fade); cr.fill()
        for wx in (cx_ + 30, cx_ + 140):
            cr.new_path(); cr.arc(wx, y0 + 600, 26, 0, 6.283); cr.set_source_rgba(0.15, 0.1, 0.08, 0.85 * fade); cr.set_line_width(7); cr.stroke()
    # the man having his boots polished (stands still)
    mx, my = x0 + 330, y0 + 625
    person_fig(cr, mx, my, 0.85, 1.0)
    cr.new_path(); cr.arc(mx + 38, my - 20, 16, 0, 6.283); cr.set_source_rgba(0.15, 0.16, 0.2, 1); cr.fill()
    cr.new_path(); rrect(cr, mx + 22, my - 60, 34, 40, 6); cr.fill()
    cr.restore()
    cr.new_path(); rrect(cr, x0, y0, w, h, 20); cr.set_source_rgba(*BRASS, 1); cr.set_line_width(8); cr.stroke()
    if k >= 1: pill(cr, "SEVERAL MINUTES: MOVERS VANISH", 1130, 330, 32, NAVY, CYAN, on(t, st, 1), pad=18)
    if k >= 2:
        a = ease(prog(t, st[2], 0.5)); pr = 1 + 0.06 * math.sin(t * 5)
        cr.new_path(); cr.arc(mx + 15, my - 70, 110 * pr, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.set_line_width(8); cr.stroke()
        pill(cr, "STOOD STILL!", mx + 15, my - 210, 34, NAVY, AMBER, a)
        banner(cr, "PROBABLY THE FIRST PERSON IN A PHOTO", 1200, 830, GREEN, st[2] + 1.0, t, 38, rot=0)

def sc_portrait(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "PORTRAIT STUDIOS", 180, t, 80, AMBER)
    tripod(cr, 520, 560, 0.9, 1); wood_camera(cr, 520, 480, 0.9, 1)
    # sitter in chair
    cr.new_path(); rrect(cr, 1150, 520, 260, 340, 20); cr.set_source_rgba(0.45, 0.15, 0.15, 1); cr.fill()
    sitter(cr, 1280, 430, 1.05, 1, (0.85, 0.82, 0.78), brace=True)
    pill(cr, "HEAD BRACE", 1520, 420, 30, NAVY, AMBER, ease(prog(t, 1.5, 0.4)), pad=16)
    sec = min(60, max(0, t - 0.5) * 6)
    cx, cy = 860, 730
    cr.new_path(); cr.arc(cx, cy, 80, 0, 6.283); cr.set_source_rgba(0.05, 0.08, 0.2, 0.95); cr.fill_preserve(); cr.set_source_rgba(*SOFT, 0.6); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.arc(cx, cy, 64, -math.pi / 2, -math.pi / 2 + 6.283 * sec / 60); cr.set_source_rgba(*AMBER, 1); cr.set_line_width(12); cr.stroke()
    text(cr, "HOLD STILL", cx, cy + 10, 24, WHITE, HEAD, spacing=1)
    if k >= 1: banner(cr, "EACH ONE UNIQUE: NO COPIES", W / 2, 880, PINK, st[1], t, 44, rot=0)

# ---------- ch5 ----------
def lattice(cr, x, y, w, h, a, neg=False):
    bright = (0.95, 0.93, 0.88); dark = (0.18, 0.15, 0.12)
    bg, fg = (dark, bright) if neg else (bright, dark)
    cr.new_path(); cr.rectangle(x, y, w, h); cr.set_source_rgba(*bg, a); cr.fill()
    cr.new_path(); cr.rectangle(x, y, w, h); cr.set_source_rgba(*fg, a); cr.set_line_width(12); cr.stroke()
    for i in range(1, 4):
        cr.new_path(); cr.move_to(x + w * i / 4, y); cr.line_to(x + w * i / 4, y + h); cr.set_source_rgba(*fg, a); cr.set_line_width(6); cr.stroke()
    for j in range(1, 5):
        cr.new_path(); cr.move_to(x, y + h * j / 5); cr.line_to(x + w, y + h * j / 5); cr.set_source_rgba(*fg, a); cr.set_line_width(6); cr.stroke()
    cr.new_path(); cr.move_to(x, y); cr.curve_to(x + w * 0.2, y - h * 0.25, x + w * 0.8, y - h * 0.25, x + w, y); cr.set_source_rgba(*fg, a); cr.set_line_width(10); cr.stroke()

def sc_negpos(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "NEGATIVE → POSITIVE", 180, t, 80, AMBER)
    a0 = ease(prog(t, 0.2, 0.5))
    lattice(cr, 260, 380, 300, 380, a0, neg=True)
    pill(cr, "NEGATIVE", 410, 860, 34, NAVY, CYAN, a0)
    text(cr, "Lacock Abbey window, 1835", 410, 920, 30, SOFT, alpha=a0)
    if k >= 1:
        lt = t - st[1]; a = ease(prog(lt, 0, 0.5))
        sun(cr, 120, 570, 34, t, a)
        for r in range(4):
            p = (t * 0.7 + r / 4) % 1
            photon(cr, 170 + 900 * p, 480 + r * 60, 10, AMBER, a * (1 - p) * 0.9)
        dev = ease(prog(lt, 1.0, 2.0))
        lattice(cr, 860, 380, 300, 380, a * dev)
        cr.new_path(); cr.rectangle(860, 380, 300, 380); cr.set_source_rgba(0.95, 0.93, 0.88, a * (1 - dev)); cr.fill()
        pill(cr, "POSITIVE PRINT", 1010, 860, 34, NAVY, GREEN, a)
    if k >= 2:
        lt = t - st[2]
        for i in range(5):
            b = back(prog(lt, 0.3 + i * 0.4, 0.5))
            if b <= 0: continue
            cr.save(); cr.translate(1420 + i * 70, 420 + i * 60); cr.rotate(-0.15 + i * 0.07); cr.scale(0.45 * b, 0.45 * b)
            lattice(cr, -150, -190, 300, 380, 1); cr.restore()
        banner(cr, "COPIES WITHOUT LIMIT", 1560, 900, AMBER, st[2] + 2.2, t, 40, rot=0)

# ---------- ch6 ----------
def sc_kodak(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE KODAK, 1888", 180, t, 80, AMBER)
    if k == 0:
        kodak_box(cr, 520, 540, 1.9 * back(prog(t, 0.1, 0.6)), 1, wind=t * 2)
        film_strip(cr, 900, 430, 860, 200, ease(prog(t, 0.8, 0.5)), frames=4, off=t * 100,
                   content=lambda cr, x, y, w, h, i, a: (cr.new_path(), cr.arc(x + w / 2, y + h / 2, h * 0.42, 0, 6.283), cr.set_source_rgba(0.9, 0.85, 0.7, a * 0.8), cr.fill()))
        n = min(100, int(max(0, t - 0.8) * 25))
        text(cr, f"{n} ROUND PICTURES", 1330, 740, 60, WHITE, HEAD, spacing=3)
        pill(cr, "$25", 1330, 830, 44, NAVY, AMBER, ease(prog(t, 2.0, 0.4)))
        return
    # mail loop
    lt = t - st[1]
    pts = [(420, 560), (1500, 560)]
    bust(cr, 420, 560, 120, 1, CYAN); text(cr, "YOU", 420, 740, 40, CYAN, HEAD, spacing=2)
    cr.new_path(); cr.move_to(1380, 660); cr.line_to(1380, 470); cr.line_to(1450, 420); cr.line_to(1520, 470); cr.line_to(1520, 420); cr.line_to(1580, 470); cr.line_to(1580, 660); cr.close_path()
    cr.set_source_rgba(*SOFT, 1); cr.fill(); text(cr, "KODAK FACTORY", 1480, 740, 36, PINK, HEAD, spacing=2)
    cr.new_path(); cr.arc(960, 560, 420, math.pi * 1.05, math.pi * 1.95); cr.set_source_rgba(*AMBER, 0.6); cr.set_line_width(5); cr.set_dash([16, 12]); cr.stroke()
    cr.new_path(); cr.arc(960, 560, 420, math.pi * 0.05, math.pi * 0.95); cr.set_source_rgba(*GREEN, 0.6); cr.stroke(); cr.set_dash([])
    ph = (lt * 0.25) % 1; ang = math.pi + ph * 2 * math.pi
    kodak_box(cr, 960 + 420 * math.cos(ang), 560 + 420 * math.sin(ang) * 0.75, 0.45, 1)
    pill(cr, "MAIL THE CAMERA", 960, 240, 30, NAVY, AMBER, 1, pad=16)
    pill(cr, "PRINTS + RELOADED CAMERA", 960, 900, 30, NAVY, GREEN, 1, pad=16)
    if k >= 2:
        b = back(prog(t, st[2], 0.5)); cr.save(); cr.translate(W / 2, 560); cr.scale(b, b)
        rrect(cr, -560, -110, 1120, 200, 30); cr.set_source_rgba(0.04, 0.06, 0.16, 0.95); cr.fill()
        text(cr, "\"YOU PRESS THE BUTTON,", 0, -18, 64, WHITE, HEAD, spacing=2)
        text(cr, "WE DO THE REST.\"", 0, 62, 64, AMBER, HEAD, spacing=2); cr.restore()

# ---------- ch7 ----------
def tartan(cr, x, y, w, h, a, mode="colour"):
    cr.save(); cr.new_path(); cr.rectangle(x, y, w, h); cr.clip()
    base = {"colour": (0.1, 0.3, 0.2), "r": (0.25,) * 3, "g": (0.5,) * 3, "b": (0.3,) * 3}[mode]
    cr.new_path(); cr.rectangle(x, y, w, h); cr.set_source_rgba(*base, a); cr.fill()
    stripes = [(RED, 0.08, 40), (BLUE, 0.3, 30), (AMBER, 0.5, 14), (RED, 0.7, 40), (BLUE, 0.9, 24)]
    for col, f, sw in stripes:
        if mode == "colour": c = col
        else:
            ch = {"r": 0, "g": 1, "b": 2}[mode]; vv = 0.2 + 0.75 * col[ch]; c = (vv, vv, vv)
        cr.new_path(); cr.rectangle(x + w * f - sw / 2, y, sw, h); cr.set_source_rgba(*c, 0.85 * a); cr.fill()
        cr.new_path(); cr.rectangle(x, y + h * f - sw / 2, w, sw); cr.set_source_rgba(*c, 0.7 * a); cr.fill()
    cr.restore(); cr.new_path()

def sc_rgb(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "CATCHING COLOUR", 180, t, 80, AMBER)
    if k == 0:
        for i in range(3):
            a = ease(prog(t, 0.3 + i * 0.4, 0.4))
            plate(cr, 330 + i * 480, 360, 300, 380, a, lambda cr, x, y, w, h, al: (sitter(cr, x + w / 2, y + h * 0.4, 0.75, al, (0.35, 0.3, 0.25)),), frame=(0.5, 0.4, 0.3))
        pill(cr, "BLACK & WHITE, BROWN OR SILVER", W / 2, 880, 36, NAVY, CYAN, ease(prog(t, 1.2, 0.4)))
        return
    if k <= 2:
        pill(cr, "MAXWELL & SUTTON  •  1861", W / 2, 270, 34, NAVY, CYAN, 1)
        cols = [(RED, "r", "RED FILTER"), (GREEN, "g", "GREEN FILTER"), (BLUE, "b", "BLUE FILTER")]
        merge = ease(prog(t, s_at(st, 2) + 0.3, 1.8)) if k >= 2 else 0
        for i, (col, m, lab) in enumerate(cols):
            a = ease(prog(t, st[1] + 0.4 + i * 0.6, 0.5))
            x = 330 + i * 480; xm = x + (810 - x) * merge
            cr.save(); cr.set_operator(cairo.OPERATOR_ADD if merge > 0 else cairo.OPERATOR_OVER)
            tartan(cr, xm, 380, 300, 300, a * (1 - merge * 0.6), m)
            cr.new_path(); cr.rectangle(xm, 380, 300, 300); cr.set_source_rgba(*col, 0.35 * a * (1 - merge)); cr.fill()
            cr.restore()
            if merge < 0.5: pill(cr, lab, x + 150, 740, 30, NAVY, col, a * (1 - merge * 2), pad=16)
        if merge > 0.6:
            tartan(cr, 810, 380, 300, 300, ease(prog(merge, 0.6, 0.4)))
            banner(cr, "THE FIRST COLOUR PHOTO", W / 2, 820, GREEN, s_at(st, 2) + 2.0, t, 46, rot=0)
        return
    lt = t - st[3]
    eye_diagram(cr, 520, 560, 220, t, ease(prog(lt, 0, 0.5)))
    rgb_circles(cr, 1300, 560, 170, 120, ease(prog(lt, 0.4, 0.5)), merge=0.25 + 0.2 * math.sin(t))
    pill(cr, "3 KINDS OF COLOUR CELLS", 520, 860, 32, NAVY, PINK, ease(prog(lt, 0.3, 0.4)), pad=18)
    pill(cr, "RED + GREEN + BLUE", 1300, 860, 32, NAVY, CYAN, ease(prog(lt, 0.8, 0.4)), pad=18)

# ---------- ch8 ----------
def sc_lens(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "HOW A LENS MAKES A PICTURE", 180, t, 76, AMBER)
    a = ease(prog(t, 0.2, 0.6))
    if k == 2:
        fx = 1500 + 160 * math.sin((t - st[2]) * 1.2) * max(0, 1 - (t - st[2]) / 5)
    else:
        fx = 1500
    lens_rays(cr, 360, 360, 760, 900, 560, 380, 1500, t, a, n=3 if k >= 1 else 1)
    # sensor at fx
    blur = abs(fx - 1500) / 160
    cr.new_path(); rrect(cr, fx - 14, 330, 28, 460, 8); cr.set_source_rgba(*GREEN, a); cr.fill()
    pill(cr, "SENSOR", fx, 830, 30, NAVY, GREEN, a, pad=16)
    pill(cr, "OBJECT", 360, 830, 30, NAVY, CYAN, a, pad=16)
    pill(cr, "LENS", 900, 300, 30, NAVY, CYAN, a, pad=16)
    if k >= 1: pill(cr, "GLASS SLOWS + BENDS LIGHT", 900, 880, 32, NAVY, AMBER, on(t, st, 1), pad=18)
    if k >= 2:
        sharp = "SHARP!" if blur < 0.15 else "BLURRY"
        pill(cr, "FOCUS: " + sharp, fx, 260, 34, NAVY, GREEN if blur < 0.15 else PINK, 1)

def sc_aperture(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "APERTURE AND SHUTTER", 180, t, 80, AMBER)
    if k <= 1:
        op = 0.85 if k == 0 else 0.5 + 0.45 * math.sin((t - st[1]) * 1.1)
        aperture(cr, 620, 560, 230, op, t, ease(prog(t, 0.2, 0.5)))
        if k == 1:
            wide = op > 0.5
            # background blur illustration
            for i in range(5):
                cr.new_path(); cr.arc(1200 + i * 110, 470 + (i % 2) * 70, 40 + 30 * (op if wide else 0.2), 0, 6.283)
                cr.set_source_rgba(*(AMBER if i % 2 else CYAN), 0.25 + 0.4 * (1 - op)); cr.fill()
            tree(cr, 1420, 760, 0.8, 1)
            pill(cr, "WIDE: MORE LIGHT, SOFT BACKGROUND" if wide else "SMALL: LESS LIGHT, MORE IN FOCUS", 1420, 860, 30, NAVY, GREEN if wide else AMBER, 1, pad=16)
        else:
            pill(cr, "THIN METAL BLADES", 1300, 560, 40, NAVY, CYAN, ease(prog(t, 0.8, 0.4)))
        return
    lt = t - st[2]
    # shutter: curtain sweeping + speeds
    speeds = ["10 s", "1 s", "1/60 s", "1/1000 s", "1/4000 s"]
    i = min(4, int(lt / 1.4))
    for j, s_ in enumerate(speeds):
        pill(cr, s_, 300 + j * 330, 300, 40 if j == i else 32, NAVY, AMBER if j == i else SOFT, 1 if j <= i else 0.35, pad=18)
    # hummingbird with frozen/blurred wings
    bx, by = 960, 620
    cr.new_path(); cr.save(); cr.translate(bx, by); cr.scale(1.4, 0.8); cr.arc(0, 0, 60, 0, 6.283); cr.restore(); cr.set_source_rgb(0.2, 0.75, 0.55); cr.fill()
    cr.new_path(); cr.arc(bx + 80, by - 20, 32, 0, 6.283); cr.set_source_rgb(0.2, 0.75, 0.55); cr.fill()
    cr.new_path(); cr.move_to(bx + 108, by - 24); cr.line_to(bx + 220, by - 12); cr.set_source_rgb(0.15, 0.12, 0.1); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.arc(bx + 90, by - 28, 6, 0, 6.283); cr.set_source_rgb(0, 0, 0); cr.fill()
    cr.new_path(); cr.move_to(bx - 80, by); cr.line_to(bx - 170, by + 40); cr.line_to(bx - 160, by - 10); cr.close_path(); cr.set_source_rgb(0.15, 0.5, 0.4); cr.fill()
    frozen = i >= 4
    for w_ in range(1 if frozen else 6):
        ang = -1.2 + (0.0 if frozen else w_ * 0.35) + (0.3 if frozen else 0)
        cr.save(); cr.translate(bx - 10, by - 40); cr.rotate(ang)
        cr.new_path(); cr.save(); cr.scale(1, 0.28); cr.arc(0, -130 / 0.28 * 0.28, 130, 0, 6.283); cr.restore()
        cr.set_source_rgba(0.6, 0.9, 0.8, 0.9 if frozen else 0.18); cr.fill(); cr.restore()
    pill(cr, "WINGS FROZEN!" if frozen else "BLUR...", 960, 880, 36, NAVY, GREEN if frozen else PINK, 1)

def sc_eye(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "YOUR EYE IS A CAMERA", 180, t, 80, AMBER)
    open_ = 0.6 if k < 1 else 0.5 + 0.4 * math.sin((t - st[1]) * 1.3)
    eye_diagram(cr, 1250, 570, 290, t, ease(prog(t, 0.2, 0.5)), open_)
    tree(cr, 260, 760, 1.1, ease(prog(t, 0.4, 0.5)))
    a = ease(prog(t, 0.6, 0.5))
    cr.new_path(); cr.move_to(260, 450); cr.line_to(1030, 570); cr.line_to(1500, 690); cr.move_to(260, 760); cr.line_to(1030, 570); cr.line_to(1500, 450)
    cr.set_source_rgba(*AMBER, 0.6 * a); cr.set_line_width(4); cr.stroke()
    pill(cr, "CORNEA + LENS", 1000, 300, 30, NAVY, CYAN, on(t, st, 0, 0.4) * (1 if k >= 0 else 0), pad=16)
    if k >= 1: pill(cr, "IRIS = APERTURE", 1000, 860, 32, NAVY, CYAN, on(t, st, 1), pad=16)
    if k >= 2:
        b = on(t, st, 2)
        pill(cr, "RETINA = SENSOR", 1560, 300, 32, NAVY, PINK, b, pad=16)
        cr.save(); cr.translate(1470, 480); cr.scale(0.32, -0.32); tree(cr, 0, 0, 1.0, b); cr.restore()
        pill(cr, "UPSIDE DOWN!", 1560, 860, 32, NAVY, AMBER, b, pad=16)

# ---------- ch9 ----------
def sc_ccd(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE CCD SENSOR, 1969", 180, t, 80, AMBER)
    if k >= 3:
        lt = t - st[3]; b = back(prog(lt, 0, 0.6))
        cr.save(); cr.translate(W / 2, 520); cr.scale(b, b)
        glow_circle(cr, 0, 0, 280, AMBER, 0.4)
        cr.new_path(); cr.arc(0, 0, 170, 0, 6.283); cr.set_source_rgb(0.95, 0.75, 0.25); cr.fill()
        cr.new_path(); cr.arc(0, 0, 140, 0, 6.283); cr.set_source_rgb(0.8, 0.58, 0.15); cr.set_line_width(6); cr.stroke()
        text(cr, "NOBEL", 0, -10, 64, NAVY, HEAD, spacing=4); text(cr, "PRIZE 2009", 0, 60, 40, NAVY, HEAD, spacing=2)
        cr.restore()
        pill(cr, "WILLARD BOYLE  &  GEORGE SMITH", W / 2, 840, 36, NAVY, CYAN, ease(prog(lt, 0.5, 0.4)))
        return
    # chip
    a = ease(prog(t, 0.2, 0.5))
    cr.new_path(); rrect(cr, 300, 300, 560, 560, 20); cr.set_source_rgba(0.15, 0.17, 0.22, a); cr.fill()
    for i in range(14):
        for sd in range(4):
            cr.new_path()
            if sd == 0: cr.rectangle(320 + i * 38, 280, 16, 24)
            elif sd == 1: cr.rectangle(320 + i * 38, 856, 16, 24)
            elif sd == 2: cr.rectangle(280, 320 + i * 38, 24, 16)
            else: cr.rectangle(856, 320 + i * 38, 24, 16)
            cr.set_source_rgba(*BRASS, a); cr.fill()
    lvl = lambda i, j: 0.1 + 0.8 * clamp(math.exp(-((i - 2.5) ** 2 + (j - 3) ** 2) / 4.0) * (ease(prog(t, s_at(st, 1), 3)) if k >= 1 else 0))
    sensor_grid(cr, 340, 340, 6, 80, a, fill=lvl)
    pill(cr, "BELL LABS  •  USA", 580, 905, 32, NAVY, CYAN, a, pad=16)
    if k >= 1:
        lt = t - st[1]
        # zoom: one photosite as a bucket collecting electrons
        bx, by = 1200, 360
        cr.new_path(); cr.move_to(bx, by); cr.line_to(bx + 40, by + 420); cr.line_to(bx + 360, by + 420); cr.line_to(bx + 400, by); cr.set_source_rgba(*SOFT, 1); cr.set_line_width(8); cr.stroke()
        n = int(min(28, lt * 4))
        rnd = random.Random(5)
        for e in range(n):
            ex = bx + 70 + rnd.uniform(0, 260); ey = by + 390 - (e // 7) * 40 - rnd.uniform(0, 10)
            cr.new_path(); cr.arc(ex, ey, 12, 0, 6.283); cr.set_source_rgba(*CYAN, 1); cr.fill()
            text(cr, "–", ex, ey + 6, 18, NAVY, HEAD)
        for p_ in range(4):
            p = (lt * 0.9 + p_ / 4) % 1
            photon(cr, bx + 120 + p_ * 60, by - 120 + 380 * p, 12, AMBER, 1 - p * 0.6)
        pill(cr, "PHOTONS IN → ELECTRONS FREED", 1400, 860, 30, NAVY, AMBER, ease(prog(lt, 0.3, 0.4)), pad=16)
        if k >= 2:
            text(cr, f"= {n * 9}", 1720, 600, 70, GREEN, HEAD, spacing=2)
            pill(cr, "A NUMBER", 1720, 660, 28, NAVY, GREEN, on(t, st, 2), pad=14)

def tv(cr, x, y, s, a, content=None):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -200, -150, 400, 300, 30); cr.set_source_rgba(0.35, 0.25, 0.15, a); cr.fill()
    cr.new_path(); rrect(cr, -170, -125, 280, 250, 40); cr.set_source_rgba(0.1, 0.12, 0.1, a); cr.fill()
    if content: content(cr, a)
    for k in range(2):
        cr.new_path(); cr.arc(155, -60 + k * 70, 18, 0, 6.283); cr.set_source_rgba(*BRASS, a); cr.fill()
    cr.restore(); cr.new_path()

def sc_sasson(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE FIRST DIGITAL CAMERA, 1975", 180, t, 72, AMBER)
    rec = 1.0 if k == 2 else 0.0
    sasson_cam(cr, 640, 540, 1.5 * back(prog(t, 0.1, 0.6)), 1, t, rec)
    pill(cr, "STEVEN SASSON  •  KODAK", 640, 800, 34, NAVY, PINK, ease(prog(t, 0.6, 0.4)))
    if k == 1:
        lt = t - st[1]
        text(cr, "ABOUT 8 LB", 1400, 470, 110, WHITE, HEAD, spacing=4, alpha=ease(prog(lt, 0, 0.4)))
        text(cr, "3.6 KG", 1400, 580, 80, AMBER, HEAD, spacing=4, alpha=ease(prog(lt, 0.4, 0.4)))
        pill(cr, "THE SIZE OF A TOASTER", 1400, 680, 34, NAVY, CYAN, ease(prog(lt, 0.8, 0.4)))
    if k == 2:
        lt = t - st[2]
        sensor_grid(cr, 1180, 300, 10, 42, ease(prog(lt, 0, 0.4)), fill=lambda i, j: 0.15 + 0.75 * (1 if (i - 4.5) ** 2 + (j - 4.5) ** 2 < 14 else 0) * (0.6 + 0.4 * ((i * j) % 3) / 2), gap=3)
        text(cr, "100 × 100 = 10,000 PIXELS", 1390, 790, 44, WHITE, HEAD, spacing=2, alpha=ease(prog(lt, 0.5, 0.4)))
        sec = min(23.0, lt * 3.0)
        text(cr, f"RECORDING TO TAPE: {sec:4.1f} s", 1390, 860, 38, AMBER, HEAD, spacing=2, alpha=ease(prog(lt, 1.0, 0.4)))
    if k >= 3:
        lt = t - st[3]
        tv(cr, 1400, 500, 1.1, ease(prog(lt, 0, 0.5)), content=lambda cr, a: sensor_grid(cr, -130, -100, 10, 20, a, fill=lambda i, j: 0.15 + 0.75 * (1 if (i - 4.5) ** 2 + (j - 4.5) ** 2 < 14 else 0), gap=1))
        pill(cr, "VIEWED ON A TV", 1400, 720, 32, NAVY, CYAN, ease(prog(lt, 0.4, 0.4)))

def sc_bayer(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE BAYER FILTER, 1976", 180, t, 80, AMBER)
    bay = ease(prog(t, s_at(st, 1), 1.5)) if k >= 1 else 0
    def f(i, j):
        return 0.35 + 0.6 * clamp(0.5 + 0.5 * math.sin(i * 0.6 + j * 0.4 + t * 0.6))
    sensor_grid(cr, 300, 280, 8, 72, ease(prog(t, 0.2, 0.5)), fill=f, bayer=bay)
    pill(cr, "BRYCE BAYER  •  KODAK", 588, 920, 32, NAVY, CYAN, ease(prog(t, 0.5, 0.4)), pad=16)
    if k == 0: pill(cr, "ONLY BRIGHTNESS", 1350, 560, 44, NAVY, SOFT, ease(prog(t, 0.8, 0.4)))
    if k >= 1:
        a = on(t, st, 1)
        for i, (lab, col, n) in enumerate((("RED", RED, "25%"), ("GREEN", GREEN, "50%"), ("BLUE", BLUE, "25%"))):
            pill(cr, f"{lab}  {n}", 1350, 360 + i * 110, 40, NAVY, col, ease(prog(t, st[1] + 0.3 + i * 0.4, 0.4)))
        if k < 2: text(cr, "Eyes are most sensitive to green", 1350, 720, 36, SOFT, alpha=ease(prog(t, st[1] + 2.0, 0.4)))
    if k >= 2:
        lt = t - st[2]; a = ease(prog(lt, 0, 0.6))
        cr.new_path(); rrect(cr, 1100, 280, 500, 500, 20); cr.set_source_rgba(0.04, 0.06, 0.16, 0.95 * a); cr.fill()
        cr.save(); cr.new_path(); rrect(cr, 1110, 290, 480, 480, 16); cr.clip()
        g = cairo.LinearGradient(0, 290, 0, 770); g.add_color_stop_rgba(0, *SKY, a); g.add_color_stop_rgba(1, 0.9, 0.7, 0.5, a); cr.set_source(g); cr.paint()
        house(cr, 1430, 740, 1.2, a); tree(cr, 1220, 760, 0.9, a); sun(cr, 1250, 380, 40, t, a)
        cr.restore()
        pill(cr, "FULL-COLOUR PHOTO", 1350, 840, 36, NAVY, GREEN, a)

# ---------- ch10 ----------
def sc_phonecam(cr, t, st, dur, v):
    k = step_of(t, st)
    title_block(cr, "THE CAMERA IN YOUR POCKET", 180, t, 76, AMBER)
    phone(cr, 420, 560, 0.95 * back(prog(t, 0.1, 0.6)), 1, back_side=True)
    if k == 0:
        a = ease(prog(t, 0.8, 0.5))
        cr.new_path(); cr.move_to(400, 380); cr.line_to(900, 300); cr.move_to(400, 380); cr.line_to(900, 820); cr.set_source_rgba(*SOFT, 0.35 * a); cr.set_line_width(3); cr.stroke()
        sensor_grid(cr, 900, 300, 10, 52, a, fill=lambda i, j: 0.2 + 0.7 * clamp(0.5 + 0.5 * math.sin(i * 0.5 + j * 0.3 + t)), bayer=0.8)
        pill(cr, "TENS OF MILLIONS OF PIXELS", 1160, 880, 34, NAVY, CYAN, ease(prog(t, 1.4, 0.4)))
        pill(cr, "FIRST CAMERA PHONES: ~2000, JAPAN", 420, 920, 28, NAVY, AMBER, ease(prog(t, 0.6, 0.4)), pad=14)
        return
    lt = t - st[1]
    # burst of frames stacking into one clean image
    merge = ease(prog(lt, 2.0, 2.0)) if k == 1 else 1.0
    night = lambda cr, x, y, w, h, a, noise: (
        cr.new_path(), cr.rectangle(x, y, w, h), cr.set_source_rgba(0.05, 0.07, 0.18, a), cr.fill(),
        house(cr, x + w * 0.6, y + h * 0.95, w / 420, a * (0.35 + 0.65 * (1 - noise))),
        tree(cr, x + w * 0.22, y + h * 0.98, w / 520, a * (0.35 + 0.65 * (1 - noise))),
        glow_circle(cr, x + w * 0.8, y + h * 0.18, w * 0.08, (1, 1, 0.9), a))
    for i in range(5):
        a = ease(prog(lt, 0.2 + i * 0.25, 0.3))
        x = 820 + i * 90 * (1 - merge) + 180 * merge; y = 300 + i * 40 * (1 - merge) + 80 * merge
        night(cr, x, y, 520, 400, a * (1 - merge * 0.85) if i < 4 else a, 1 - merge)
        if merge < 0.6:
            rnd = random.Random(i + int(t * 10))
            for _ in range(120):
                cr.new_path(); cr.rectangle(x + rnd.uniform(0, 520), y + rnd.uniform(0, 400), 4, 4); cr.set_source_rgba(1, 1, 1, 0.3 * a * (1 - merge)); cr.fill()
    pill(cr, "A BURST OF FRAMES" if merge < 0.5 else "COMBINED: LESS NOISE", 1260, 880, 34, NAVY, CYAN if merge < 0.5 else GREEN, 1)
    if k >= 2: banner(cr, "COMPUTATIONAL PHOTOGRAPHY", 1260, 300, AMBER, st[2], t, 44, rot=0)

def sc_space(cr, t, st, dur, v):
    k = step_of(t, st)
    if k == 0:
        title_block(cr, "A CAMERA IN A PILL", 180, t, 80, AMBER)
        # winding tube (digestive tract) with a capsule travelling
        pts = [(220, 420), (600, 320), (900, 560), (1200, 360), (1550, 600), (1750, 480)]
        cr.new_path(); cr.move_to(*pts[0])
        for i in range(1, len(pts)): cr.line_to(*pts[i])
        cr.set_source_rgba(0.85, 0.45, 0.5, 0.55); cr.set_line_width(110); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
        p = (t * 0.12) % 1; seg = p * (len(pts) - 1); i = int(seg); f = seg - i
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
        ang = math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0])
        cr.save(); cr.translate(x, y); cr.rotate(ang); cr.new_path(); rrect(cr, -50, -24, 100, 48, 24); cr.set_source_rgb(0.9, 0.9, 0.95); cr.fill()
        cr.new_path(); cr.arc(42, 0, 16, 0, 6.283); cr.set_source_rgb(*CYAN); cr.fill(); cr.restore()
        if (t * 2) % 1 < 0.15: glow_circle(cr, x, y, 90, (1, 1, 1), 0.7)
        pill(cr, "PHOTOS FROM INSIDE THE BODY", W / 2, 820, 36, NAVY, PINK, ease(prog(t, 0.8, 0.4)))
        return
    lt = t - st[1]
    title_block(cr, "THE JAMES WEBB SPACE TELESCOPE", 180, lt, 70, AMBER)
    hex_mirror(cr, 560, 560, 1.6 * back(prog(lt, 0, 0.7)), 1)
    cr.new_path(); cr.move_to(380, 820); cr.line_to(740, 820); cr.line_to(800, 870); cr.line_to(320, 870); cr.close_path(); cr.set_source_rgba(0.75, 0.6, 0.85, 0.7); cr.fill()
    galaxy(cr, 1400, 520, 220, t, ease(prog(lt, 0.8, 0.8)), PINK, 2)
    galaxy(cr, 1650, 330, 80, t, ease(prog(lt, 1.2, 0.8)), CYAN, 4)
    galaxy(cr, 1180, 300, 60, t, ease(prog(lt, 1.4, 0.8)), AMBER, 6)
    for i in range(6):
        p = (lt * 0.3 + i / 6) % 1
        photon(cr, 1350 - 600 * p, 500 + 40 * math.sin(i), 9, (1, 0.5, 0.35), 1 - p)
    pill(cr, "LIGHT TRAVELLED OVER 13 BILLION YEARS", 1400, 820, 32, NAVY, CYAN, ease(prog(lt, 1.6, 0.4)), pad=18)
    if k >= 2: banner(cr, "FROM A DARK ROOM TO THE EDGE OF THE UNIVERSE", W / 2, 885, GREEN, st[2], t, 38, rot=0)

def sc_count(cr, t, st, dur, v):
    rnd = random.Random(9)
    for i in range(40):
        x = rnd.uniform(120, 1800); y0 = rnd.uniform(0, 1); sp = rnd.uniform(0.04, 0.09)
        y = 1100 - ((y0 + t * sp) % 1) * 1200
        if y < 190: continue
        a = ease(prog(t, rnd.uniform(0, 1.5), 0.6)) * 0.85
        cr.save(); cr.translate(x, y); cr.rotate(rnd.uniform(-0.3, 0.3))
        cr.new_path(); rrect(cr, -60, -45, 120, 90, 6); cr.set_source_rgba(0.95, 0.95, 0.95, a); cr.fill()
        g = cairo.LinearGradient(0, -38, 0, 30); col = rnd.choice([CYAN, PINK, AMBER, GREEN])
        g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, 0.1, 0.2, 0.4, a)
        cr.new_path(); cr.rectangle(-52, -37, 104, 64); cr.set_source(g); cr.fill(); cr.restore()
    cr.new_path(); rrect(cr, W / 2 - 620, 330, 1240, 400, 40); cr.set_source_rgba(0.03, 0.05, 0.14, 0.88); cr.fill()
    a = back(prog(t, 0.4, 0.5)); cr.save(); cr.translate(W / 2, 520); cr.scale(a, a)
    text(cr, v["n"], 0, 0, 170, AMBER, HEAD, spacing=6); cr.restore()
    text(cr, v["label"], W / 2, 610, 50, WHITE, alpha=ease(prog(t, 0.8, 0.4)))
    if len(st) > 1: pill(cr, "CATCH LIGHT  •  KEEP IT", W / 2, 680, 38, NAVY, CYAN, ease(prog(t, st[1], 0.4)))

L.SCENES.update(title=sc_title, obscura=sc_obscura, alhazen=sc_alhazen, artist=sc_artist, silver=sc_silver, heliograph=sc_heliograph,
                legras=sc_legras, dprocess=sc_dprocess, boulevard=sc_boulevard, portrait=sc_portrait, negpos=sc_negpos, kodak=sc_kodak,
                rgb=sc_rgb, lens=sc_lens, aperture=sc_aperture, eye=sc_eye, ccd=sc_ccd, sasson=sc_sasson, bayer=sc_bayer,
                phonecam=sc_phonecam, space=sc_space, count=sc_count)
