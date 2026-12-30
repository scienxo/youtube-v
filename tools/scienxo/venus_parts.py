"""Reusable Venus drawings (Scienxo ep010 / long010: Venus). Work in 9:16 and 16:9.
venus() cloud-covered globe (swirling V-shaped bands, optional night side); venus_radar() orange radar-map globe with highlands;
mercury(); phase() lit-fraction disc (Moon/Venus phases); spin_arrow() elliptical arrow round a globe; landscape() Venera-style
orange sky + rock slabs; lander() generic Soviet-style lander (no real logos); orbiter() generic radar orbiter; volcano();
gauge() dial; co2() molecule; droplet(); h_atom(); submarine(); planet_dot(); crater()."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo

VEN = (0.96, 0.86, 0.6); VEN_D = (0.82, 0.62, 0.32); VEN_L = (1.0, 0.95, 0.8)
RADAR = (0.85, 0.45, 0.15); LAVA = (1.0, 0.42, 0.1); ROCK = (0.32, 0.2, 0.12); SKYV = (0.95, 0.62, 0.25)
MERC = (0.62, 0.6, 0.6); ACID = (0.85, 0.95, 0.35); OXY = (0.95, 0.3, 0.3); CARB = (0.25, 0.25, 0.3)

def venus(cr, x, y, r, a=1.0, t=0.0, night=0.0, lit_from=(-1, -0.3), glow=True, flow=1.0):
    """Cloud-covered Venus. flow = speed of the cloud bands (superrotation, moving right-to-left)."""
    if a <= 0 or r <= 0: return
    if glow: glow_circle(cr, x, y, r * 1.45, (1, 0.9, 0.6), 0.35 * a)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, *VEN_L, a); g.add_color_stop_rgba(0.75, *VEN, a); g.add_color_stop_rgba(1, *VEN_D, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    # sideways "Y/V" cloud bands that drift westward
    for i in range(9):
        yy = (i - 4) / 4.5
        off = ((-t * 0.12 * flow + i * 0.37) % 2.0) - 1.0
        cr.new_path(); cr.set_line_width(r * 0.07)
        cr.move_to(x - r * 1.3, y + yy * r + 0.15 * r * math.copysign(abs(yy) ** 0.5, yy))
        for k in range(1, 27):
            u = -1.3 + k * 0.1; bend = 0.32 * r * (1 - min(1, abs(u - off) * 1.2)) * (1 if yy >= 0 else -1) * (0.3 + abs(yy))
            cr.line_to(x + u * r, y + yy * r + bend + 0.04 * r * math.sin(u * 5 + i + t * 0.3 * flow))
        cr.set_source_rgba(*VEN_D, 0.28 * a); cr.stroke()
    if night > 0:
        lx, ly = lit_from; g = cairo.LinearGradient(x + lx * r, y + ly * r, x - lx * r, y - ly * r)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); g.add_color_stop_rgba(0.8, 0.02, 0.02, 0.06, 0.85 * night * a)
        g.add_color_stop_rgba(1, 0.02, 0.02, 0.06, 0.92 * night * a)
        cr.new_path(); cr.rectangle(x - r, y - r, 2 * r, 2 * r); cr.set_source(g); cr.fill()
    cr.restore()

def venus_radar(cr, x, y, r, a=1.0, rot=0.0, seed=3):
    """Orange radar-style globe (like Magellan maps): plains, highlands and volcano dots."""
    if a <= 0: return
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1.0, 0.7, 0.35, a); g.add_color_stop_rgba(1, 0.55, 0.22, 0.05, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip(); rnd = random.Random(seed)
    for i in range(22):
        lon = rnd.uniform(0, 6.283) + rot; lat = rnd.uniform(-1.2, 1.2); s = rnd.uniform(0.08, 0.25)
        if math.cos(lon) < 0: continue
        px, py = x + r * math.cos(lat) * math.sin(lon), y - r * math.sin(lat)
        cr.save(); cr.translate(px, py); cr.scale(max(0.2, math.cos(lon)), 1); cr.new_path(); cr.arc(0, 0, s * r, 0, 6.283); cr.restore()
        cr.set_source_rgba(1, 0.85, 0.55, 0.35 * a) if i % 3 else cr.set_source_rgba(0.35, 0.12, 0.02, 0.35 * a); cr.fill()
    cr.restore()
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(1, 0.75, 0.4, 0.5 * a); cr.set_line_width(3); cr.stroke()

def mercury(cr, x, y, r, a=1.0):
    if a <= 0: return
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 0.8, 0.78, 0.76, a); g.add_color_stop_rgba(1, 0.4, 0.38, 0.38, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    for (ox, oy, rr) in [(-0.35, -0.2, 0.16), (0.3, 0.35, 0.12), (0.25, -0.4, 0.1), (-0.15, 0.45, 0.08), (0.5, 0.0, 0.07)]:
        cr.new_path(); cr.arc(x + ox * r, y + oy * r, rr * r, 0, 6.283); cr.set_source_rgba(0.35, 0.33, 0.33, 0.7 * a); cr.fill()

def phase(cr, x, y, r, f, a=1.0, col=VEN_L, lit_right=True):
    """Disc with illuminated fraction f (0 new .. 1 full), lit side on the right (or left)."""
    if a <= 0: return
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.12, 0.1, 0.12, 0.8 * a); cr.fill()
    s = 1 if lit_right else -1; cr.new_path(); n = 40
    for i in range(n + 1):
        th = -math.pi / 2 + math.pi * i / n; cr.line_to(x + s * r * math.cos(th), y + r * math.sin(th))
    for i in range(n + 1):
        th = math.pi / 2 - math.pi * i / n; cr.line_to(x - s * (2 * f - 1) * r * math.cos(th), y + r * math.sin(th))
    cr.close_path(); cr.set_source_rgba(*col, a); cr.fill()

def spin_arrow(cr, x, y, rx, ry, clockwise, a=1.0, col=AMBER, t=0.0, width=8):
    """Front half of an elliptical arrow around a globe, showing spin direction (as seen from above the north pole)."""
    if a <= 0: return
    cr.new_path(); cr.set_line_width(width); cr.set_source_rgba(*col, a); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.save(); cr.translate(x, y); cr.scale(1, ry / rx); cr.arc(0, 0, rx, 0.15, math.pi - 0.15); cr.restore(); cr.stroke()
    # arrow head: bottom edge of the globe faces the viewer; anticlockwise from above = moves left-to-right on the front
    if clockwise: hx, hy, d = x - rx * math.cos(0.15), y + ry * math.sin(0.15), -1
    else: hx, hy, d = x + rx * math.cos(0.15), y + ry * math.sin(0.15), 1
    cr.new_path(); cr.move_to(hx + d * 6, hy - 4); cr.line_to(hx - d * 26, hy - 22); cr.line_to(hx - d * 20, hy + 18); cr.close_path(); cr.fill()

def landscape(cr, x0, y0, w, h, a=1.0, t=0.0, seed=4, volcano_far=True):
    """Venera-style view: hazy yellow-orange sky, flat dark rock slabs to the horizon."""
    if a <= 0: return
    hy = y0 + h * 0.42
    g = cairo.LinearGradient(0, y0, 0, hy); g.add_color_stop_rgba(0, 0.75, 0.45, 0.18, a); g.add_color_stop_rgba(1, 1.0, 0.78, 0.4, a)
    cr.new_path(); cr.rectangle(x0, y0, w, hy - y0); cr.set_source(g); cr.fill()
    if volcano_far:
        cr.new_path(); cr.move_to(x0 + w * 0.55, hy); cr.curve_to(x0 + w * 0.65, hy - h * 0.06, x0 + w * 0.7, hy - h * 0.12, x0 + w * 0.74, hy - h * 0.13)
        cr.curve_to(x0 + w * 0.78, hy - h * 0.12, x0 + w * 0.83, hy - h * 0.06, x0 + w * 0.95, hy); cr.close_path()
        cr.set_source_rgba(0.6, 0.35, 0.18, 0.8 * a); cr.fill()
    g = cairo.LinearGradient(0, hy, 0, y0 + h); g.add_color_stop_rgba(0, 0.55, 0.33, 0.15, a); g.add_color_stop_rgba(1, 0.25, 0.14, 0.07, a)
    cr.new_path(); cr.rectangle(x0, hy, w, y0 + h - hy); cr.set_source(g); cr.fill()
    rnd = random.Random(seed)
    for i in range(26):
        d = rnd.random() ** 1.6; yy = hy + 8 + d * (y0 + h - hy - 20); sw = (40 + 260 * d) * rnd.uniform(0.6, 1.3); sh = 6 + 30 * d
        xx = x0 + rnd.uniform(-0.1, 1.0) * w
        cr.new_path(); cr.move_to(xx, yy); cr.line_to(xx + sw, yy - sh * 0.2); cr.line_to(xx + sw * 0.95, yy + sh); cr.line_to(xx - sw * 0.05, yy + sh * 1.1); cr.close_path()
        cr.set_source_rgba(0.2 + 0.1 * rnd.random(), 0.12, 0.06, 0.8 * a); cr.fill_preserve(); cr.set_source_rgba(1, 0.75, 0.4, 0.25 * a); cr.set_line_width(2); cr.stroke()
    # heat shimmer
    for i in range(5):
        yy = hy - 10 - i * 14; cr.new_path(); cr.move_to(x0, yy)
        for k in range(0, int(w) + 40, 40): cr.line_to(x0 + k, yy + 4 * math.sin(k * 0.03 + t * 3 + i))
        cr.set_source_rgba(1, 0.9, 0.7, 0.12 * a); cr.set_line_width(2); cr.stroke()

def lander(cr, x, y, s=1.0, a=1.0, t=0.0, heat=0.0):
    """Generic Venera-style lander: landing ring, pressure sphere, disc-shaped air brake on top, antenna. y = ground."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    body = (0.78 + 0.2 * heat, 0.78 - 0.2 * heat, 0.8 - 0.4 * heat)
    cr.new_path(); cr.save(); cr.scale(1, 0.3); cr.arc(0, -40, 120, 0, 6.283); cr.restore(); cr.set_source_rgba(0.55, 0.55, 0.6, a); cr.fill()
    for dx in (-80, -30, 30, 80):
        cr.new_path(); cr.move_to(dx, -14); cr.line_to(dx * 0.4, -90); cr.set_source_rgba(0.6, 0.6, 0.65, a); cr.set_line_width(8); cr.stroke()
    g = cairo.RadialGradient(-30, -170, 10, 0, -140, 95); g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, *[c * 0.6 for c in body], a)
    cr.new_path(); cr.arc(0, -140, 85, 0, 6.283); cr.set_source(g); cr.fill()
    cr.new_path(); rrect(cr, -50, -150, 100, 26, 8); cr.set_source_rgba(0.3, 0.3, 0.35, a); cr.fill()
    cr.new_path(); cr.arc(-25, -137, 9, 0, 6.283); cr.arc(25, -137, 9, 0, 6.283); cr.set_source_rgba(0.6, 0.85, 1, a); cr.fill()
    cr.new_path(); rrect(cr, -18, -250, 36, 40, 6); cr.set_source_rgba(*body, a); cr.fill()
    cr.new_path(); cr.save(); cr.scale(1, 0.22); cr.arc(0, -270 / 0.22, 110, 0, 6.283); cr.restore(); cr.set_source_rgba(0.85, 0.85, 0.9, a); cr.fill()
    cr.new_path(); cr.move_to(0, -280); cr.line_to(0, -340); cr.set_source_rgba(0.85, 0.85, 0.9, a); cr.set_line_width(5); cr.stroke()
    if heat > 0: glow_circle(cr, 0, -140, 200, LAVA, 0.35 * heat * a)
    cr.restore()

