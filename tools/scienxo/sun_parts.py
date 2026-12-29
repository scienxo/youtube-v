"""Reusable Sun drawings (Scienxo ep009 / long009: the Sun). Work in 9:16 and 16:9.
sun_disc() textured photosphere with limb darkening, granules and optional sunspots; corona(); sun_cutaway() layered wedge
(core / radiative / convective / photosphere / chromosphere) with highlight; granule_field(); sunspot(); prominence();
proton()/neutron()/helium(); gamma(); probe() (generic solar probe with heat shield); red_giant(); white_dwarf();
planetary_nebula(); field_lines() (Earth's magnetosphere); aurora(); thermometer(); nebula_cloud(); coin(); door()."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import (clamp, ease, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY)
import cairocffi as cairo
from space_parts import star, starfield, earth, moon_ball, wave, photon_ray, arrow2, SUNC, RED, SKY, STAR_COLS

CORE = (1.0, 0.97, 0.8); RADC = (1.0, 0.72, 0.25); CONVC = (0.95, 0.45, 0.12); PHOTO = (1.0, 0.62, 0.18)
CHROMO = (1.0, 0.35, 0.45); SPOT = (0.35, 0.12, 0.05); PROTON = (0.95, 0.35, 0.4); NEUTRON = (0.65, 0.7, 0.8)
GIANT = (0.95, 0.35, 0.2); AUR = (0.3, 1.0, 0.55)

def _granules(cr, x, y, r, t, a, cell=None, seed=9):
    """Bright cells with dark lanes, clipped to a circle of radius r."""
    cell = cell or max(10, r / 9); rnd = random.Random(seed)
    n = int((2 * r / cell) ** 2 * 1.2)
    for i in range(n):
        px, py = x + rnd.uniform(-r, r), y + rnd.uniform(-r, r)
        ph = rnd.uniform(0, 6.283); life = 0.5 + 0.5 * math.sin(t * 0.6 + ph)
        rr = cell * (0.35 + 0.25 * life)
        g = cairo.RadialGradient(px, py, 0, px, py, rr)
        g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.35 * a * life); g.add_color_stop_rgba(1, 1, 0.7, 0.2, 0)
        cr.new_path(); cr.arc(px, py, rr, 0, 6.283); cr.set_source(g); cr.fill()

def corona(cr, x, y, r, a=1.0, t=0.0, col=(1, 0.97, 0.9), streamers=True):
    if a <= 0: return
    glow_circle(cr, x, y, r * 2.4, col, 0.25 * a); glow_circle(cr, x, y, r * 1.5, col, 0.5 * a)
    if streamers:
        cr.save(); cr.translate(x, y)
        for k in range(14):
            ang = k * 6.283 / 14 + 0.2 * math.sin(k * 1.7); L_ = r * (1.6 + 0.9 * abs(math.sin(k * 2.3 + t * 0.15)))
            cr.save(); cr.rotate(ang); cr.new_path(); cr.move_to(r * 0.9, -r * 0.12); cr.curve_to(r * 1.3, -r * 0.05, L_ * 0.8, -r * 0.02, L_, 0)
            cr.curve_to(L_ * 0.8, r * 0.02, r * 1.3, r * 0.05, r * 0.9, r * 0.12); cr.close_path()
            g = cairo.LinearGradient(r * 0.9, 0, L_, 0); g.add_color_stop_rgba(0, *col, 0.55 * a); g.add_color_stop_rgba(1, *col, 0)
            cr.set_source(g); cr.fill(); cr.restore()
        cr.restore()

def sun_disc(cr, x, y, r, a=1.0, t=0.0, spots=(), glow=True, rot=0.0, gran=True):
    """Photosphere with limb darkening. spots: list of (lat, lon0, size) in radians/fraction of r; rot advances longitude."""
    if a <= 0 or r <= 0: return
    if glow: glow_circle(cr, x, y, r * 2.2, SUNC, 0.35 * a); glow_circle(cr, x, y, r * 1.35, (1, 0.85, 0.5), 0.5 * a)
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.95, 0.72, a); g.add_color_stop_rgba(0.7, 1, 0.74, 0.28, a); g.add_color_stop_rgba(1, 0.92, 0.42, 0.1, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    if gran and r > 60: _granules(cr, x, y, r, t, a)
    for (lat, lon0, size) in spots:
        lon = lon0 + rot * (1 - 0.35 * math.sin(lat) ** 2)        # differential rotation
        lon = (lon + math.pi) % (2 * math.pi) - math.pi
        if abs(lon) > math.pi / 2: continue
        sx = x + r * math.cos(lat) * math.sin(lon); sy = y - r * math.sin(lat)
        squash = math.cos(lon)
        sunspot(cr, sx, sy, size * r, a, squash)
    cr.restore()

def sunspot(cr, x, y, r, a=1.0, squash=1.0):
    cr.save(); cr.translate(x, y); cr.scale(max(0.15, squash), 1)
    cr.new_path(); cr.arc(0, 0, r, 0, 6.283); cr.set_source_rgba(0.6, 0.25, 0.06, 0.85 * a); cr.fill()
    cr.new_path(); cr.arc(0, 0, r * 0.55, 0, 6.283); cr.set_source_rgba(*SPOT, a); cr.fill()
    cr.restore()

LAYERS = [("core", 0.25, CORE), ("radiative", 0.70, RADC), ("convective", 1.0, CONVC)]

def sun_cutaway(cr, x, y, r, a=1.0, t=0.0, hi=None, cut=(-1.25, 0.2), labels=None, label_size=34):
    """Sun with a wedge removed showing layers. hi: 'core'|'radiative'|'convective'|'photosphere'|'chromosphere' gets a pulse.
    labels: dict name -> (lx, ly) label anchor; drawn with leader lines."""
    if a <= 0: return
    a0, a1 = cut
    sun_disc(cr, x, y, r, a, t)
    # wedge
    pulse = 0.5 + 0.5 * math.sin(t * 4)
    for name, f, col in reversed(LAYERS):
        cr.new_path(); cr.move_to(x, y); cr.arc(x, y, r * f, a0, a1); cr.close_path()
        k = 1.0 if hi in (None, name) else 0.75
        cr.set_source_rgba(col[0] * k, col[1] * k, col[2] * k, a); cr.fill()
        if name == "convective":   # convection loops
            cr.save(); cr.new_path(); cr.move_to(x, y); cr.arc(x, y, r * 0.98, a0, a1); cr.close_path(); cr.clip()
            for i in range(9):
                ang = a0 + (a1 - a0) * (i + 0.5) / 9; rm = r * 0.85
                cx_, cy_ = x + rm * math.cos(ang), y + rm * math.sin(ang)
                cr.new_path(); cr.arc(cx_, cy_, r * 0.09, 0, 6.283); cr.set_source_rgba(1, 0.75, 0.3, 0.45 * a * k); cr.set_line_width(max(2, r * 0.012)); cr.stroke()
                ph = (t * 0.5 + i * 0.3) % 1; da = ph * 6.283 * (1 if i % 2 else -1)
                glow_circle(cr, cx_ + r * 0.09 * math.cos(da), cy_ + r * 0.09 * math.sin(da), r * 0.025, (1, 0.9, 0.6), 0.9 * a * k)
            cr.restore()
        if name == "radiative" and hi == "radiative":  # zig-zag photons
            rnd = random.Random(int(t * 3))
            for i in range(10):
                ang = rnd.uniform(a0 + 0.1, a1 - 0.1); rr = rnd.uniform(0.3, 0.65) * r
                glow_circle(cr, x + rr * math.cos(ang), y + rr * math.sin(ang), r * 0.03, (1, 1, 0.9), 0.8 * a)
        if hi == name:
            cr.new_path(); cr.move_to(x, y); cr.arc(x, y, r * f, a0, a1); cr.close_path()
            cr.set_source_rgba(1, 1, 1, (0.25 + 0.35 * pulse) * a); cr.set_line_width(max(3, r * 0.015)); cr.stroke()
    glow_circle(cr, x, y, r * 0.25, (1, 1, 0.9), (0.6 + 0.3 * pulse if hi == "core" else 0.4) * a)
    # photosphere rim + chromosphere
    cr.new_path(); cr.arc(x, y, r, a0, a1); cr.set_source_rgba(1, 0.9, 0.5, a); cr.set_line_width(max(3, r * 0.02)); cr.stroke()
    cr.new_path(); cr.arc(x, y, r * 1.03, 0, 6.283); cr.set_source_rgba(*CHROMO, 0.55 * a); cr.set_line_width(max(2, r * 0.02)); cr.stroke()
    if labels:
        for name, (lx, ly) in labels.items():
            fr = {"core": 0.12, "radiative": 0.48, "convective": 0.86, "photosphere": 1.0, "chromosphere": 1.03}[name]
            ang = (a0 + a1) / 2 + (0.25 if name in ("photosphere", "chromosphere") else 0)
            px, py = x + r * fr * math.cos(ang), y + r * fr * math.sin(ang)
            col = WHITE if hi in (None, name) else SOFT
            cr.new_path(); cr.move_to(px, py); cr.line_to(lx, ly); cr.set_source_rgba(*col, 0.8 * a); cr.set_line_width(3); cr.stroke()
            cr.new_path(); cr.arc(px, py, 7, 0, 6.283); cr.fill()
            pill(cr, name.upper(), lx, ly, label_size, NAVY, AMBER if hi == name else (CYAN if hi is None else SOFT), a)

def granule_field(cr, x0, y0, w, h, a=1.0, t=0.0, cell=90, seed=4):
    """Close-up of the photosphere: polygon-ish bright cells separated by dark lanes."""
    cr.save(); cr.new_path(); rrect(cr, x0, y0, w, h, 30); cr.clip()
    cr.set_source_rgba(0.55, 0.2, 0.04, a); cr.paint()
    rnd = random.Random(seed); cols = int(w / cell) + 2; rows = int(h / cell) + 2
    for i in range(cols):
        for j in range(rows):
            cx = x0 + (i + rnd.uniform(-0.3, 0.3)) * cell; cy = y0 + (j + rnd.uniform(-0.3, 0.3) + (0.5 if i % 2 else 0)) * cell
            ph = rnd.uniform(0, 6.283); life = 0.5 + 0.5 * math.sin(t * 0.7 + ph)
            rr = cell * (0.38 + 0.12 * life)
            g = cairo.RadialGradient(cx, cy, 0, cx, cy, rr)
            g.add_color_stop_rgba(0, 1, 0.95, 0.7, a); g.add_color_stop_rgba(0.6, 1, 0.72, 0.25, a); g.add_color_stop_rgba(1, 0.75, 0.32, 0.06, 0)
            cr.new_path()
            n = 7
            for k in range(n):
                ang = k / n * 6.283 + ph; q = rr * (0.85 + 0.15 * math.sin(k * 2.1 + ph))
                (cr.move_to if k == 0 else cr.line_to)(cx + q * math.cos(ang), cy + q * math.sin(ang))
            cr.close_path(); cr.set_source(g); cr.fill()
    cr.restore()

def prominence(cr, x, y, span, h, a=1.0, t=0.0, col=CHROMO, width=14):
    """A glowing arch of plasma from (x-span/2, y) to (x+span/2, y)."""
    if a <= 0: return
    for k in range(3):
        wob = 6 * math.sin(t * 2 + k)
        cr.new_path(); cr.move_to(x - span / 2, y); cr.curve_to(x - span / 2 + wob, y - h * 1.3, x + span / 2 - wob, y - h * 1.3, x + span / 2, y)
        cr.set_source_rgba(*col, a * (0.9 - k * 0.25)); cr.set_line_width(width * (1 + k * 0.8)); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

def proton(cr, x, y, r, a=1.0, sign=True):
    glow_circle(cr, x, y, r * 1.8, PROTON, 0.35 * a)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r); g.add_color_stop_rgba(0, 1, 0.75, 0.75, a); g.add_color_stop_rgba(1, *PROTON, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    if sign and r > 12:
        cr.new_path(); cr.move_to(x - r * 0.45, y); cr.line_to(x + r * 0.45, y); cr.move_to(x, y - r * 0.45); cr.line_to(x, y + r * 0.45)
        cr.set_source_rgba(1, 1, 1, a); cr.set_line_width(r * 0.16); cr.stroke()

def neutron(cr, x, y, r, a=1.0):
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r); g.add_color_stop_rgba(0, 0.9, 0.93, 1, a); g.add_color_stop_rgba(1, *NEUTRON, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()

def helium(cr, x, y, r, a=1.0, t=0.0):
    """Helium-4 nucleus: 2 protons + 2 neutrons."""
    glow_circle(cr, x, y, r * 3, (1, 0.9, 0.5), 0.35 * a)
    d = r * 0.62; rot = t * 0.8
    pts = [(math.cos(rot + k * 1.5708) * d, math.sin(rot + k * 1.5708) * d) for k in range(4)]
    for k, (px, py) in enumerate(pts):
        if k % 2: neutron(cr, x + px, y + py, r * 0.62, a)
        else: proton(cr, x + px, y + py, r * 0.62, a, sign=False)

def gamma(cr, x0, y0, x1, y1, a=1.0, t=0.0, col=(1, 1, 0.7), amp=12, lam=26):
    """Squiggly gamma-ray photon with an arrow head."""
    if a <= 0: return
    L_ = math.hypot(x1 - x0, y1 - y0); ang = math.atan2(y1 - y0, x1 - x0)
    cr.save(); cr.translate(x0, y0); cr.rotate(ang); cr.new_path()
    for i in range(int(L_ - 20)):
        yy = amp * math.sin(2 * math.pi * i / lam - t * 10)
        (cr.move_to if i == 0 else cr.line_to)(i, yy)
    cr.set_source_rgba(*col, a); cr.set_line_width(4); cr.stroke()
    cr.new_path(); cr.move_to(L_, 0); cr.line_to(L_ - 22, -12); cr.line_to(L_ - 22, 12); cr.close_path(); cr.fill()
    cr.restore()

def probe(cr, x, y, s=1.0, a=1.0, t=0.0, heat=0.0, facing=-1):
    """Generic solar probe: round heat shield facing the Sun (facing=-1: Sun to the left), body, solar wings, antenna."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s * (-facing), s)
    # body
    cr.new_path(); rrect(cr, -40, -60, 110, 120, 14); cr.set_source_rgba(0.55, 0.58, 0.66, a); cr.fill()
    cr.new_path(); rrect(cr, -30, -48, 88, 96, 10); cr.set_source_rgba(0.85, 0.75, 0.4, a); cr.fill()   # gold foil
    # wings
    for sy in (-1, 1):
        cr.new_path(); cr.move_to(10, sy * 60); cr.line_to(30, sy * 140); cr.line_to(70, sy * 140); cr.line_to(50, sy * 60); cr.close_path()
        cr.set_source_rgba(0.15, 0.3, 0.6, a); cr.fill()
        cr.new_path(); cr.move_to(20, sy * 100); cr.line_to(60, sy * 100); cr.set_source_rgba(*SOFT, 0.6 * a); cr.set_line_width(2); cr.stroke()
    cr.new_path(); cr.move_to(70, 0); cr.line_to(140, -40); cr.set_source_rgba(*SOFT, a); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.arc(140, -40, 12, 0, 6.283); cr.fill()
    # struts + shield
    cr.new_path(); cr.move_to(-40, -40); cr.line_to(-80, -90); cr.move_to(-40, 40); cr.line_to(-80, 90); cr.set_source_rgba(*SOFT, a); cr.set_line_width(5); cr.stroke()
    if heat > 0: glow_circle(cr, -100, 0, 170, (1, 0.55, 0.2), 0.7 * heat * a)
    cr.new_path(); cr.save(); cr.translate(-92, 0); cr.scale(0.28, 1); cr.arc(0, 0, 150, 0, 6.283); cr.restore()
    g = cairo.LinearGradient(-130, 0, -60, 0)
    hc = (0.95, 0.95, 0.92) if heat <= 0 else (1, 0.7 - 0.2 * heat, 0.35 - 0.2 * heat)
    g.add_color_stop_rgba(0, *hc, a); g.add_color_stop_rgba(1, 0.55, 0.55, 0.55, a)
    cr.set_source(g); cr.fill()
    cr.restore()

