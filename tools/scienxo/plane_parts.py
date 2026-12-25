"""Reusable flight drawings for Scienxo (airplane / Wright brothers episodes).
flyer(): 3D-projected 1903 Wright Flyer (any yaw/pitch, spinning propellers, wing warping, roll).
airfoil_flow(): wing cross-section with moving streamlines and downwash.  jet(), glider_hang(), bird(), bicycle(),
forces(): four-forces arrows.  arrow(), propeller_front().  All coords in pixels; s = scale."""
import math, sys
sys.path.insert(0, "/home/claude/scienxo")
import cairocffi as cairo
from engine import ease, prog, back, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD

FABRIC = (0.93, 0.88, 0.74); WOOD = (0.62, 0.42, 0.22); SPRUCE = (0.78, 0.62, 0.4); STEEL = (0.7, 0.73, 0.8)
SKYB = (0.35, 0.6, 0.95); SAND = (0.86, 0.74, 0.5); RED = (0.95, 0.3, 0.25)

# ---------------- 3D Wright Flyer ----------------
def _proj(P, cx, cy, s, yaw, pitch, roll):
    X, Y, Z = P
    # roll about chord axis (Z)
    if roll:
        X, Y = X * math.cos(roll) - Y * math.sin(roll), X * math.sin(roll) + Y * math.cos(roll)
    sx = X * math.cos(yaw) + Z * math.sin(yaw)
    d = -X * math.sin(yaw) + Z * math.cos(yaw)
    sy = Y * math.cos(pitch) + d * math.sin(pitch)
    return cx + s * sx, cy - s * sy, d

