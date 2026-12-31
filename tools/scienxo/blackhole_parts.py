"""Reusable black-hole drawings (Scienxo, ep011 / long011). Work in 9:16 and 16:9.
black_hole(x, y, r, a, t, tilt, disk, glow): shadow + photon ring + accretion disc (back part lensed over the top).
spacetime_grid(cx, cy, w, h, depth, a, mass_r, wells=[(x,depth)]): a rubber-sheet grid with a dip.
bent_ray(), clock(t_hand), eht_ring(), collapse_star(p), marble(), stretch_body(), gw_rings(), pair(), jets()."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo

DISK_HOT = (1.0, 0.92, 0.7); DISK = (1.0, 0.62, 0.22); DISK_D = (0.85, 0.3, 0.1); RING = (1.0, 0.85, 0.55)
VIOLET = (0.62, 0.45, 1.0)

def _ellipse(cr, x, y, rx, ry):
    cr.save(); cr.translate(x, y); cr.scale(rx, max(0.01, ry)); cr.arc(0, 0, 1, 0, 6.283); cr.restore()

def _disc_band(cr, x, y, r_in, r_out, tilt, a, t, half):
    """Draw the accretion disc as rings of particles. half: 'back' (y<0) or 'front' (y>=0) or 'all'."""
    n_r = 14
    for i in range(n_r):
        f = i / (n_r - 1); rr = r_in + (r_out - r_in) * f
        col = tuple(DISK_HOT[k] + (DISK_D[k] - DISK_HOT[k]) * f for k in range(3))
        w = (r_out - r_in) / (n_r - 1) + 0.6
        spd = 1.6 / (0.6 + f * 1.6)
        segs = 72
        for s in range(segs):
            a0 = s / segs * 2 * math.pi + t * spd; a1 = a0 + 2 * math.pi / segs
            mid = (a0 + a1) / 2; sy = math.sin(mid)
            if half == "back" and sy > 0: continue
            if half == "front" and sy <= 0: continue
            # Doppler beaming: the side moving towards us (left) is brighter
            dop = 0.55 + 0.45 * (-math.cos(mid))
            flick = 0.85 + 0.15 * math.sin(3 * mid + i * 0.9 + t * 2)
            cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, tilt); cr.arc(0, 0, rr, a0, a1); cr.restore()
            cr.set_source_rgba(*col, a * (0.35 + 0.6 * dop) * flick * (1 - 0.5 * f)); cr.set_line_width(w); cr.stroke()

def black_hole(cr, x, y, r, a=1.0, t=0.0, tilt=0.22, disk=True, glow=1.0, lensed=True):
    """r = shadow radius. Disc runs from ~1.5 r to ~3.6 r."""
    if a <= 0 or r <= 0: return
    glow_circle(cr, x, y, r * 4.2, DISK, 0.22 * a * glow)
    if disk:
        _disc_band(cr, x, y, r * 1.45, r * 3.6, tilt, a, t, "back")
        if lensed:   # light from the far side of the disc, bent up over the top (and a thin band under)
            for i in range(22):
                f = i / 21; rr = r * (1.08 + 0.55 * f)
                cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, 0.92); cr.arc(0, 0, rr, math.pi, 2 * math.pi); cr.restore()
                cr.set_source_rgba(*(DISK if f > 0.4 else DISK_HOT), a * 0.3 * (1 - f * 0.85)); cr.set_line_width(r * 0.045); cr.stroke()
            cr.new_path(); cr.arc(x, y, r * 1.12, 0.2, math.pi - 0.2); cr.set_source_rgba(*DISK_HOT, a * 0.3); cr.set_line_width(r * 0.12); cr.stroke()
    # shadow + photon ring
    glow_circle(cr, x, y, r * 1.35, RING, 0.55 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0, 0, 0, a); cr.fill()
    cr.new_path(); cr.arc(x, y, r * 1.02, 0, 6.283); cr.set_source_rgba(*RING, 0.9 * a); cr.set_line_width(max(1.5, r * 0.035)); cr.stroke()
    if disk: _disc_band(cr, x, y, r * 1.45, r * 3.6, tilt, a, t, "front")

def bare_hole(cr, x, y, r, a=1.0, ring=True):
    """A plain black disc with a thin photon ring (no disc)."""
    if a <= 0 or r <= 0: return
    if ring: glow_circle(cr, x, y, r * 1.5, RING, 0.35 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0, 0, 0, a); cr.fill()
    if ring:
        cr.new_path(); cr.arc(x, y, r * 1.03, 0, 6.283); cr.set_source_rgba(*RING, 0.8 * a); cr.set_line_width(max(1.5, r * 0.05)); cr.stroke()

def well_depth(d, depth, width):
    return depth * width ** 2 / (d * d + width ** 2)

def spacetime_grid(cr, cx, cy, w, h, depth, a=1.0, width=None, wells=None, col=CYAN, n=17, lw=2.5):
    """Perspective grid of a sheet seen from above-front; 'wells' = list of (dx, dz, depth, width) dips (sheet coords -1..1)."""
    if wells is None: wells = [(0, 0, depth, width or 0.22)]
    def proj(u, v):            # u: -1..1 across, v: -1 (far) .. 1 (near)
        dz = sum(well_depth(math.hypot(u - wx, v - wz), d, wd) for (wx, wz, d, wd) in wells)
        persp = 0.72 + 0.28 * (v + 1) / 2
        return cx + u * w / 2 * persp, cy + v * h / 2 + dz
    if a <= 0: return proj
    cr.set_line_width(lw)
    for i in range(n):
        u = -1 + 2 * i / (n - 1)
        cr.new_path()
        for j in range(61):
            v = -1 + 2 * j / 60; px, py = proj(u, v)
            (cr.move_to if j == 0 else cr.line_to)(px, py)
        cr.set_source_rgba(*col, 0.55 * a); cr.stroke()
        v = u; cr.new_path()
        for j in range(61):
            uu = -1 + 2 * j / 60; px, py = proj(uu, v)
            (cr.move_to if j == 0 else cr.line_to)(px, py)
        cr.set_source_rgba(*col, 0.55 * a * (0.5 + 0.5 * (v + 1) / 2)); cr.stroke()
    return proj

def bent_ray(cr, x0, y0, x1, y1, bx, by, col, a=1.0, t=0.0, width=5, grow=1.0):
    """Quadratic light ray from (x0,y0) to (x1,y1) bent through control point (bx,by), with moving photons."""
    if a <= 0: return
    def pt(s):
        return ((1 - s) ** 2 * x0 + 2 * (1 - s) * s * bx + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * by + s * s * y1)
    cr.new_path(); N = 50
    for i in range(int(N * grow) + 1):
        px, py = pt(i / N); (cr.move_to if i == 0 else cr.line_to)(px, py)
    cr.set_source_rgba(*col, 0.7 * a); cr.set_line_width(width); cr.stroke()
    for k in range(4):
        s = (t * 0.35 + k / 4) % 1
        if s <= grow:
            px, py = pt(s); glow_circle(cr, px, py, width * 4, col, 0.9 * a)

def clock(cr, x, y, r, hand, a=1.0, col=WHITE, face=(0.05, 0.08, 0.2)):
    """hand: number of turns of the minute hand."""
    if a <= 0: return
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*face, 0.95 * a); cr.fill_preserve()
    cr.set_source_rgba(*col, a); cr.set_line_width(max(2, r * 0.07)); cr.stroke()
    for k in range(12):
        ang = k * math.pi / 6; r0 = r * (0.78 if k % 3 else 0.7)
        cr.new_path(); cr.move_to(x + r0 * math.cos(ang), y + r0 * math.sin(ang)); cr.line_to(x + r * 0.88 * math.cos(ang), y + r * 0.88 * math.sin(ang))
        cr.set_line_width(max(1.5, r * 0.04)); cr.stroke()
    for frac, L, wdt, c in ((hand / 12, 0.5, 0.08, col), (hand, 0.78, 0.05, AMBER)):
        ang = -math.pi / 2 + frac * 2 * math.pi
        cr.new_path(); cr.move_to(x, y); cr.line_to(x + r * L * math.cos(ang), y + r * L * math.sin(ang))
        cr.set_source_rgba(*c, a); cr.set_line_width(max(2, r * wdt)); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.new_path(); cr.arc(x, y, r * 0.07, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill()

def eht_ring(cr, x, y, r, a=1.0, t=0.0, bright_angle=math.pi / 2, blur=1.0):
    """A blurry glowing ring around a dark centre, brighter on one side (like the radio images)."""
    if a <= 0: return
    cr.new_path(); cr.arc(x, y, r * 2.2, 0, 6.283); cr.set_source_rgba(0.08, 0.02, 0.0, a); cr.fill()
    for k in range(48):
        ang = k / 48 * 2 * math.pi
        bright = 0.45 + 0.55 * max(0, math.cos(ang - bright_angle)) ** 1.5
        px, py = x + r * math.cos(ang), y + r * math.sin(ang)
        glow_circle(cr, px, py, r * 0.55 * blur, (1, 0.55 + 0.35 * bright, 0.15 + 0.3 * bright), 0.28 * a * bright)
    glow_circle(cr, x, y, r * 0.75, (0, 0, 0), 0.85 * a)

def collapse_star(cr, x, y, r, p, a=1.0, t=0.0):
    """A big star (p=0) whose core collapses (p 0..1) while outer layers blast away (supernova at p~0.5..1)."""
    if a <= 0: return
    if p < 0.45:
        q = p / 0.45
        rr = r * (1 - 0.15 * q)
        glow_circle(cr, x, y, rr * 1.8, (0.6, 0.75, 1.0), 0.45 * a)
        g = cairo.RadialGradient(x, y, 0, x, y, rr); g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(0.5, 0.75, 0.85, 1, a); g.add_color_stop_rgba(1, 0.35, 0.5, 1, a)
        cr.new_path(); cr.arc(x, y, rr, 0, 6.283); cr.set_source(g); cr.fill()
        # core shrinking
        cr.new_path(); cr.arc(x, y, r * 0.35 * (1 - 0.8 * q), 0, 6.283); cr.set_source_rgba(1, 0.85, 0.4, a); cr.fill()
        for k in range(10):
            ang = k * 0.628 + t; arr_r = rr * (1.25 - 0.2 * ((t * 1.5 + k * 0.1) % 1))
            cr.new_path(); cr.move_to(x + arr_r * math.cos(ang), y + arr_r * math.sin(ang)); cr.line_to(x + (arr_r - r * 0.25) * math.cos(ang), y + (arr_r - r * 0.25) * math.sin(ang))
            cr.set_source_rgba(*PINK, 0.8 * a * q); cr.set_line_width(5); cr.stroke()
    else:
        q = (p - 0.45) / 0.55
        glow_circle(cr, x, y, r * (1 + 3 * q), (1, 0.9, 0.7), a * (1 - q) * 0.9)
        rnd = random.Random(4)
        for k in range(60):
            ang = rnd.random() * 6.283; sp = rnd.uniform(0.8, 1.6)
            d = r * (0.4 + 2.6 * q * sp)
            col = rnd.choice([(1, 0.6, 0.3), (0.6, 0.7, 1.0), (1, 0.85, 0.5)])
            glow_circle(cr, x + d * math.cos(ang), y + d * math.sin(ang), r * 0.18, col, a * (1 - q * 0.8) * 0.7)
        bare_hole(cr, x, y, r * 0.22 * ease(prog(q, 0.2, 0.5)), a)

def marble(cr, x, y, r, a=1.0):
    if a <= 0: return
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 0.8, 0.95, 1, a); g.add_color_stop_rgba(0.6, 0.2, 0.5, 0.85, a); g.add_color_stop_rgba(1, 0.05, 0.15, 0.4, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    cr.new_path(); cr.save(); cr.translate(x - r * 0.35, y - r * 0.4); cr.scale(1, 0.6); cr.arc(0, 0, r * 0.25, 0, 6.283); cr.restore()
    cr.set_source_rgba(1, 1, 1, 0.7 * a); cr.fill()

def gw_rings(cr, x, y, t, a=1.0, n=6, spacing=70, col=VIOLET, tilt=0.45, r0=60):
    if a <= 0: return
    for k in range(n):
        ph = (t * 0.8 + k / n) % 1; rr = r0 + ph * spacing * n
        cr.new_path(); _ellipse(cr, x, y, rr, rr * tilt)
        cr.set_source_rgba(*col, a * 0.7 * (1 - ph)); cr.set_line_width(4); cr.stroke()

def binary(cr, x, y, sep, r1, r2, ang, a=1.0, t=0.0, tilt=0.45):
    """Two black holes orbiting their common centre."""
    m1, m2 = r1, r2; d1 = sep * m2 / (m1 + m2); d2 = sep * m1 / (m1 + m2)
    p1 = (x + d1 * math.cos(ang), y + d1 * math.sin(ang) * tilt)
    p2 = (x - d2 * math.cos(ang), y - d2 * math.sin(ang) * tilt)
    for (px, py), rr in sorted([(p1, r1), (p2, r2)], key=lambda q: q[0][1]):
        bare_hole(cr, px, py, rr, a)
    return p1, p2

def jets(cr, x, y, L, a=1.0, t=0.0, col=(0.55, 0.75, 1.0), angle=0.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(angle)
    for sgn in (-1, 1):
        for k in range(12):
            f = ((t * 1.2 + k / 12) % 1); yy = sgn * L * f
            glow_circle(cr, 0, yy, 18 + 40 * f, col, a * 0.6 * (1 - f))
        g = cairo.LinearGradient(0, 0, 0, sgn * L); g.add_color_stop_rgba(0, *col, 0.8 * a); g.add_color_stop_rgba(1, *col, 0)
        cr.new_path(); cr.move_to(-10, 0); cr.line_to(-40, sgn * L); cr.line_to(40, sgn * L); cr.line_to(10, 0); cr.close_path(); cr.set_source(g); cr.fill()
    cr.restore()

def pair(cr, x, y, sep, a=1.0, col1=CYAN, col2=PINK, r=12):
    """A particle / antiparticle pair."""
    if a <= 0: return
    glow_circle(cr, x - sep / 2, y, r * 2.5, col1, 0.6 * a); glow_circle(cr, x + sep / 2, y, r * 2.5, col2, 0.6 * a)
    for px, c in ((x - sep / 2, col1), (x + sep / 2, col2)):
        cr.new_path(); cr.arc(px, y, r, 0, 6.283); cr.set_source_rgba(*c, a); cr.fill()

def stretch_body(cr, x, y, s, sx, sy, a=1.0, t=0.0):
    """Generic astronaut (from space_parts) stretched: sx across, sy along."""
    from space_parts import astronaut
    cr.save(); cr.translate(x, y); cr.scale(sx, sy); astronaut(cr, 0, 0, s, a, t); cr.restore()

def cannon_ball(cr, x0, y0, planet_r, speed, t, a=1.0, col=AMBER):
    """Ball thrown up from the top of a planet at x0,y0; speed <1 falls back, >=1 escapes. Returns (x, y)."""
    h = planet_r * (speed ** 2) * 2.2 * math.sin(min(math.pi / 2, t * 1.2)) if speed >= 1 else planet_r * speed * 1.6 * math.sin(min(math.pi, t * 1.6))
    if speed >= 1: h = planet_r * t * 1.2 * speed
    py = y0 - max(0, h)
    glow_circle(cr, x0, py, 26, col, 0.6 * a); cr.new_path(); cr.arc(x0, py, 12, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    return x0, py
