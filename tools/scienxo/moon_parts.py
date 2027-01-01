"""Reusable Moon drawings (Scienxo ep012 / long012: the Moon). Work in 9:16 and 16:9.
moon() textured grey Moon with maria + craters, any phase (f = lit fraction, lit_right), optional earthshine and red eclipse tint;
moon_top() Moon seen from above in an orbit diagram, lit half facing the Sun direction; sun_rays() parallel sunlight arrows;
tide_earth() Earth with two ocean bulges; surface() grey lunar ground + black sky; lander() generic lunar lander;
flag() plain flag on a pole; footprint(); reflector() laser mirror panel; telescope() simple old refractor on a stand;
molten() glowing young planet; person_dot(); moon_face_marker()."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo

MOON_L = (0.86, 0.86, 0.84); MOON_D = (0.55, 0.55, 0.56); MARE = (0.42, 0.43, 0.46); OCEAN = (0.15, 0.45, 0.9)
COPPER = (0.78, 0.32, 0.16); LAVA = (1.0, 0.45, 0.1)

# maria (dark "seas") of the near side, as (x, y, r) in units of the Moon's radius; gives the familiar face
MARIA = [(-0.28, -0.38, 0.24), (-0.05, -0.42, 0.2), (0.18, -0.22, 0.2), (0.3, 0.02, 0.18), (0.42, -0.42, 0.13),
         (-0.45, 0.02, 0.2), (-0.55, -0.25, 0.16), (-0.2, 0.15, 0.15), (0.1, 0.22, 0.12), (-0.62, 0.32, 0.12), (0.5, 0.28, 0.1)]
CRATERS = [(0.08, 0.62, 0.07), (-0.3, 0.6, 0.05), (0.45, 0.55, 0.05), (0.6, -0.1, 0.05), (-0.1, 0.78, 0.04), (0.25, 0.75, 0.04),
           (-0.7, -0.05, 0.04), (0.7, 0.35, 0.03), (-0.45, 0.75, 0.03), (0.0, -0.75, 0.04), (0.55, -0.62, 0.03)]

def _texture(cr, x, y, r, a, rot=0.0, tint=None):
    g = cairo.RadialGradient(x - r * 0.25, y - r * 0.25, r * 0.1, x, y, r)
    c0, c1 = (MOON_L, MOON_D) if tint is None else tint
    g.add_color_stop_rgba(0, *c0, a); g.add_color_stop_rgba(1, *c1, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    mk = (MARE if tint is None else tuple(c * 0.6 for c in tint[1]))
    for (ox, oy, rr) in MARIA:
        px = ox * math.cos(rot) ; sq = max(0.0, math.cos(math.asin(clamp(abs(px), 0, 0.999)))) if rot else 1.0
        cr.new_path(); cr.save(); cr.translate(x + px * r, y + oy * r); cr.scale(max(0.3, sq), 1); cr.arc(0, 0, rr * r, 0, 6.283); cr.restore()
        cr.set_source_rgba(*mk, 0.55 * a); cr.fill()
    if r > 40:
        for (ox, oy, rr) in CRATERS:
            cr.new_path(); cr.arc(x + ox * r, y + oy * r, rr * r, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.25 * a); cr.set_line_width(max(1, r * 0.01)); cr.stroke()
            cr.new_path(); cr.arc(x + ox * r + rr * r * 0.2, y + oy * r + rr * r * 0.2, rr * r * 0.8, 0, 6.283); cr.set_source_rgba(0, 0, 0, 0.12 * a); cr.fill()

def _lit_path(cr, x, y, r, f, lit_right=True):
    s = 1 if lit_right else -1; cr.new_path(); n = 48
    for i in range(n + 1):
        th = -math.pi / 2 + math.pi * i / n; cr.line_to(x + s * r * math.cos(th), y + r * math.sin(th))
    for i in range(n + 1):
        th = math.pi / 2 - math.pi * i / n; cr.line_to(x - s * (2 * f - 1) * r * math.cos(th), y + r * math.sin(th))
    cr.close_path()

def moon(cr, x, y, r, a=1.0, f=1.0, lit_right=True, earthshine=0.0, glow=True, red=0.0, dark=0.12):
    """Moon disc. f = lit fraction (0 new .. 1 full), lit side on the right (waxing, northern sky) or left.
    earthshine lightens the dark part; red (0..1) tints the whole disc coppery (total lunar eclipse)."""
    if a <= 0 or r <= 0: return
    f = clamp(f)
    if glow and f > 0.05 and red < 0.5: glow_circle(cr, x, y, r * 1.5, (0.9, 0.92, 1.0), 0.22 * a * f)
    if red > 0:
        glow_circle(cr, x, y, r * 1.4, COPPER, 0.3 * a * red)
        _texture(cr, x, y, r, a, tint=((0.9, 0.5, 0.3), (0.55, 0.18, 0.08)))
        if red < 1:
            cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip(); _texture(cr, x, y, r, a * (1 - red)); cr.restore()
        return
    # dark side
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(dark * 0.5, dark * 0.5, dark * 0.62, a); cr.fill()
    if earthshine > 0:
        cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip(); _texture(cr, x, y, r, a * 0.28 * earthshine, tint=((0.55, 0.62, 0.8), (0.3, 0.35, 0.5))); cr.restore()
    if f <= 0.002: return
    cr.save(); _lit_path(cr, x, y, r, f, lit_right); cr.clip(); _texture(cr, x, y, r, a); cr.restore()

def moon_top(cr, x, y, r, sun_ang=math.pi, a=1.0, marker=None):
    """Moon seen from above: lit half faces direction sun_ang (radians, screen coords). marker = angle of a red 'face' dot."""
    if a <= 0: return
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.16, 0.16, 0.2, a); cr.fill()
    cr.new_path(); cr.arc(x, y, r, sun_ang - math.pi / 2, sun_ang + math.pi / 2); cr.close_path(); cr.set_source_rgba(*MOON_L, a); cr.fill()
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.35 * a); cr.set_line_width(2); cr.stroke()
    if marker is not None:
        cr.new_path(); cr.arc(x + r * 0.7 * math.cos(marker), y + r * 0.7 * math.sin(marker), r * 0.25, 0, 6.283); cr.set_source_rgba(*PINK, a); cr.fill()

def sun_rays(cr, x0, y0, x1, h, a=1.0, t=0.0, n=5, col=(1, 0.85, 0.35)):
    """Parallel sunlight arrows moving right, from x0 to x1, spread over height h centred on y0."""
    if a <= 0: return
    for i in range(n):
        yy = y0 - h / 2 + h * i / max(1, n - 1)
        cr.new_path(); cr.move_to(x0, yy); cr.line_to(x1, yy); cr.set_source_rgba(*col, 0.25 * a); cr.set_line_width(4); cr.set_dash([22, 18], -t * 80); cr.stroke(); cr.set_dash([])
        cr.new_path(); cr.move_to(x1 - 18, yy - 12); cr.line_to(x1, yy); cr.line_to(x1 - 18, yy + 12); cr.set_source_rgba(*col, 0.5 * a); cr.set_line_width(4); cr.stroke()

def tide_earth(cr, x, y, r, ang, bulge=0.25, a=1.0, t=0.0, spin=0.0):
    """Earth with an ocean envelope stretched into two bulges along angle ang."""
    if a <= 0: return
    cr.new_path(); cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(1 + bulge, 1 - bulge * 0.25); cr.arc(0, 0, r * 1.08, 0, 6.283); cr.restore()
    cr.set_source_rgba(0.25, 0.6, 1.0, 0.55 * a); cr.fill()
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.1, 0.35, 0.75, a); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    for k, (d, rr) in enumerate([(0.45, 0.35), (0.5, 0.3), (0.35, 0.25), (0.6, 0.2)]):
        th = spin + k * 1.6
        cr.new_path(); cr.arc(x + d * r * math.cos(th), y + d * r * math.sin(th), rr * r, 0, 6.283); cr.set_source_rgba(0.22, 0.62, 0.36, a); cr.fill()
    cr.restore()

def surface(cr, x0, y0, w, h, a=1.0, seed=3, sky=True):
    """Grey lunar ground from y0 down h pixels, with a black sky above if sky."""
    if a <= 0: return
    rnd = random.Random(seed)
    if sky:
        cr.new_path(); cr.rectangle(x0, y0 - 700, w, 700); cr.set_source_rgba(0.01, 0.01, 0.02, 0.9 * a); cr.fill()
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgba(0, 0.55, 0.55, 0.56, a); g.add_color_stop_rgba(1, 0.3, 0.3, 0.32, a)
    cr.new_path(); cr.move_to(x0, y0 + 20)
    for i in range(13): cr.line_to(x0 + w * i / 12, y0 + 20 * math.sin(i * 1.3 + seed) - 8)
    cr.line_to(x0 + w, y0 + h); cr.line_to(x0, y0 + h); cr.close_path(); cr.set_source(g); cr.fill()
    for i in range(14):
        cx = x0 + rnd.uniform(0.03, 0.97) * w; cy = y0 + rnd.uniform(0.2, 0.9) * h; rr = rnd.uniform(14, 50) * (0.5 + (cy - y0) / h)
        cr.new_path(); cr.save(); cr.translate(cx, cy); cr.scale(1, 0.3); cr.arc(0, 0, rr, 0, 6.283); cr.restore(); cr.set_source_rgba(0.2, 0.2, 0.22, 0.6 * a); cr.fill()
        cr.new_path(); cr.save(); cr.translate(cx, cy - rr * 0.08); cr.scale(1, 0.3); cr.arc(0, 0, rr, math.pi, 2 * math.pi); cr.restore(); cr.set_source_rgba(0.75, 0.75, 0.76, 0.5 * a); cr.set_line_width(2); cr.stroke()

def lander(cr, x, y, s=1.0, a=1.0):
    """Generic lunar lander (gold base, grey top), feet at y."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_line_width(6); cr.set_source_rgba(0.75, 0.75, 0.78, a)
    for sx in (-1, 1):
        cr.new_path(); cr.move_to(sx * 45, -70); cr.line_to(sx * 95, 0); cr.stroke()
        cr.new_path(); cr.save(); cr.translate(sx * 95, 0); cr.scale(1, 0.35); cr.arc(0, 0, 16, 0, 6.283); cr.restore(); cr.fill()
    cr.new_path(); cr.move_to(-60, -110); cr.line_to(60, -110); cr.line_to(70, -60); cr.line_to(-70, -60); cr.close_path()
    g = cairo.LinearGradient(-70, 0, 70, 0); g.add_color_stop_rgba(0, 0.75, 0.55, 0.15, a); g.add_color_stop_rgba(0.5, 1, 0.85, 0.4, a); g.add_color_stop_rgba(1, 0.7, 0.5, 0.12, a)
    cr.set_source(g); cr.fill()
    cr.new_path(); cr.move_to(-50, -110); cr.line_to(-40, -175); cr.line_to(25, -185); cr.line_to(55, -150); cr.line_to(50, -110); cr.close_path()
    cr.set_source_rgba(0.78, 0.78, 0.8, a); cr.fill()
    cr.new_path(); cr.move_to(-28, -160); cr.line_to(-10, -140); cr.line_to(-34, -135); cr.close_path(); cr.set_source_rgba(0.1, 0.12, 0.2, a); cr.fill()
    cr.new_path(); cr.move_to(10, -185); cr.line_to(10, -215); cr.set_line_width(3); cr.set_source_rgba(0.8, 0.8, 0.82, a); cr.stroke()
    cr.restore()