def orbiter(cr, x, y, s=1.0, a=1.0, t=0.0):
    """Generic radar-mapping orbiter: dish antenna, box body, solar panels."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(0.05 * math.sin(t))
    for d in (-1, 1):
        cr.new_path(); cr.rectangle(d * 70 - (100 if d < 0 else 0), -30, 100, 60); cr.set_source_rgba(0.2, 0.35, 0.75, a); cr.fill_preserve()
        cr.set_source_rgba(*SOFT, a); cr.set_line_width(2); cr.stroke()
        for k in range(1, 4): cr.new_path(); cr.move_to(d * 70 - (100 if d < 0 else 0) + k * 25, -30); cr.line_to(d * 70 - (100 if d < 0 else 0) + k * 25, 30); cr.stroke()
    cr.new_path(); rrect(cr, -45, -40, 90, 80, 8); cr.set_source_rgba(0.85, 0.7, 0.3, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(0, -70); cr.scale(1, 0.35); cr.arc(0, 0, 80, math.pi, 2 * math.pi); cr.restore(); cr.close_path()
    cr.set_source_rgba(0.92, 0.92, 0.95, a); cr.fill(); cr.new_path(); cr.move_to(0, -70); cr.line_to(0, -40); cr.set_line_width(5); cr.stroke()
    cr.restore()

def volcano(cr, x, y, w, h, a=1.0, t=0.0, erupt=0.0, col=(0.45, 0.25, 0.12)):
    """Broad shield volcano with lava channels; y is the base line."""
    if a <= 0: return
    cr.new_path(); cr.move_to(x - w / 2, y); cr.curve_to(x - w * 0.25, y - h * 0.4, x - w * 0.12, y - h, x - w * 0.06, y - h)
    cr.line_to(x + w * 0.06, y - h); cr.curve_to(x + w * 0.12, y - h, x + w * 0.25, y - h * 0.4, x + w / 2, y); cr.close_path()
    g = cairo.LinearGradient(0, y - h, 0, y); g.add_color_stop_rgba(0, col[0] * 1.3, col[1] * 1.3, col[2] * 1.3, a); g.add_color_stop_rgba(1, *col, a)
    cr.set_source(g); cr.fill()
    for k, dx in enumerate((-0.03, 0.0, 0.035)):
        cr.new_path(); cr.move_to(x + dx * w, y - h); cr.curve_to(x + (dx * 3 - 0.05 + 0.08 * k) * w, y - h * 0.6, x + (dx * 6 - 0.1 + 0.1 * k) * w, y - h * 0.3, x + (dx * 8 - 0.15 + 0.15 * k) * w, y)
        cr.set_source_rgba(*LAVA, (0.35 + 0.6 * erupt) * a); cr.set_line_width(4 + 4 * erupt); cr.stroke()
    if erupt > 0:
        glow_circle(cr, x, y - h, w * 0.18, LAVA, 0.8 * erupt * a)
        rnd = random.Random(7)
        for i in range(14):
            ph = (t * 0.7 + rnd.random()) % 1; ang = -math.pi / 2 + rnd.uniform(-0.6, 0.6); d = ph * h * 0.7
            cr.new_path(); cr.arc(x + math.cos(ang) * d, y - h + math.sin(ang) * d + ph * ph * h * 0.4, 4 + 4 * (1 - ph), 0, 6.283)
            cr.set_source_rgba(1, 0.6 * (1 - ph) + 0.2, 0.1, erupt * a * (1 - ph)); cr.fill()

def gauge(cr, x, y, r, frac, a=1.0, col=PINK, label=None, value=None):
    if a <= 0: return
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.06, 0.08, 0.18, 0.95 * a); cr.fill_preserve(); cr.set_source_rgba(*SOFT, a); cr.set_line_width(6); cr.stroke()
    a0, a1 = math.pi * 0.75, math.pi * 2.25
    cr.new_path(); cr.arc(x, y, r * 0.82, a0, a1); cr.set_source_rgba(*SOFT, 0.3 * a); cr.set_line_width(r * 0.1); cr.stroke()
    cr.new_path(); cr.arc(x, y, r * 0.82, a0, a0 + (a1 - a0) * clamp(frac)); cr.set_source_rgba(*col, a); cr.stroke()
    ang = a0 + (a1 - a0) * clamp(frac)
    cr.new_path(); cr.move_to(x, y); cr.line_to(x + r * 0.7 * math.cos(ang), y + r * 0.7 * math.sin(ang)); cr.set_source_rgba(*WHITE, a); cr.set_line_width(7); cr.stroke()
    cr.new_path(); cr.arc(x, y, r * 0.08, 0, 6.283); cr.fill()
    if value: text(cr, value, x, y + r * 0.55, r * 0.3, WHITE, HEAD, alpha=a)
    if label: text(cr, label, x, y + r + r * 0.32, r * 0.22, SOFT, alpha=a)

def co2(cr, x, y, s=1.0, a=1.0, rot=0.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for dx in (-26, 26):
        cr.new_path(); cr.arc(dx, 0, 17, 0, 6.283); cr.set_source_rgba(*OXY, a); cr.fill()
    cr.new_path(); cr.arc(0, 0, 15, 0, 6.283); cr.set_source_rgba(*CARB, a); cr.fill_preserve(); cr.set_source_rgba(0.8, 0.8, 0.85, a); cr.set_line_width(2); cr.stroke()
    cr.restore()

def droplet(cr, x, y, r, a=1.0, col=ACID):
    if a <= 0: return
    cr.new_path(); cr.move_to(x, y - r * 1.6); cr.curve_to(x + r * 0.4, y - r * 0.7, x + r, y - r * 0.3, x + r, y + r * 0.2)
    cr.arc(x, y + r * 0.2, r, 0, math.pi); cr.curve_to(x - r, y - r * 0.3, x - r * 0.4, y - r * 0.7, x, y - r * 1.6); cr.close_path()
    cr.set_source_rgba(*col, 0.85 * a); cr.fill()
    cr.new_path(); cr.arc(x - r * 0.35, y, r * 0.22, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.6 * a); cr.fill()

def h_atom(cr, x, y, r, a=1.0, heavy=False):
    if a <= 0: return
    glow_circle(cr, x, y, r * 2.2, PINK if heavy else CYAN, 0.35 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*((0.95, 0.45, 0.6) if heavy else (0.6, 0.9, 1)), a); cr.fill()
    if heavy:
        cr.new_path(); cr.arc(x + r * 0.55, y - r * 0.1, r * 0.75, 0, 6.283); cr.set_source_rgba(0.75, 0.78, 0.88, a); cr.fill()

def submarine(cr, x, y, s=1.0, a=1.0, crush=0.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s * (1 - 0.25 * crush))
    cr.new_path(); rrect(cr, -150, -40, 300, 80, 40); cr.set_source_rgba(0.95, 0.75, 0.2, a); cr.fill()
    cr.new_path(); rrect(cr, -30, -85, 80, 50, 12); cr.fill()
    for dx in (-80, -20, 40, 100): cr.new_path(); cr.arc(dx, 0, 12, 0, 6.283); cr.set_source_rgba(0.3, 0.6, 0.85, a); cr.fill()
    cr.new_path(); cr.move_to(-150, 0); cr.line_to(-190, -35); cr.line_to(-190, 35); cr.close_path(); cr.set_source_rgba(0.85, 0.6, 0.15, a); cr.fill()
    cr.restore()

def crater(cr, x, y, r, a=1.0):
    if a <= 0: return
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, 0.55); cr.arc(0, 0, r, 0, 6.283); cr.restore()
    cr.set_source_rgba(0.3, 0.12, 0.03, 0.6 * a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, 0.55); cr.arc(0, 0, r, math.pi, 2 * math.pi); cr.restore()
    cr.set_source_rgba(1, 0.8, 0.5, 0.6 * a); cr.set_line_width(3); cr.stroke()