def flyer(cr, x, y, s, yaw=0.55, pitch=0.28, t=0.0, spin=1.0, a=1.0, roll=0.0, warp=0.0, pilot=True, nose=0.0):
    """Draw the 1903 Flyer centred at (x, y). s = pixels per foot (8 ≈ 330 px wide).
    yaw 0 = front view, pi/2 = side view (nose to the left). nose = pitch-up angle of the aircraft (radians)."""
    if a <= 0: return
    def P(X, Y, Z):
        if nose:  # pitch aircraft about its centre
            Y, Z = Y * math.cos(nose) - Z * math.sin(nose), Y * math.sin(nose) + Z * math.cos(nose)
        return _proj((X, Y - 3.1, Z), x, y, s, yaw, pitch, roll)
    cr.save(); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    lw = max(1.2, s * 0.16)

    def poly(pts, fill, stroke, alpha_fill=0.92):
        cr.new_path(); q = [P(*p) for p in pts]
        cr.move_to(q[0][0], q[0][1]); [cr.line_to(u, v) for u, v, _ in q[1:]]; cr.close_path()
        cr.set_source_rgba(*fill, a * alpha_fill); cr.fill_preserve(); cr.set_source_rgba(*stroke, a); cr.set_line_width(lw); cr.stroke()

    def line(p1, p2, col=WOOD, w=1.0):
        u1, v1, _ = P(*p1); u2, v2, _ = P(*p2)
        cr.new_path(); cr.move_to(u1, v1); cr.line_to(u2, v2); cr.set_source_rgba(*col, a); cr.set_line_width(lw * w); cr.stroke()

    def wing(Yw):
        pts = []
        for i in range(21):
            X = -20 + 2 * i; pts.append((X, Yw + 0.25 * (1 - (X / 20) ** 2), -3.25))
        for i in range(21):
            X = 20 - 2 * i; pts.append((X, Yw + warp * 1.6 * X / 20 * (1 if Yw < 3 else 1), 3.25))
        return pts

    def elevator(Ye):
        return [(-7.5, Ye, -12.2), (7.5, Ye, -12.2), (7.5, Ye, -9.6), (-7.5, Ye, -9.6)]

    def rudder(Xr):
        return [(Xr, 0.6, 9.2), (Xr, 6.0, 9.2), (Xr, 6.0, 11.0), (Xr, 0.6, 11.0)]

    items = []  # (depth, fn)
    items.append((P(0, 3, -11)[2], lambda: [poly(elevator(1.8), FABRIC, WOOD), poly(elevator(3.9), FABRIC, WOOD),
                                           [line((xx, 1.8, -11), (xx, 3.9, -11)) for xx in (-6, 0, 6)],
                                           [line((xx, 0, -3.25), (xx * 0.6, 2.8, -10.9), WOOD, 0.9) for xx in (-2.2, 2.2)],
                                           [line((xx, 6.2, -3.25), (xx * 0.6, 3.9, -11.6), WOOD, 0.9) for xx in (-2.2, 2.2)]]))
    items.append((P(0, 3, 10)[2], lambda: [poly(rudder(-0.9), FABRIC, WOOD), poly(rudder(0.9), FABRIC, WOOD),
                                          [line((xx, 0, 3.25), (xx * 0.4, 0.6, 9.2), WOOD, 0.9) for xx in (-2.2, 2.2)],
                                          [line((xx, 6.2, 3.25), (xx * 0.4, 6.0, 9.2), WOOD, 0.9) for xx in (-2.2, 2.2)]]))

    def props():
        for k, px in enumerate((-5.0, 5.0)):
            hub = (px, 3.1, 4.3); hu, hv, _ = P(*hub)
            if spin > 0.3:  # blur disk
                cr.new_path()
                for j in range(37):
                    ang = j / 36 * 6.283; u, v, _ = P(px + 4.25 * math.cos(ang), 3.1 + 4.25 * math.sin(ang), 4.3)
                    (cr.move_to if j == 0 else cr.line_to)(u, v)
                cr.close_path(); cr.set_source_rgba(*SOFT, 0.13 * a * min(1, spin)); cr.fill()
            th = t * 9 * spin * (1 if k == 0 else -1) + k
            for b in (0, math.pi):
                e = P(px + 4.25 * math.cos(th + b), 3.1 + 4.25 * math.sin(th + b), 4.3)
                cr.new_path(); cr.move_to(hu, hv); cr.line_to(e[0], e[1]); cr.set_source_rgba(*SPRUCE, a); cr.set_line_width(lw * 2.4); cr.stroke()
            # chain to engine
            line((1.5, 1.2, 0.6), hub, (0.3, 0.3, 0.35), 0.6)

    def body():
        poly(wing(0.0), FABRIC, WOOD)
        for xs in (2.6, 7.6, 12.6, 17.6, 20):
            for sg in (-1, 1):
                for z in (-3.1, 3.1):
                    line((sg * xs, 0.05, z), (sg * xs, 6.15, z), SPRUCE, 0.8)
        # engine (right of centre) and pilot (left)
        poly([(0.8, 0.1, -0.5), (2.4, 0.1, -0.5), (2.4, 1.6, -0.5), (0.8, 1.6, -0.5)], (0.25, 0.25, 0.3), (0.15, 0.15, 0.2), 1)
        if pilot:
            hu, hv, _ = P(-1.2, 0.75, -2.4); fu, fv, _ = P(-1.2, 0.5, 2.4)
            cr.new_path(); cr.move_to(hu, hv); cr.line_to(fu, fv); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.set_line_width(s * 1.4); cr.stroke()
            cr.new_path(); cr.arc(hu, hv - s * 0.3, s * 0.85, 0, 6.283); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.fill()
        props()
        poly(wing(6.2), FABRIC, WOOD)
        # rib lines on top wing
        for i in range(-9, 10, 2):
            X = i * 2.0; line((X, 6.2 + 0.25 * (1 - (X / 20) ** 2), -3.25), (X, 6.2 + warp * 1.6 * X / 20, 3.25), (0.8, 0.72, 0.58), 0.5)

    items.append((P(0, 3, 0)[2], body))
    for _, fn in sorted(items, key=lambda q: -q[0]): fn()
    cr.restore(); cr.new_path()