def red_giant(cr, x, y, r, a=1.0, t=0.0):
    if a <= 0: return
    glow_circle(cr, x, y, r * 1.8, GIANT, 0.35 * a)
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 1, 0.65, 0.35, a); g.add_color_stop_rgba(0.8, 0.95, 0.35, 0.18, a); g.add_color_stop_rgba(1, 0.7, 0.15, 0.1, a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    rnd = random.Random(3)
    for i in range(18):
        px, py = x + rnd.uniform(-r, r), y + rnd.uniform(-r, r); rr = r * rnd.uniform(0.12, 0.3)
        glow_circle(cr, px, py, rr * (1 + 0.15 * math.sin(t + i)), (1, 0.6, 0.3), 0.35 * a)
    cr.restore()

def white_dwarf(cr, x, y, r, a=1.0):
    glow_circle(cr, x, y, r * 5, (0.8, 0.9, 1), 0.5 * a); glow_circle(cr, x, y, r * 2, (1, 1, 1), 0.8 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(1, 1, 1, a); cr.fill()

def planetary_nebula(cr, x, y, r, a=1.0, t=0.0):
    if a <= 0: return
    for k, col in enumerate([(0.3, 0.7, 1.0), (0.4, 1.0, 0.7), (1.0, 0.4, 0.5)]):
        rr = r * (1 - k * 0.22)
        cr.new_path(); cr.save(); cr.translate(x, y); cr.rotate(0.3 + k * 0.2); cr.scale(1, 0.8); cr.arc(0, 0, rr, 0, 6.283); cr.restore()
        cr.set_source_rgba(*col, 0.5 * a); cr.set_line_width(r * 0.12); cr.stroke()
        glow_circle(cr, x, y, rr, col, 0.12 * a)

def field_lines(cr, x, y, r, a=1.0, t=0.0, squash=1.0, n=5, col=CYAN):
    """Dipole field lines around a planet at (x, y) of radius r; squash <1 compresses the day side (left)."""
    if a <= 0: return
    for k in range(1, n + 1):
        L_ = r * (1.5 + k * 0.75)
        for side in (-1, 1):
            cr.new_path(); first = True
            for i in range(0, 181, 3):
                th = math.radians(i); rr = L_ * math.sin(th) ** 2
                if rr < r: continue
                px = side * rr * math.sin(th); py = -rr * math.cos(th)
                if side < 0: px *= squash
                else: px *= (2 - squash) ** 1.5
                (cr.move_to if first else cr.line_to)(x + px, y + py); first = False
            cr.set_source_rgba(*col, a * (0.75 - k * 0.08)); cr.set_line_width(3); cr.stroke()

def aurora(cr, x, y, w, h, a=1.0, t=0.0):
    if a <= 0: return
    for k in range(5):
        cr.new_path()
        for i in range(0, int(w) + 1, 6):
            yy = y + 18 * math.sin(i * 0.02 + t * 1.5 + k) + k * 8
            (cr.move_to if i == 0 else cr.line_to)(x + i, yy)
        for i in range(int(w), -1, -6):
            yy = y + 18 * math.sin(i * 0.02 + t * 1.5 + k) + k * 8 - h * (0.6 + 0.4 * math.sin(i * 0.03 + k + t))
            cr.line_to(x + i, yy)
        cr.close_path()
        g = cairo.LinearGradient(0, y - h, 0, y); g.add_color_stop_rgba(0, 0.7, 0.3, 1, 0); g.add_color_stop_rgba(1, *AUR, 0.35 * a)
        cr.set_source(g); cr.fill()

def thermometer(cr, x, y, h, fill, col, a=1.0, label=None, value=None, size=40):
    """Vertical thermometer, bulb at (x, y)."""
    if a <= 0: return
    cr.new_path(); rrect(cr, x - 22, y - h, 44, h, 22); cr.set_source_rgba(1, 1, 1, 0.15 * a); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, 0.7 * a); cr.set_line_width(4); cr.stroke()
    fh = (h - 30) * clamp(fill)
    cr.new_path(); rrect(cr, x - 12, y - fh - 10, 24, fh + 10, 12); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.arc(x, y + 20, 40, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    if label: text(cr, label, x, y + 110, size, WHITE, HEAD, alpha=a, spacing=2)
    if value: pill(cr, value, x, y - h - 50, size * 0.9, NAVY, col, a)

def nebula_cloud(cr, x, y, r, a=1.0, t=0.0, collapse=0.0, seed=6):
    """Gas cloud that collapses (0..1) into a flattened spinning disc with a bright centre."""
    if a <= 0: return
    rnd = random.Random(seed)
    for i in range(70):
        rr = r * math.sqrt(rnd.random()); ang = rnd.uniform(0, 6.283) + t * (0.1 + 1.2 * collapse) * (r / max(rr, 1)) ** 0.5 * 0.3
        sx = rr * (1 - 0.55 * collapse) * math.cos(ang); sy = rr * (1 - 0.55 * collapse) * math.sin(ang) * (1 - 0.8 * collapse)
        col = rnd.choice([(0.6, 0.4, 0.9), (0.9, 0.45, 0.6), (0.4, 0.6, 1.0), (0.85, 0.6, 0.4)])
        glow_circle(cr, x + sx, y + sy, r * rnd.uniform(0.12, 0.3) * (1 - 0.5 * collapse), col, 0.3 * a)
    if collapse > 0.3:
        k = clamp((collapse - 0.3) / 0.7)
        glow_circle(cr, x, y, r * 0.5 * k, SUNC, 0.8 * k * a); glow_circle(cr, x, y, r * 0.15, (1, 1, 0.9), k * a)

def coin(cr, x, y, r, a=1.0):
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.85, 0.65, 0.25, a); cr.fill()
    cr.new_path(); cr.arc(x, y, r * 0.75, 0, 6.283); cr.set_source_rgba(1, 0.85, 0.45, a); cr.set_line_width(max(1, r * 0.1)); cr.stroke()

def door(cr, x, y, w, h, a=1.0):
    """A front door, bottom centre at (x, y)."""
    cr.new_path(); rrect(cr, x - w / 2 - 12, y - h - 12, w + 24, h + 12, 8); cr.set_source_rgba(0.85, 0.85, 0.9, a); cr.fill()
    cr.new_path(); rrect(cr, x - w / 2, y - h, w, h, 6); cr.set_source_rgba(0.55, 0.32, 0.18, a); cr.fill()
    for (px, py, pw, ph) in [(0.12, 0.08, 0.76, 0.36), (0.12, 0.52, 0.76, 0.4)]:
        cr.new_path(); rrect(cr, x - w / 2 + pw * 0 + w * px, y - h + h * py, w * pw, h * ph, 6); cr.set_source_rgba(0.4, 0.22, 0.12, a); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.arc(x + w * 0.35, y - h * 0.48, w * 0.05, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill()
