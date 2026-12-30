"""Reusable space drawings (Scienxo, ep008 / long008: why is space dark?). Work in 9:16 and 16:9.
star(), sun(), earth(), moon_ball(), astronaut(), tree_top(), photon_ray(), wave(), galaxy(), dust_cloud(),
horn_antenna(), old_tv(), webb(), spectrum_bar(), cmb_map(), starfield(), book(), arrow2()."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo

SUNC = (1.0, 0.86, 0.42); RED = (0.95, 0.32, 0.25); SKY = (0.36, 0.66, 1.0); DUSTC = (0.42, 0.31, 0.22)
SUIT = (0.92, 0.93, 0.96); VISOR = (0.95, 0.68, 0.2); TRUNK = (0.45, 0.3, 0.18); LEAF = (0.18, 0.55, 0.32)
STAR_COLS = [(1, 1, 1), (1, 0.92, 0.7), (0.75, 0.85, 1), (1, 0.8, 0.55)]

def star(cr, x, y, r, col=WHITE, a=1.0, t=0.0, spikes=True):
    if a <= 0: return
    tw = 0.85 + 0.15 * math.sin(t * 3 + x * 0.05 + y * 0.03)
    glow_circle(cr, x, y, r * 3.2 * tw, col, 0.45 * a)
    if spikes:
        cr.new_path(); cr.set_line_width(max(1, r * 0.22)); cr.set_source_rgba(*col, 0.7 * a)
        cr.move_to(x - r * 2.6 * tw, y); cr.line_to(x + r * 2.6 * tw, y); cr.move_to(x, y - r * 2.6 * tw); cr.line_to(x, y + r * 2.6 * tw); cr.stroke()
    cr.new_path(); cr.arc(x, y, r * 0.55, 0, 6.283); cr.set_source_rgba(1, 1, 1, a); cr.fill()

def starfield(cr, x0, y0, w, h, n, a=1.0, t=0.0, seed=1, rmax=5):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = x0 + rnd.random() * w, y0 + rnd.random() * h; r = rnd.choice([1.5, 2, 2.5, 3, rmax])
        star(cr, x, y, r, rnd.choice(STAR_COLS), a * rnd.uniform(0.5, 1), t, spikes=r >= 4)

def sun(cr, x, y, r, a=1.0, t=0.0, rays=True):
    if a <= 0: return
    glow_circle(cr, x, y, r * 3.0, SUNC, 0.4 * a); glow_circle(cr, x, y, r * 1.7, (1, 0.95, 0.7), 0.7 * a)
    if rays:
        cr.save(); cr.translate(x, y); cr.rotate(t * 0.2); cr.set_source_rgba(*SUNC, 0.55 * a)
        for k in range(12):
            cr.new_path(); cr.rotate(math.pi / 6); cr.move_to(r * 1.15, -r * 0.1); cr.line_to(r * 1.6, 0); cr.line_to(r * 1.15, r * 0.1); cr.fill()
        cr.restore()
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 0.92, a); g.add_color_stop_rgba(1, 1, 0.72, 0.2, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()

def earth(cr, x, y, r, a=1.0, t=0.0, atmo=1.0, lit_from=(-1, -0.4)):
    if a <= 0 or r <= 0: return
    if atmo > 0: glow_circle(cr, x, y, r * 1.25, SKY, 0.55 * a * atmo)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.1, 0.35, 0.75, a); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    for (ox, oy, rr) in [(-0.45, -0.3, 0.42), (0.35, 0.25, 0.38), (0.05, 0.65, 0.28), (0.6, -0.5, 0.22), (-0.6, 0.45, 0.2)]:
        px = x + ((ox * r + t * r * 0.12 + 2 * r) % (4 * r) - 2 * r)
        cr.new_path(); cr.arc(px, y + oy * r, rr * r, 0, 6.283); cr.set_source_rgba(0.22, 0.62, 0.36, a); cr.fill()
    lx, ly = lit_from; g = cairo.LinearGradient(x + lx * r, y + ly * r, x - lx * r, y - ly * r)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.01, 0.02, 0.06, 0.75 * a)
    cr.new_path(); cr.rectangle(x - r, y - r, 2 * r, 2 * r); cr.set_source(g); cr.fill(); cr.restore()

def moon_ball(cr, x, y, r, a=1.0):
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.78, 0.78, 0.8, a); cr.fill()
    for (ox, oy, rr) in [(-0.3, -0.2, 0.18), (0.25, 0.3, 0.14), (0.35, -0.35, 0.1), (-0.2, 0.45, 0.09)]:
        cr.new_path(); cr.arc(x + ox * r, y + oy * r, rr * r, 0, 6.283); cr.set_source_rgba(0.6, 0.6, 0.64, a); cr.fill()

def astronaut(cr, x, y, s=1.0, a=1.0, t=0.0, visor_glow=0.0):
    """Generic spacesuit figure, centre of torso at (x, y). No real-person likeness."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(0.06 * math.sin(t * 0.8))
    def blob(px, py, w, h, r, col=SUIT):
        cr.new_path(); rrect(cr, px - w / 2, py - h / 2, w, h, r); cr.set_source_rgba(*col, a); cr.fill()
    blob(-70, -10, 50, 150, 22, (0.7, 0.72, 0.78))          # backpack edge
    blob(-80, -10, 46, 120, 22); blob(80, -10, 46, 120, 22)  # arms
    blob(-80, 62, 52, 40, 18, (0.8, 0.82, 0.86)); blob(80, 62, 52, 40, 18, (0.8, 0.82, 0.86))  # gloves
    blob(0, 0, 130, 170, 40)                                  # torso
    blob(-32, 140, 56, 150, 24); blob(32, 140, 56, 150, 24)   # legs
    blob(-34, 220, 70, 40, 16, (0.75, 0.77, 0.82)); blob(34, 220, 70, 40, 16, (0.75, 0.77, 0.82))
    blob(0, 10, 70, 46, 10, (0.55, 0.6, 0.7))                 # chest panel
    for i, c in enumerate([RED, GREEN, CYAN]):
        cr.new_path(); cr.arc(-18 + i * 18, 10, 6, 0, 6.283); cr.set_source_rgba(*c, a); cr.fill()
    cr.new_path(); cr.arc(0, -120, 62, 0, 6.283); cr.set_source_rgba(*SUIT, a); cr.fill()   # helmet
    g = cairo.LinearGradient(-40, -150, 40, -90); g.add_color_stop_rgba(0, 1, 0.85, 0.4, a); g.add_color_stop_rgba(1, 0.6, 0.35, 0.08, a)
    cr.new_path(); cr.save(); cr.translate(0, -118); cr.scale(1, 0.75); cr.arc(0, 0, 46, 0, 6.283); cr.restore(); cr.set_source(g); cr.fill()
    cr.new_path(); cr.save(); cr.translate(-16, -132); cr.scale(1, 0.6); cr.arc(0, 0, 12, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 1, 1, 0.7 * a); cr.fill()
    if visor_glow > 0: glow_circle(cr, 0, -118, 70, SUNC, 0.5 * visor_glow * a)
    cr.restore()