# ---------------- airfoil + airflow ----------------
def airfoil_pts(cx, cy, chord, ang, n=40):
    pts = []
    for i in range(n + 1):  # upper surface lead->trail
        xx = (1 - math.cos(math.pi * i / n)) / 2
        yt = 0.6 * (0.2969 * math.sqrt(xx) - 0.126 * xx - 0.3516 * xx ** 2 + 0.2843 * xx ** 3 - 0.1036 * xx ** 4)
        yc = 0.32 * xx * (1 - xx)
        pts.append((xx, yc + yt))
    for i in range(n, -1, -1):
        xx = (1 - math.cos(math.pi * i / n)) / 2
        yt = 0.6 * (0.2969 * math.sqrt(xx) - 0.126 * xx - 0.3516 * xx ** 2 + 0.2843 * xx ** 3 - 0.1036 * xx ** 4)
        yc = 0.32 * xx * (1 - xx)
        pts.append((xx, yc - yt * 0.45))
    out = []
    for xx, yy in pts:
        X = (xx - 0.4) * chord; Y = yy * chord
        out.append((cx + X * math.cos(ang) + Y * math.sin(ang), cy + X * math.sin(ang) - Y * math.cos(ang)))
    return out

def airfoil(cr, cx, cy, chord, ang=0.12, col=SOFT, a=1.0):
    pts = airfoil_pts(cx, cy, chord, ang)
    cr.new_path(); cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]; cr.close_path()
    g = cairo.LinearGradient(cx, cy - chord * 0.15, cx, cy + chord * 0.1)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, col[0] * 0.6, col[1] * 0.6, col[2] * 0.7, a)
    cr.set_source(g); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, 0.6 * a); cr.set_line_width(3); cr.stroke()

def _stream_y(x, y0, cx, cy, chord, down):
    """Height of a streamline at x (approximate flow around a lifting wing, nose-up).
    Lines above rise a little ahead of the wing and curve down behind it; all are pushed downward (downwash)."""
    d = abs(y0 - cy) / chord
    u = (x - cx) / chord
    above = y0 < cy
    fall = 1 / (1 + 2.2 * d)
    bump = math.exp(-(u * 1.5) ** 2) * chord * (0.13 if above else 0.04) * fall
    wash = down * chord * 0.30 * fall * (0.5 + 0.5 * math.tanh(u * 2.4 - 0.3))
    upw = down * chord * 0.08 * fall * math.exp(-((u + 0.8) * 2.2) ** 2)
    return y0 - (bump if above else -bump) + wash - upw

def airfoil_flow(cr, cx, cy, chord, t, a=1.0, down=1.0, x0=None, x1=None, rows=9, gap=None, ang=0.07, col=CYAN, speed=260):
    x0 = cx - chord * 1.6 if x0 is None else x0; x1 = cx + chord * 1.6 if x1 is None else x1
    gap = chord * 0.16 if gap is None else gap
    for r in range(rows):
        k = r - (rows - 1) / 2
        y0 = cy + k * gap + (chord * 0.2 if k > 0 else -chord * 0.14) - (gap * 0.5 if k > 0 else -gap * 0.5) * (rows % 2 == 0)
        if k == 0: continue
        cr.new_path()
        for k in range(0, 61):
            xx = x0 + (x1 - x0) * k / 60; yy = _stream_y(xx, y0, cx, cy, chord, down)
            (cr.move_to if k == 0 else cr.line_to)(xx, yy)
        cr.set_source_rgba(*col, 0.22 * a); cr.set_line_width(3); cr.stroke()
        # moving dashes
        span = x1 - x0; faster = 1.25 if y0 < cy else 1.0
        for j in range(5):
            p = ((t * speed * faster / span) + j / 5 + r * 0.137) % 1
            xx = x0 + span * p; yy = _stream_y(xx, y0, cx, cy, chord, down)
            xb = xx - 40; yb = _stream_y(xb, y0, cx, cy, chord, down)
            fade = min(1, p * 8, (1 - p) * 8)
            cr.new_path(); cr.move_to(xb, yb); cr.line_to(xx, yy); cr.set_source_rgba(*col, a * fade); cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    airfoil(cr, cx, cy, chord, ang, SOFT, a)