def flag(cr, x, y, h=200, a=1.0, col=CYAN):
    """Plain flag on a pole, foot at (x, y)."""
    if a <= 0: return
    cr.new_path(); cr.move_to(x, y); cr.line_to(x, y - h); cr.set_source_rgba(0.85, 0.85, 0.88, a); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.rectangle(x, y - h, h * 0.6, h * 0.38); cr.set_source_rgba(*col, a); cr.fill()
    for i in range(3):
        cr.new_path(); cr.rectangle(x, y - h + h * 0.38 * (i * 2 + 1) / 6, h * 0.6, h * 0.38 / 6); cr.set_source_rgba(1, 1, 1, 0.5 * a); cr.fill()

def footprint(cr, x, y, s=1.0, a=1.0, rot=0.0):
    """Boot print with tread ridges, seen from above."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.new_path(); rrect(cr, -45, -120, 90, 240, 45); cr.set_source_rgba(0.22, 0.22, 0.24, a); cr.fill()
    for i in range(9):
        yy = -100 + i * 24; cr.new_path(); cr.move_to(-36, yy); cr.line_to(36, yy); cr.set_source_rgba(0.5, 0.5, 0.52, a); cr.set_line_width(7); cr.stroke()
    cr.restore()

def reflector(cr, x, y, s=1.0, a=1.0, glow=0.0):
    """Laser retroreflector panel (grid of prisms) on little legs, base at y."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.move_to(-40, 0); cr.line_to(-30, -40); cr.move_to(40, 0); cr.line_to(30, -40); cr.set_source_rgba(0.7, 0.7, 0.72, a); cr.set_line_width(5); cr.stroke()
    cr.save(); cr.translate(0, -70); cr.rotate(-0.35)
    cr.new_path(); rrect(cr, -70, -40, 140, 80, 6); cr.set_source_rgba(0.75, 0.75, 0.78, a); cr.fill()
    for i in range(6):
        for j in range(3):
            cr.new_path(); cr.arc(-52 + i * 21, -22 + j * 22, 8, 0, 6.283); cr.set_source_rgba(0.2, 0.3, 0.5, a); cr.fill()
    if glow > 0: glow_circle(cr, 0, 0, 90, (1, 0.2, 0.2), 0.7 * glow * a)
    cr.restore(); cr.restore()