def tree_top(cr, x, y, r, a=1.0, col=LEAF):
    """A tree seen from above: canopy disc + trunk dot."""
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.arc(x - r * 0.25, y - r * 0.25, r * 0.5, 0, 6.283); cr.set_source_rgba(min(1, col[0] + 0.12), min(1, col[1] + 0.15), min(1, col[2] + 0.1), 0.6 * a); cr.fill()

def tree_side(cr, x, y, h, a=1.0):
    cr.new_path(); cr.rectangle(x - h * 0.05, y - h * 0.45, h * 0.1, h * 0.45); cr.set_source_rgba(*TRUNK, a); cr.fill()
    for (oy, rr) in [(0.55, 0.22), (0.75, 0.18), (0.9, 0.12)]:
        cr.new_path(); cr.arc(x, y - h * oy, h * rr, 0, 6.283); cr.set_source_rgba(*LEAF, a); cr.fill()

def photon_ray(cr, x0, y0, x1, y1, col, a=1.0, t=0.0, n=6, width=4, speed=0.6, line=0.25):
    if a <= 0: return
    cr.new_path(); cr.move_to(x0, y0); cr.line_to(x1, y1); cr.set_source_rgba(*col, line * a); cr.set_line_width(width); cr.stroke()
    for i in range(n):
        p = (t * speed + i / n) % 1; px, py = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
        glow_circle(cr, px, py, width * 4, col, 0.8 * a)