# ---------------- arrows ----------------
def arrow(cr, x1, y1, x2, y2, col, a=1.0, w=14, head=34):
    if a <= 0: return
    ang = math.atan2(y2 - y1, x2 - x1); L = math.hypot(x2 - x1, y2 - y1)
    if L < 2: return
    hx, hy = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    cr.new_path(); cr.move_to(x1, y1); cr.line_to(hx, hy); cr.set_source_rgba(*col, a); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.new_path(); cr.move_to(x2, y2)
    cr.line_to(hx + head * 0.6 * math.sin(ang), hy - head * 0.6 * math.cos(ang)); cr.line_to(hx - head * 0.6 * math.sin(ang), hy + head * 0.6 * math.cos(ang))
    cr.close_path(); cr.fill()

def forces(cr, x, y, t, a=1.0, which=(1, 1, 1, 1), L=200, size=40, ox=70, oy=55):
    """Four forces around (x, y): lift up, weight down, thrust left (plane faces left), drag right."""
    pulse = 1 + 0.06 * math.sin(t * 5)
    spec = [("LIFT", 0, -1, GREEN), ("WEIGHT", 0, 1, RED), ("THRUST", -1, 0, CYAN), ("DRAG", 1, 0, AMBER)]
    for k, (lab, dx, dy, col) in enumerate(spec):
        w = which[k]
        if w <= 0: continue
        ln = L * pulse * ease(w); sx, sy = x + dx * ox, y + dy * oy
        arrow(cr, sx, sy, sx + dx * ln, sy + dy * ln, col, min(1, w) * a)
        tx = sx + dx * (ln + 30) + (0 if dx else 0); ty = sy + dy * (ln + 40)
        pill(cr, lab, tx + dx * 70, ty + (size * 0.4 if dy > 0 else (-size * 0.2 if dy < 0 else 0)), size * 0.8, NAVY, col, min(1, w) * a, pad=18)