def telescope(cr, x, y, s=1.0, a=1.0, ang=-0.6):
    """Simple old refractor on a tripod, tripod top at (x, y)."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_line_width(7); cr.set_source_rgba(0.55, 0.35, 0.2, a)
    for dx in (-70, 0, 70):
        cr.new_path(); cr.move_to(0, 0); cr.line_to(dx, 190); cr.stroke()
    cr.save(); cr.rotate(ang)
    cr.new_path(); cr.move_to(-110, -16); cr.line_to(150, -24); cr.line_to(150, 24); cr.line_to(-110, 16); cr.close_path()
    g = cairo.LinearGradient(0, -24, 0, 24); g.add_color_stop_rgba(0, 0.85, 0.62, 0.3, a); g.add_color_stop_rgba(1, 0.5, 0.32, 0.12, a)
    cr.set_source(g); cr.fill()
    cr.new_path(); cr.rectangle(145, -28, 14, 56); cr.set_source_rgba(0.9, 0.75, 0.4, a); cr.fill()
    cr.restore(); cr.restore()

def molten(cr, x, y, r, a=1.0, t=0.0, seed=2, col=LAVA):
    """Glowing young planet with a molten surface."""
    if a <= 0 or r <= 0: return
    glow_circle(cr, x, y, r * 1.5, col, 0.35 * a)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.75, 0.35, a); g.add_color_stop_rgba(1, 0.55, 0.12, 0.03, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip(); rnd = random.Random(seed)
    for i in range(14):
        px = x + rnd.uniform(-r, r) + 8 * math.sin(t + i); py = y + rnd.uniform(-r, r)
        cr.new_path(); cr.arc(px, py, r * rnd.uniform(0.06, 0.18), 0, 6.283); cr.set_source_rgba(0.25, 0.06, 0.02, 0.5 * a); cr.fill()
    cr.restore()

def person_dot(cr, x, y, s=1.0, a=1.0, col=AMBER):
    """Tiny standing person (for tide and sky scenes)."""
    if a <= 0: return
    cr.new_path(); cr.arc(x, y - 30 * s, 9 * s, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); rrect(cr, x - 8 * s, y - 20 * s, 16 * s, 24 * s, 6 * s); cr.fill()
    cr.new_path(); cr.move_to(x - 5 * s, y + 2 * s); cr.line_to(x - 7 * s, y + 18 * s); cr.move_to(x + 5 * s, y + 2 * s); cr.line_to(x + 7 * s, y + 18 * s)
    cr.set_source_rgba(*col, a); cr.set_line_width(5 * s); cr.stroke()