def wave(cr, x0, x1, y, lam, amp, col, a=1.0, phase=0.0, width=6, grow=1.0):
    if a <= 0: return
    cr.new_path(); xe = x0 + (x1 - x0) * grow; x = x0; first = True
    while x <= xe:
        yy = y + amp * math.sin(2 * math.pi * (x - x0) / lam - phase)
        if first: cr.move_to(x, yy); first = False
        else: cr.line_to(x, yy)
        x += 3
    cr.set_source_rgba(*col, a); cr.set_line_width(width); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

def wl_col(f):
    """0 = blue ... 1 = red ... >1 infrared (dark red fading)."""
    stops = [(0, (0.35, 0.5, 1.0)), (0.3, (0.2, 0.85, 0.9)), (0.5, (0.35, 0.9, 0.35)), (0.7, (1.0, 0.85, 0.2)), (1.0, (0.95, 0.25, 0.2)), (1.4, (0.45, 0.08, 0.1))]
    f = clamp(f, 0, 1.4)
    for (f0, c0), (f1, c1) in zip(stops, stops[1:]):
        if f <= f1:
            k = (f - f0) / (f1 - f0); return tuple(c0[i] + (c1[i] - c0[i]) * k for i in range(3))
    return stops[-1][1]

def galaxy(cr, x, y, r, a=1.0, rot=0.0, col=(0.8, 0.75, 1.0), tilt=0.45, seed=0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(1, tilt); cr.rotate(rot)
    glow_circle(cr, 0, 0, r * 1.1, col, 0.25 * a)
    rnd = random.Random(seed)
    for arm in range(2):
        for i in range(36):
            f = i / 36; ang = arm * math.pi + f * 3.6; rr = r * (0.12 + f * 0.9)
            px, py = rr * math.cos(ang) + rnd.uniform(-5, 5) * r / 80, rr * math.sin(ang) + rnd.uniform(-5, 5) * r / 80
            cr.new_path(); cr.arc(px, py, max(1, r * 0.035 * (1 - f * 0.6)), 0, 6.283); cr.set_source_rgba(*col, a * (1 - f * 0.6)); cr.fill()
    glow_circle(cr, 0, 0, r * 0.32, (1, 0.95, 0.8), 0.9 * a)
    cr.restore()

def dust_cloud(cr, x, y, r, a=1.0, heat=0.0, t=0.0, seed=2):
    if a <= 0: return
    rnd = random.Random(seed)
    col = tuple(DUSTC[i] + ((1.0, 0.55, 0.2)[i] - DUSTC[i]) * heat for i in range(3))
    if heat > 0: glow_circle(cr, x, y, r * 1.8, (1, 0.6, 0.25), 0.5 * heat * a)
    for i in range(14):
        ox, oy = rnd.uniform(-0.6, 0.6) * r, rnd.uniform(-0.4, 0.4) * r; rr = rnd.uniform(0.3, 0.55) * r
        ox += math.sin(t * 0.7 + i) * r * 0.04
        cr.new_path(); cr.arc(x + ox, y + oy, rr, 0, 6.283); cr.set_source_rgba(*col, 0.5 * a); cr.fill()

def horn_antenna(cr, x, y, s=1.0, a=1.0):
    """The large horn-shaped radio antenna (side view), base at (x, y)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.move_to(-260, -40); cr.line_to(120, -260); cr.line_to(150, -40); cr.line_to(-240, 0); cr.close_path()
    cr.set_source_rgba(0.82, 0.84, 0.88, a); cr.fill()
    cr.new_path(); cr.move_to(120, -260); cr.line_to(190, -300); cr.line_to(230, -20); cr.line_to(150, -40); cr.close_path(); cr.set_source_rgba(0.6, 0.63, 0.7, a); cr.fill()
    cr.new_path(); cr.move_to(-280, -45); cr.line_to(-240, 0); cr.line_to(-250, -10); cr.set_source_rgba(0.5, 0.52, 0.6, a); cr.set_line_width(10); cr.stroke()
    for k in range(4):
        f = (k + 1) / 5; cr.new_path(); cr.move_to(-260 + 380 * f, -40 - 220 * f); cr.line_to(-240 + 390 * f, -40 * f)
        cr.set_source_rgba(0.6, 0.63, 0.7, a); cr.set_line_width(4); cr.stroke()
    cr.new_path(); cr.move_to(-300, 10); cr.line_to(280, 10); cr.set_source_rgba(0.5, 0.45, 0.4, a); cr.set_line_width(12); cr.stroke()
    for px in (-200, -40, 120):
        cr.new_path(); cr.rectangle(px - 8, -20 if px > 0 else -10, 16, 30); cr.set_source_rgba(0.4, 0.4, 0.45, a); cr.fill()
    cr.restore()

def old_tv(cr, x, y, w, h, a=1.0, t=0.0, static=1.0, seed=0):
    cr.new_path(); rrect(cr, x - w / 2 - 30, y - h / 2 - 30, w + 60 + 120, h + 60, 30); cr.set_source_rgba(0.45, 0.3, 0.18, a); cr.fill()
    cr.new_path(); rrect(cr, x - w / 2, y - h / 2, w, h, 26); cr.set_source_rgba(0.1, 0.1, 0.12, a); cr.fill()
    cr.save(); cr.new_path(); rrect(cr, x - w / 2, y - h / 2, w, h, 26); cr.clip()
    rnd = random.Random(int(t * 15) + seed); cell = 8
    for yy in range(int(y - h / 2), int(y + h / 2), cell):
        for xx in range(int(x - w / 2), int(x + w / 2), cell):
            v = rnd.random(); cr.rectangle(xx, yy, cell, cell); cr.set_source_rgba(v, v, v, a * static); cr.fill()
    cr.restore()
    for k in range(2):
        cr.new_path(); cr.arc(x + w / 2 + 75, y - 60 + k * 90, 24, 0, 6.283); cr.set_source_rgba(0.75, 0.7, 0.6, a); cr.fill()
    cr.new_path(); cr.move_to(x - 40, y - h / 2 - 30); cr.line_to(x - 130, y - h / 2 - 170); cr.move_to(x + 40, y - h / 2 - 30); cr.line_to(x + 130, y - h / 2 - 170)
    cr.set_source_rgba(*SOFT, a); cr.set_line_width(6); cr.stroke()

def webb(cr, x, y, s=1.0, a=1.0, t=0.0):
    """A generic infrared space telescope: hexagon-segment gold mirror above a layered sunshield."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for k in range(5):
        cr.new_path(); cr.move_to(-300 + k * 12, 120 + k * 14); cr.line_to(300 - k * 12, 120 + k * 14); cr.line_to(220 - k * 8, 190 + k * 8); cr.line_to(-220 + k * 8, 190 + k * 8); cr.close_path()
        cr.set_source_rgba(0.75 + k * 0.04, 0.6 + k * 0.05, 0.85, 0.85 * a); cr.fill()
    cr.new_path(); cr.move_to(0, 120); cr.line_to(0, 60); cr.set_source_rgba(*SOFT, a); cr.set_line_width(10); cr.stroke()
    hr = 34; dx = hr * 1.5; dy = hr * math.sqrt(3)
    cells = [(0, 0)] + [(dx * c, dy * r_ + (dy / 2 if c % 2 else 0)) for c in (-2, -1, 1, 2) for r_ in (-1, 0)] + [(0, -dy), (0, dy)]
    for (cx, cy) in cells:
        cy -= 40
        cr.new_path()
        for i in range(6):
            ang = i * math.pi / 3; px, py = cx + hr * 0.95 * math.cos(ang), cy + hr * 0.95 * math.sin(ang)
            (cr.move_to if i == 0 else cr.line_to)(px, py)
        cr.close_path()
        g = cairo.LinearGradient(cx - hr, cy - hr, cx + hr, cy + hr); g.add_color_stop_rgba(0, 1, 0.9, 0.5, a); g.add_color_stop_rgba(1, 0.8, 0.55, 0.12, a)
        cr.set_source(g); cr.fill()
    cr.new_path(); cr.move_to(-90, -140); cr.line_to(0, -230); cr.line_to(90, -140); cr.set_source_rgba(*SOFT, a); cr.set_line_width(6); cr.stroke()
    cr.new_path(); cr.arc(0, -232, 12, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.restore()

def spectrum_bar(cr, x, y, w, h, a=1.0, ir=0.0):
    """Rainbow bar from blue (left) to red (right); ir>0 extends a dark infrared region to the right."""
    for i in range(int(w)):
        f = i / w * 1.0; cr.rectangle(x + i, y, 1.5, h); cr.set_source_rgba(*wl_col(f), a); cr.fill()
    if ir > 0:
        g = cairo.LinearGradient(x + w, 0, x + w + w * 0.4 * ir, 0); g.add_color_stop_rgba(0, *wl_col(1.0), a); g.add_color_stop_rgba(1, 0.2, 0.03, 0.05, a)
        cr.rectangle(x + w, y, w * 0.4 * ir, h); cr.set_source(g); cr.fill()

def cmb_map(cr, x, y, rx, ry, a=1.0, seed=5, t=0.0):
    """Mottled oval sky map (like an all-sky microwave map)."""
    cr.save(); cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 6.283); cr.restore(); cr.clip()
    cr.rectangle(x - rx, y - ry, 2 * rx, 2 * ry); cr.set_source_rgba(0.2, 0.45, 0.75, a); cr.fill()
    rnd = random.Random(seed)
    for i in range(260):
        px, py = x + rnd.uniform(-1, 1) * rx, y + rnd.uniform(-1, 1) * ry; rr = rnd.uniform(0.04, 0.12) * rx
        hot = rnd.random()
        col = (1.0, 0.75, 0.2) if hot > 0.66 else ((0.95, 0.4, 0.25) if hot > 0.45 else (0.1, 0.25, 0.65))
        glow_circle(cr, px, py, rr, col, 0.55 * a)
    cr.restore()
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 1, 1, 0.6 * a); cr.set_line_width(3); cr.stroke()