# ---------------- other craft ----------------
def jet(cr, x, y, s=1.0, col=(0.92, 0.94, 0.98), a=1.0, accent=CYAN):
    """Side view airliner, nose to the right, ~600*s px long."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    cr.move_to(-300, -10); cr.curve_to(-300, -40, -260, -45, -200, -45); cr.line_to(220, -45)
    cr.curve_to(270, -45, 300, -20, 305, 0); cr.curve_to(300, 20, 270, 35, 220, 35); cr.line_to(-200, 35)
    cr.curve_to(-250, 35, -280, 20, -300, -10); cr.close_path(); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(-210, -45); cr.line_to(-275, -150); cr.line_to(-240, -150); cr.line_to(-150, -45); cr.close_path(); cr.set_source_rgba(*accent, a); cr.fill()
    cr.new_path(); cr.move_to(-40, 10); cr.line_to(-150, 95); cr.line_to(-110, 95); cr.line_to(60, 10); cr.close_path(); cr.set_source_rgba(col[0] * 0.75, col[1] * 0.78, col[2] * 0.85, a); cr.fill()
    cr.new_path(); rrect(cr, -60, 32, 110, 38, 18); cr.set_source_rgba(0.55, 0.6, 0.7, a); cr.fill()
    for i in range(14):
        cr.new_path(); cr.arc(-170 + i * 27, -15, 6, 0, 6.283); cr.set_source_rgba(0.2, 0.3, 0.5, a); cr.fill()
    cr.new_path(); cr.move_to(255, -30); cr.line_to(285, -12); cr.line_to(255, -12); cr.close_path(); cr.set_source_rgba(0.2, 0.3, 0.5, a); cr.fill()
    cr.new_path(); cr.rectangle(-200, 0, 420, 6); cr.set_source_rgba(*accent, a * 0.8); cr.fill()
    cr.restore(); cr.new_path()

def glider_hang(cr, x, y, s=1.0, t=0.0, a=1.0, col=FABRIC):
    """Lilienthal-style hang glider (front view, bat-like ribbed wings), pilot hanging below."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        cr.new_path(); cr.move_to(0, -6)
        cr.curve_to(sg * 80, -70, sg * 190, -60, sg * 250, -10)
        n = 6
        for i in range(n, 0, -1):  # scalloped trailing edge between rib tips
            x2 = sg * 250 * (i - 1) / n; y2 = 22 + 6 * (i - 1)
            xm = sg * 250 * (i - 0.5) / n; cr.curve_to(xm + sg * 8, 18 + 6 * i, xm - sg * 8, 18 + 6 * i, x2, y2 if i > 1 else 20)
        cr.close_path(); cr.set_source_rgba(*col, a * 0.95); cr.fill_preserve(); cr.set_source_rgba(*WOOD, a); cr.set_line_width(4); cr.stroke()
        for i in range(1, 7):
            ex = sg * 250 * i / 6; ey = -10 + 32 * (i / 6) ** 0.8 if i < 6 else -10
            cr.new_path(); cr.move_to(0, 0); cr.line_to(ex, 24 + 6 * (i - 1) if i < 6 else -10); cr.set_source_rgba(*WOOD, a * 0.75); cr.set_line_width(3); cr.stroke()
    sw = 10 * math.sin(t * 3)
    cr.new_path(); cr.arc(0, 30, 16, 0, 6.283); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.fill()
    cr.new_path(); cr.move_to(-30, 12); cr.line_to(-8, 52); cr.move_to(30, 12); cr.line_to(8, 52)
    cr.move_to(0, 46); cr.line_to(sw * 0.3, 110); cr.line_to(-12 + sw, 165); cr.move_to(sw * 0.3, 110); cr.line_to(12 + sw, 162)
    cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.set_line_width(12); cr.stroke()
    cr.restore(); cr.new_path()

def bird(cr, x, y, s, t, col=WHITE, a=1.0, phase=0.0):
    if a <= 0: return
    f = math.sin(t * 7 + phase)
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    cr.move_to(-60, -25 * f); cr.curve_to(-35, -30 * f - 10, -15, -8, 0, 0); cr.curve_to(15, -8, 35, -30 * f - 10, 60, -25 * f)
    cr.set_source_rgba(*col, a); cr.set_line_width(7); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore(); cr.new_path()

def bicycle(cr, x, y, s=1.0, t=0.0, a=1.0, col=CYAN, lean=0.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(lean); cr.scale(s, s); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    for wx in (-110, 110):
        cr.new_path(); cr.arc(wx, 0, 75, 0, 6.283); cr.set_source_rgba(*SOFT, a); cr.set_line_width(9); cr.stroke()
        for k in range(6):
            ang = t * 4 + k * 1.047
            cr.new_path(); cr.move_to(wx, 0); cr.line_to(wx + 70 * math.cos(ang), 70 * math.sin(ang)); cr.set_source_rgba(*SOFT, 0.5 * a); cr.set_line_width(2.5); cr.stroke()
    cr.new_path(); cr.move_to(-110, 0); cr.line_to(-30, -110); cr.line_to(80, -110); cr.line_to(110, 0)
    cr.move_to(-110, 0); cr.line_to(0, 0); cr.line_to(-30, -110); cr.move_to(0, 0); cr.line_to(80, -110)
    cr.move_to(-30, -110); cr.line_to(-40, -135); cr.move_to(80, -110); cr.line_to(70, -150); cr.line_to(105, -155)
    cr.set_source_rgba(*col, a); cr.set_line_width(10); cr.stroke()
    cr.new_path(); rrect(cr, -70, -147, 60, 16, 8); cr.set_source_rgba(*SOFT, a); cr.fill()
    cr.restore(); cr.new_path()

def dune(cr, y, a=1.0, col=SAND, w=1920, amp=40, seed=0):
    cr.new_path(); cr.move_to(0, y + 200)
    for i in range(0, w + 41, 40):
        cr.line_to(i, y - amp * math.sin(i / w * math.pi * 1.0 + seed) * (0.6 + 0.4 * math.sin(i / 180 + seed)))
    cr.line_to(w, y + 400); cr.line_to(0, y + 400); cr.close_path()
    g = cairo.LinearGradient(0, y - amp, 0, y + 300); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, col[0] * 0.5, col[1] * 0.45, col[2] * 0.4, a)
    cr.set_source(g); cr.fill()

def moon(cr, x, y, r, a=1.0):
    glow_circle(cr, x, y, r * 1.6, (0.8, 0.85, 1.0), 0.25 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.82, 0.83, 0.88, a); cr.fill()
    for (ox, oy, rr) in [(-0.3, -0.2, 0.18), (0.25, 0.1, 0.14), (-0.05, 0.4, 0.1), (0.35, -0.35, 0.09), (-0.45, 0.25, 0.08)]:
        cr.new_path(); cr.arc(x + ox * r, y + oy * r, rr * r, 0, 6.283); cr.set_source_rgba(0.62, 0.63, 0.7, a); cr.fill()

def mars(cr, x, y, r, a=1.0):
    glow_circle(cr, x, y, r * 1.5, (0.95, 0.45, 0.25), 0.3 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r); g.add_color_stop_rgba(0, 0.95, 0.55, 0.33, a); g.add_color_stop_rgba(1, 0.6, 0.22, 0.12, a)
    cr.set_source(g); cr.fill()
    for (ox, oy, rr) in [(-0.2, 0.1, 0.3), (0.3, -0.3, 0.15)]:
        cr.new_path(); cr.save(); cr.translate(x + ox * r, y + oy * r); cr.scale(1, 0.5); cr.arc(0, 0, rr * r, 0, 6.283); cr.restore(); cr.set_source_rgba(0.5, 0.18, 0.1, 0.5 * a); cr.fill()

def helicopter(cr, x, y, s, t, a=1.0):
    """Small Mars-helicopter-like drone (two rotors, box body, legs)."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for k, yy in enumerate((-70, -50)):
        w = 150 * abs(math.cos(t * 25 + k)); cr.new_path(); cr.move_to(-w, yy); cr.line_to(w, yy); cr.set_source_rgba(*SOFT, a); cr.set_line_width(6); cr.stroke()
        cr.new_path(); cr.save(); cr.translate(0, yy); cr.scale(1, 0.12); cr.arc(0, 0, 150, 0, 6.283); cr.restore(); cr.set_source_rgba(*SOFT, 0.18 * a); cr.fill()
    cr.new_path(); cr.move_to(0, -80); cr.line_to(0, -10); cr.set_source_rgba(*STEEL, a); cr.set_line_width(6); cr.stroke()
    cr.new_path(); rrect(cr, -30, -15, 60, 40, 8); cr.set_source_rgba(0.85, 0.85, 0.9, a); cr.fill()
    cr.new_path(); rrect(cr, -40, -100, 80, 16, 4); cr.set_source_rgba(0.2, 0.3, 0.6, a); cr.fill()
    for sg in (-1, 1):
        cr.new_path(); cr.move_to(sg * 20, 25); cr.line_to(sg * 60, 75); cr.set_source_rgba(*STEEL, a); cr.set_line_width(4); cr.stroke()
    cr.restore(); cr.new_path()