def book(cr, x, y, s=1.0, a=1.0, title="EUREKA", year="1848"):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -150, -200, 300, 400, 16); cr.set_source_rgba(0.45, 0.12, 0.15, a); cr.fill()
    cr.new_path(); cr.rectangle(-150, -200, 30, 400); cr.set_source_rgba(0.3, 0.08, 0.1, a); cr.fill()
    cr.new_path(); cr.rectangle(-90, -140, 200, 6); cr.rectangle(-90, 130, 200, 6); cr.set_source_rgba(*AMBER, a); cr.fill()
    text(cr, title, 15, -40, 52, AMBER, HEAD, alpha=a, spacing=3); text(cr, year, 15, 40, 44, (1, 0.9, 0.7), HEAD, alpha=a)
    star(cr, 15, 95, 6, AMBER, a)
    cr.restore()

def arrow2(cr, x0, y0, x1, y1, col, a=1.0, w=8, head=26):
    if a <= 0: return
    ang = math.atan2(y1 - y0, x1 - x0)
    cr.new_path(); cr.move_to(x0, y0); cr.line_to(x1 - head * 0.8 * math.cos(ang), y1 - head * 0.8 * math.sin(ang)); cr.set_source_rgba(*col, a); cr.set_line_width(w); cr.stroke()
    cr.new_path(); cr.move_to(x1, y1)
    cr.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45)); cr.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45)); cr.close_path(); cr.fill()

def sight_lines(cr, cx, cy, n, R, a, t, hits, col=AMBER):
    """Lines of sight from an eye at (cx, cy); hits = list of lengths per line (None = full R)."""
    for i in range(n):
        ang = i / n * 6.283 + 0.13; L = hits[i] if hits and hits[i] else R
        grow = ease(prog(t, i * 0.04, 0.5))
        cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + math.cos(ang) * L * grow, cy + math.sin(ang) * L * grow)
        cr.set_source_rgba(*col, 0.5 * a); cr.set_line_width(2.5); cr.stroke()

def eye(cr, x, y, s=1.0, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    cr.move_to(-40, 0); cr.curve_to(-15, -28, 15, -28, 40, 0); cr.curve_to(15, 28, -15, 28, -40, 0); cr.close_path()
    cr.set_source_rgba(1, 1, 1, a); cr.fill()
    cr.new_path(); cr.arc(0, 0, 14, 0, 6.283); cr.set_source_rgba(0.2, 0.5, 0.9, a); cr.fill()
    cr.new_path(); cr.arc(0, 0, 6, 0, 6.283); cr.set_source_rgba(0, 0, 0, a); cr.fill(); cr.restore()
