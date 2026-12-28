"""Long #8 (why is space dark? / Olbers' paradox) scene types. Import alone after long: overrides title (icon "space").
Adds: scatter, astro, infinite, forest, shells, dust, lightspeed, poe, expand, horizon, lifetime, redshift, webb, early,
cmb, horn, static, future, recap. Drawings live in space_parts.py."""
import math, sys, random
sys.path.insert(0, "/home/claude/scienxo")
import long as L
from long import *
import cairocffi as cairo
from space_parts import (star, starfield, sun, earth, moon_ball, astronaut, tree_top, photon_ray, wave, wl_col, galaxy, dust_cloud,
                         horn_antenna, old_tv, webb, spectrum_bar, cmb_map, book, arrow2, eye, SUNC, RED, SKY, DUSTC, LEAF, STAR_COLS)

def s_at(st, i): return st[i] if i < len(st) else 1e9
def on(t, st, i, d=0.45): return ease(prog(t, s_at(st, i) - 0.1, d))

def label(cr, s, x, y, size, col, a):
    if a > 0: pill(cr, s, x, y, size, NAVY, col, a)

# ---------------- title ----------------
_old_title = L.SCENES["title"]
def sc_title(cr, t, st, dur, v):
    if v.get("icon") != "space": return _old_title(cr, t, st, dur, v)
    a = ease(prog(t, 0, 1.0))
    starfield(cr, 40, 120, 960, 700, 110, a, t, seed=8)
    galaxy(cr, 700, 330, 120, 0.8 * a, rot=t * 0.05, seed=3)
    # hills + a person looking up (generic silhouette)
    cr.new_path(); cr.move_to(0, 880); cr.curve_to(250, 760, 520, 800, 700, 840); cr.curve_to(850, 870, 1000, 830, 1050, 850); cr.line_to(1050, 1080); cr.line_to(0, 1080); cr.close_path()
    cr.set_source_rgb(0.03, 0.04, 0.09); cr.fill()
    cr.save(); cr.translate(420, 780); cr.set_source_rgb(0.03, 0.04, 0.09)
    cr.new_path(); cr.arc(0, -70, 26, 0, 6.283); cr.fill(); cr.new_path(); rrect(cr, -30, -45, 60, 110, 26); cr.fill(); cr.restore()
    a1 = back(prog(t, 0.4, 0.6)); cr.save(); cr.translate(1430, 450); cr.scale(a1, a1); text(cr, v["t"], 0, 0, 96, WHITE, HEAD, spacing=5); cr.restore()
    a2 = back(prog(t, 0.8, 0.6)); cr.save(); cr.translate(1430, 550); cr.scale(a2, a2); text(cr, v["t2"], 0, 0, 58, AMBER, HEAD, spacing=3); cr.restore()
    pill(cr, v["sub"].upper(), 1430, 650, 32, NAVY, CYAN, ease(prog(t, 1.3, 0.5)))
    if t > s_at(st, 2): banner(cr, "THE UNIVERSE HAD A BEGINNING", 1430, 800, PINK, s_at(st, 2) + 3.5, t, 54)

# ---------------- chapter 1 ----------------
def sc_scatter(cr, t, st, dur, v):
    title_block(cr, "WHY IS THE DAY SKY BLUE?", 190, t, 76, AMBER)
    atm = ease(prog(t, 0.6, 1.0)); ground = 880
    g = cairo.LinearGradient(0, 380, 0, ground); g.add_color_stop_rgba(0, *SKY, 0.0); g.add_color_stop_rgba(1, *SKY, 0.35 * atm + 0.25 * on(t, st, 3))
    cr.new_path(); cr.rectangle(0, 380, W, ground - 380); cr.set_source(g); cr.fill()
    cr.new_path(); cr.rectangle(0, ground, W, 200); cr.set_source_rgb(0.08, 0.2, 0.14); cr.fill()
    if atm > 0: text(cr, "ATMOSPHERE", 1780, 430, 32, SKY, HEAD, align="r", alpha=atm, spacing=2)
    sun(cr, 230, 300, 70, 1, t)
    # white sunlight = bundle of colours
    cols = [wl_col(f) for f in (0, 0.3, 0.5, 0.7, 1.0)]
    for i, c in enumerate(cols):
        photon_ray(cr, 300, 330 + i * 6, 1500, 800 + i * 6, c, 0.9, t + i * 0.1, n=4, width=3, line=0.35)
    # molecules scattering blue in all directions
    sc_ = on(t, st, 1); rnd = random.Random(4)
    for i in range(16):
        x, y = rnd.uniform(500, 1750), rnd.uniform(470, 840)
        cr.new_path(); cr.arc(x, y, 9, 0, 6.283); cr.set_source_rgba(*SOFT, 0.8 * atm); cr.fill()
        if sc_ > 0:
            for k in range(6):
                ang = k * 1.047 + i; p = (t * 0.8 + k / 6) % 1; L_ = 25 + 70 * p
                glow_circle(cr, x + math.cos(ang) * L_, y + math.sin(ang) * L_, 10, wl_col(0.05), sc_ * (1 - p))
    if sc_ > 0:
        label(cr, "BLUE LIGHT SCATTERS MOST", 1240, 330, 40, CYAN, sc_)
        text(cr, "RAYLEIGH SCATTERING", 1240, 400, 36, SOFT, HEAD, alpha=on(t, st, 2), spacing=2)
    e = on(t, st, 3)
    if e > 0:
        eye(cr, 960, 940, 1.2, e)

def sc_astro(cr, t, st, dur, v):
    k2, k3 = s_at(st, 2), s_at(st, 3)
    if t < k2:
        earth(cr, 300, 1150, 520, 1, t * 0.2, lit_from=(1, -0.6))
        sun(cr, 1700, 260, 80, 1, t)
        for i in range(5):
            photon_ray(cr, 1620, 290 + i * 20, 200 + i * 60, 600 + i * 70, SUNC, 0.8, t + i * 0.2, n=3, width=3, line=0.15)
        astronaut(cr, 950, 520, 0.95 * back(prog(t, 0, 0.7)), 1, t, visor_glow=0.6)
        label(cr, "NO AIR  =  NOTHING TO SCATTER LIGHT", 960, 180, 40, CYAN, ease(prog(t, 0.6, 0.5)))
        if t > s_at(st, 1): label(cr, "LIGHT ONLY REACHES YOUR EYE IF IT HITS SOMETHING", 960, 860, 34, AMBER, on(t, st, 1))
    else:
        lt = t - k2; a = ease(prog(lt, 0, 0.5))
        # lunar horizon with black sky + Sun
        cr.new_path(); cr.move_to(0, 760); cr.curve_to(500, 700, 1300, 730, 1920, 690); cr.line_to(1920, 1080); cr.line_to(0, 1080); cr.close_path()
        cr.set_source_rgba(0.55, 0.55, 0.58, a); cr.fill()
        for (x, y, r) in [(300, 820, 50), (900, 800, 30), (1500, 850, 60)]:
            cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, 0.3); cr.arc(0, 0, r, 0, 6.283); cr.restore(); cr.set_source_rgba(0.4, 0.4, 0.44, a); cr.fill()
        sun(cr, 1500, 300, 70, a, t)
        earth(cr, 380, 330, 60, a, t, atmo=0.6)
        astronaut(cr, 1250, 640, 0.6, a, t)
        label(cr, "ON THE MOON: BLACK SKY AT MIDDAY", 960, 160, 42, AMBER, ease(prog(lt, 0.3, 0.5)))
        if t > k3:
            banner(cr, "SO WHY DON'T THE STARS LIGHT IT UP?", 960, 470, PINK, k3 + 2.5, t, 56)

# ---------------- chapter 2 ----------------
def _stars_grid(n, R, seed):
    rnd = random.Random(seed); out = []
    for i in range(n):
        r = R * math.sqrt(rnd.random()) + 40; ang = rnd.uniform(0, 6.283); out.append((r, ang, rnd.choice(STAR_COLS)))
    return sorted(out)

def sc_infinite(cr, t, st, dur, v):
    cx, cy = 960, 540; title_block(cr, "AN ENDLESS UNIVERSE OF STARS", 190, t, 70, AMBER)
    grow = ease(prog(t, 0, 4.0)); stars = _stars_grid(420, 1150, 7)
    for (r, ang, col) in stars:
        if r > 1150 * grow + 40: break
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.8
        if 120 < y < 900: star(cr, x, y, max(1.5, 7 - r / 200), col, 0.9, t, spikes=r < 300)
    k1 = on(t, st, 1)
    if k1 > 0:
        n = 24
        for i in range(n):
            ang = i / n * 6.283 + 0.1; L_ = 160 + (i * 97 % 300) ; gr = ease(prog(t, s_at(st, 1) + i * 0.05, 0.4))
            x1, y1 = cx + math.cos(ang) * L_ * gr, cy + math.sin(ang) * L_ * gr * 0.8
            cr.new_path(); cr.move_to(cx, cy); cr.line_to(x1, y1); cr.set_source_rgba(*AMBER, 0.6 * k1); cr.set_line_width(3); cr.stroke()
            if gr >= 1: star(cr, x1, y1, 6, AMBER, k1, t)
    eye(cr, cx, cy, 1.3, 1)
    k2 = on(t, st, 2, 1.5)
    if k2 > 0:
        glow_circle(cr, cx, cy, 1400, SUNC, 0.85 * k2)
        cr.set_source_rgba(1, 0.95, 0.75, 0.55 * k2); cr.paint()
        banner(cr, "EVERY LINE OF SIGHT ENDS ON A STAR", cx, 760, AMBER, s_at(st, 2) + 0.8, t, 56)

def _forest(seed=3, n=230, R=900):
    rnd = random.Random(seed); out = []
    while len(out) < n:
        x, y = rnd.uniform(-R, R), rnd.uniform(-R * 0.6, R * 0.6)
        if math.hypot(x, y) < 90: continue
        out.append((x, y, rnd.uniform(16, 26)))
    return out

def _hit(trees, ang, maxL):
    dx, dy = math.cos(ang), math.sin(ang); best = maxL
    for (x, y, r) in trees:
        proj = x * dx + y * dy
        if proj <= 0: continue
        d = abs(x * dy - y * dx)
        if d < r: best = min(best, proj - math.sqrt(r * r - d * d))
    return best

def sc_forest(cr, t, st, dur, v):
    cx, cy = 960, 560; title_block(cr, "LOST IN AN ENDLESS FOREST", 190, t, 70, AMBER)
    trees = _forest(); show = ease(prog(t, 0, 1.2))
    cr.save(); cr.new_path(); cr.rectangle(80, 250, 1760, 650); cr.clip()
    cr.new_path(); cr.rectangle(80, 250, 1760, 650); cr.set_source_rgba(0.1, 0.22, 0.12, 0.6); cr.fill()
    for i, (x, y, r) in enumerate(trees):
        tree_top(cr, cx + x, cy + y * 1.0, r, show)
    k1 = on(t, st, 1)
    if k1 > 0:
        n = 40
        for i in range(n):
            ang = i / n * 6.283 + 0.05; L_ = _hit(trees, ang, 1200); gr = ease(prog(t, s_at(st, 1) + i * 0.04, 0.5))
            cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + math.cos(ang) * L_ * gr, cy + math.sin(ang) * L_ * gr)
            cr.set_source_rgba(*AMBER, 0.85 * k1); cr.set_line_width(3); cr.stroke()
    cr.restore()
    cr.new_path(); rrect(cr, 80, 250, 1760, 650, 20); cr.set_source_rgba(*SOFT, 0.5); cr.set_line_width(3); cr.stroke()
    cr.new_path(); cr.arc(cx, cy, 30, 0, 6.283); cr.set_source_rgb(*WHITE); cr.fill(); text(cr, "YOU", cx, cy + 10, 22, NAVY, HEAD)
    k2 = on(t, st, 2, 1.2)
    if k2 > 0:
        cr.save(); cr.new_path(); cr.rectangle(80, 250, 1760, 650); cr.clip()
        for (x, y, r) in trees: glow_circle(cr, cx + x, cy + y, r * 2.4, SUNC, 0.9 * k2)
        cr.restore()
        banner(cr, "SWAP TREES FOR STARS: A WALL OF LIGHT", cx, 820, PINK, s_at(st, 2) + 1.2, t, 52)

def sc_shells(cr, t, st, dur, v):
    cx, cy = 620, 560; title_block(cr, "BUT DISTANT STARS ARE FAINTER...", 190, t, 70, AMBER)
    r1, r2 = 150, 300
    for i, r in enumerate((r1, r2)):
        a = ease(prog(t, s_at(st, 1) + i * 1.2, 0.6)) if i == 0 else on(t, st, 2)
        cr.new_path(); cr.arc(cx, cy, r, 0, 6.283); cr.set_source_rgba(*(CYAN if i == 0 else PINK), 0.7 * a); cr.set_line_width(26); cr.stroke()
        n = 4 if i == 0 else 16
        for k in range(n):
            ang = k / n * 6.283 + 0.3; star(cr, cx + r * math.cos(ang), cy + r * math.sin(ang), 10 if i == 0 else 5, WHITE, a, t, spikes=i == 0)
    eye(cr, cx, cy, 1.0, 1)
    x = 1350
    rows = [(0, "1 STAR, DISTANCE 1:", "BRIGHTNESS 1", WHITE),
            (1, "TWICE AS FAR:", "4\u00d7 FAINTER", CYAN),
            (2, "BUT 4 TIMES MORE STARS", "IN THE BIGGER SHELL", PINK),
            (3, "SAME LIGHT PER SHELL!", "4 stars \u00d7 \u00bc brightness = 1", AMBER)]
    for j, (i, l1, l2, col) in enumerate(rows):
        a = ease(prog(t, 0.8, 0.5)) if i == 0 else (on(t, st, i) if i < 3 else ease(prog(t, s_at(st, 2) + 5.0, 0.5)))
        y = 330 + j * 140
        text(cr, l1, x, y, 44, WHITE, HEAD, alpha=a, spacing=1); text(cr, l2, x, y + 52, 40, col, alpha=a)
    if t > s_at(st, 3): banner(cr, "ENDLESS SHELLS: A BLAZING SKY", 960, 880, PINK, s_at(st, 3) + 0.3, t, 50)
    k5 = s_at(st, 4)
    if t > k5:
        cr.set_source_rgba(0.02, 0.03, 0.08, 0.75 * ease(prog(t, k5, 0.5))); cr.paint()
        banner(cr, "OLBERS' PARADOX", 960, 520, AMBER, k5 + 2.0, t, 110)

# ---------------- chapter 4 ----------------
def sc_dust(cr, t, st, dur, v):
    title_block(cr, "WHAT ABOUT DUST?", 190, t, 80, AMBER)
    heat = ease(prog(t, s_at(st, 1) + 1.0, 6.0)); glow = on(t, st, 2, 1.0)
    star(cr, 260, 560, 26, WHITE, 1, t)
    for i in range(4):
        photon_ray(cr, 300, 520 + i * 25, 820, 520 + i * 25, SUNC, 1, t + i * 0.3, n=4, width=4, line=0.2)
    dust_cloud(cr, 960, 560, 190, 1, heat=max(heat, glow), t=t)
    if glow > 0:
        for i in range(4):
            photon_ray(cr, 1100, 520 + i * 25, 1560, 520 + i * 25, (1, 0.65, 0.3), glow, t + i * 0.3, n=4, width=4, line=0.2)
    eye(cr, 1650, 560, 1.4, 1)
    label(cr, "DUST BLOCKS STARLIGHT...", 960, 300, 40, SOFT, ease(prog(t, 1.0, 0.5)))
    if t > s_at(st, 1): label(cr, "...SO IT WARMS UP", 960, 820, 40, AMBER, on(t, st, 1))
    if glow > 0: banner(cr, "THEN IT GLOWS AS BRIGHTLY AS THE STARS!", 960, 300, PINK, s_at(st, 2) + 1.2, t, 50)

# ---------------- chapter 5 ----------------
def sc_lightspeed(cr, t, st, dur, v):
    title_block(cr, "300,000 KM EVERY SECOND", 190, t, 80, AMBER)
    k1, k2, k3 = s_at(st, 1), s_at(st, 2), s_at(st, 3)
    if t < k2:
        sun(cr, 260, 540, 110, 1, t); earth(cr, 1640, 540, 70, 1, t)
        p = ((t - 0.5) / 4.0) % 1 if t > 0.5 else 0
        cr.new_path(); cr.move_to(380, 540); cr.line_to(1560, 540); cr.set_source_rgba(*SUNC, 0.25); cr.set_line_width(4); cr.stroke()
        glow_circle(cr, 380 + 1180 * p, 540, 30, SUNC, 1)
        if t > k1: label(cr, "SUNLIGHT: ABOUT 8 MINUTES", 960, 720, 44, CYAN, on(t, st, 1))
    else:
        lt = t - k2; a = ease(prog(lt, 0, 0.5))
        galaxy(cr, 380, 540, 260, a, rot=t * 0.05, seed=2)
        earth(cr, 1650, 540, 50, a, t)
        cr.new_path(); cr.move_to(640, 540); cr.line_to(1590, 540); cr.set_source_rgba(*SOFT, 0.3 * a); cr.set_line_width(3); cr.set_dash([14, 12]); cr.stroke(); cr.set_dash([])
        p = (lt / 6.0) % 1; glow_circle(cr, 640 + 950 * p, 540, 24, (0.85, 0.8, 1), a)
        label(cr, "ANDROMEDA: ABOUT 2.5 MILLION YEARS", 960, 760, 42, PINK, ease(prog(lt, 0.4, 0.5)))
        if t > k3: banner(cr, "LOOKING FAR MEANS LOOKING BACK IN TIME", 960, 330, AMBER, k3, t, 54)

def sc_poe(cr, t, st, dur, v):
    k2, k3 = s_at(st, 2), s_at(st, 3)
    if t < k2:
        bust(cr, 560, 560, 210 * back(prog(t, 0, 0.6)), 1.0)
        book(cr, 1250, 540, 0.95 * back(prog(t, 0.5, 0.6)), 1)
        label(cr, "EDGAR ALLAN POE  \u2022  WRITER", 560, 860, 40, CYAN, ease(prog(t, 0.6, 0.5)))
        if t > s_at(st, 1): bubble(cr, 1250, 230, ["The light hasn't", "reached us yet!"], back(prog(t, s_at(st, 1) + 2.0, 0.5)), 44)
    else:
        lt = t - k2; a = ease(prog(lt, 0, 0.5))
        title_block(cr, "1901: LORD KELVIN DOES THE MATHS", 190, lt, 70, AMBER)
        cx, cy = 960, 560
        R = 250 * ease(prog(lt, 0.5, 2.0))
        glow_circle(cr, cx, cy, R, SUNC, 0.15 * a)
        cr.new_path(); cr.arc(cx, cy, max(1, R), 0, 6.283); cr.set_source_rgba(*AMBER, 0.8 * a); cr.set_line_width(5); cr.stroke()
        starfield(cr, cx - 900, 260, 1800, 600, 140, 0.35 * a, t, seed=11, rmax=3)
        rnd = random.Random(2)
        for i in range(30):
            r = rnd.uniform(40, 240); ang = rnd.uniform(0, 6.283)
            if r < R: star(cr, cx + r * math.cos(ang), cy + r * math.sin(ang), 5, WHITE, a, t)
        eye(cr, cx, cy, 0.9, a)
        text(cr, "STARLIGHT HAS ONLY TRAVELLED THIS FAR", cx, 870, 36, SOFT, HEAD, alpha=ease(prog(lt, 1.5, 0.5)), spacing=1)
        if t > k3: banner(cr, "TOO YOUNG TO FILL THE SKY", 1520, 560, PINK, k3 + 0.3, t, 46)

# ---------------- chapter 6 ----------------
def sc_expand(cr, t, st, dur, v):
    cx, cy = 960, 560; k2 = s_at(st, 2)
    title_block(cr, "THE UNIVERSE IS EXPANDING", 190, t, 76, AMBER)
    rnd = random.Random(9); gal = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.random()) for _ in range(22)]
    if t < k2:
        sc_ = 1 + 0.6 * ease(prog(t, 0.5, 8))
        for (gx, gy, c) in gal:
            x, y = cx + gx * 700 * sc_, cy + gy * 300 * sc_
            if 230 < y < 900 and 0 < x < W:
                galaxy(cr, x, y, 34, 0.9, rot=c * 6, seed=int(c * 10), col=(0.8 + c * 0.2, 0.75, 1 - c * 0.3))
                if t > s_at(st, 1):
                    d = math.hypot(gx, gy); a = on(t, st, 1)
                    arrow2(cr, x + gx * 30, y + gy * 30, x + gx * (40 + 110 * d), y + gy * (40 + 110 * d) * 0.6, CYAN, a, w=5, head=18)
        galaxy(cr, cx, cy, 50, 1, rot=t * 0.1, seed=1, col=(1, 0.95, 0.8)); text(cr, "US", cx, cy + 80, 30, WHITE, HEAD)
        if t > s_at(st, 1): label(cr, "1929: FARTHER GALAXIES RECEDE FASTER", 960, 860, 40, PINK, on(t, st, 1))
    else:
        lt = t - k2; f = ease(prog(lt, 0, 3.0))
        for (gx, gy, c) in gal:
            x, y = cx + gx * 900 * (1 - f), cy + gy * 400 * (1 - f)
            galaxy(cr, x, y, 34 * (1 - f * 0.7), 0.9 * (1 - f * 0.6), rot=c * 6, seed=int(c * 10))
        b = ease(prog(lt, 2.4, 1.0))
        glow_circle(cr, cx, cy, 500 * b, SUNC, 0.9 * b); glow_circle(cr, cx, cy, 120 * b, (1, 1, 0.9), b)
        label(cr, "REWIND...", 960, 300, 44, CYAN, ease(prog(lt, 0.2, 0.4)) * (1 - b))
        banner(cr, "THE BIG BANG", 960, 850, AMBER, k2 + 3.0, t, 70)

def sc_horizon(cr, t, st, dur, v):
    cx, cy = 960, 570; k2 = s_at(st, 2)
    title_block(cr, "13.8 BILLION YEARS OLD", 190, t, 84, AMBER)
    R = 330 * ease(prog(t, 0.3, 2.0)); rnd = random.Random(21)
    if t < k2:
        for i in range(90):
            r = rnd.uniform(30, 700); ang = rnd.uniform(0, 6.283); x, y = cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.95
            if not (240 < y < 920): continue
            inside = r < R
            galaxy(cr, x, y, 16, 0.95 if inside else 0.12, rot=i, seed=i % 5)
        glow_circle(cr, cx, cy, R, CYAN, 0.12)
        cr.new_path(); cr.arc(cx, cy, max(1, R), 0, 6.283); cr.set_source_rgba(*CYAN, 0.9); cr.set_line_width(5); cr.stroke()
        eye(cr, cx, cy, 0.8, 1)
        if t > s_at(st, 1):
            label(cr, "THE OBSERVABLE UNIVERSE", cx, cy - R - 10, 36, CYAN, on(t, st, 1))
            text(cr, "BEYOND: LIGHT HASN'T ARRIVED YET", 1600, 330, 34, SOFT, HEAD, alpha=on(t, st, 1), spacing=1)
    else:
        lt = t - k2; a = ease(prog(lt, 0, 0.5))
        cr.save(); cr.new_path(); cr.rectangle(80, 250, 1760, 650); cr.clip()
        trees = _forest(seed=5, n=60, R=320)
        for (x, y, r) in trees: tree_top(cr, cx + x, cy + y, r, a)
        cr.restore()
        n = 40
        for i in range(n):
            ang = i / n * 6.283 + 0.05; L_ = _hit(trees, ang, 820)
            gr = ease(prog(lt, 0.6 + i * 0.03, 0.5)); col = AMBER if L_ < 800 else CYAN
            cr.new_path(); cr.move_to(cx, cy); LL = L_ if L_ < 800 else 330; cr.line_to(cx + math.cos(ang) * LL * gr, cy + math.sin(ang) * LL * gr)
            cr.set_source_rgba(*col, 0.85 * a); cr.set_line_width(3); cr.stroke()
        cr.new_path(); cr.arc(cx, cy, 26, 0, 6.283); cr.set_source_rgb(*WHITE); cr.fill()
        label(cr, "A LIMITED FOREST: GAPS OF DARKNESS", 960, 880, 40, PINK, ease(prog(lt, 1.0, 0.5)))

def sc_lifetime(cr, t, st, dur, v):
    title_block(cr, "STARS DON'T SHINE FOREVER", 190, t, 76, AMBER)
    rows = [("BIG BLUE STAR", (0.6, 0.75, 1), 50, 0.05, "A FEW MILLION YEARS"), ("THE SUN", SUNC, 34, 0.5, "ABOUT 10 BILLION YEARS"),
            ("SMALL RED DWARF", (1, 0.5, 0.35), 20, 1.0, "FAR LONGER")]
    for i, (name, col, r, frac, lab) in enumerate(rows):
        a = ease(prog(t, 0.4 + i * 0.6, 0.5)); y = 340 + i * 170
        glow_circle(cr, 260, y, r * 2.4, col, 0.6 * a); cr.new_path(); cr.arc(260, y, r, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
        text(cr, name, 360, y - 22, 38, WHITE, HEAD, align="l", alpha=a, spacing=1)
        w = 1300 * frac * ease(prog(t, 0.8 + i * 0.6, 1.5))
        cr.new_path(); rrect(cr, 360, y + 4, max(20, w), 34, 17); cr.set_source_rgba(*col, 0.85 * a); cr.fill()
        text(cr, lab, 380 + max(20, w), y + 32, 32, SOFT, align="l", alpha=a)
    k2 = s_at(st, 2)
    if t > k2:
        cr.set_source_rgba(0.02, 0.03, 0.08, 0.8 * ease(prog(t, k2, 0.4))); cr.paint()
        book(cr, 620, 560, 0.85 * back(prog(t, k2, 0.6)), 1, title="DARKNESS", year="1987")
        text(cr, "EDWARD HARRISON, 1987", 1250, 450, 54, WHITE, HEAD, alpha=ease(prog(t, k2 + 0.5, 0.5)), spacing=2)
        text(cr, "\"Darkness at Night\"", 1250, 530, 46, AMBER, alpha=ease(prog(t, k2 + 0.8, 0.5)))
        banner(cr, "MAIN REASON: A YOUNG UNIVERSE", 1250, 700, PINK, k2 + 4.0, t, 48)

# ---------------- chapter 7 ----------------
def sc_redshift(cr, t, st, dur, v):
    title_block(cr, "REDSHIFT: STRETCHED LIGHT", 190, t, 76, AMBER)
    galaxy(cr, 200, 470, 90, 1, rot=t * 0.1, seed=4)
    eye(cr, 1760, 470, 1.2, 1)
    stretch = ease(prog(t, 0.6, 5.0)); x0, x1 = 300, 1680
    # draw wave in segments with increasing wavelength
    x = x0; ph = t * 6; pts = []; lam0 = 50
    while x < x1:
        f = (x - x0) / (x1 - x0); lam = lam0 * (1 + 2.2 * f * stretch); pts.append((x, lam, f)); x += 3
    acc = 0; prev = None
    for (x, lam, f) in pts:
        acc += 3 / lam
        y = 470 + 60 * (1 - 0.5 * f * stretch) * math.sin(2 * math.pi * acc - ph)
        col = wl_col(f * 1.35 * stretch)
        if prev: cr.new_path(); cr.move_to(*prev); cr.line_to(x, y); cr.set_source_rgb(*col); cr.set_line_width(6); cr.stroke()
        prev = (x, y)
    k1 = on(t, st, 1)
    spectrum_bar(cr, 460, 700, 800, 46, k1, ir=k1)
    if k1 > 0:
        text(cr, "BLUE", 460, 790, 34, SOFT, HEAD, align="l", alpha=k1); text(cr, "RED", 1260, 790, 34, SOFT, HEAD, align="r", alpha=k1)
        text(cr, "INFRARED (INVISIBLE)", 1290, 790, 34, (1, 0.5, 0.45), HEAD, align="l", alpha=k1)
        mx = 460 + 1100 * ease(prog(t, s_at(st, 1) + 0.5, 4.0))
        cr.new_path(); cr.move_to(mx, 690); cr.line_to(mx - 16, 662); cr.line_to(mx + 16, 662); cr.close_path(); cr.set_source_rgba(*WHITE, k1); cr.fill()
    if t > s_at(st, 2): label(cr, "LONGER WAVES  =  LESS ENERGY  =  DIMMER", 960, 300, 40, PINK, on(t, st, 2))

def sc_webb(cr, t, st, dur, v):
    title_block(cr, "SEEING IN INFRARED", 190, t, 80, AMBER)
    starfield(cr, 0, 250, W, 650, 80, 0.6, t, seed=14)
    webb(cr, 640, 560, 1.15 * back(prog(t, 0, 0.7)), 1, t)
    label(cr, "SPACE TELESCOPE  \u2022  LAUNCHED 2021", 640, 860, 38, CYAN, ease(prog(t, 0.6, 0.5)))
    a = on(t, st, 1)
    for i in range(3):
        galaxy(cr, 1380 + i * 140, 360 + i * 150, 50, a, rot=i, seed=i, col=(1, 0.45, 0.35))
    if a > 0:
        for i in range(3):
            wave(cr, 900, 1320 + i * 140, 360 + i * 150, 70, 14, (0.9, 0.25, 0.2), 0.7 * a, t * 5 + i, 4)
        label(cr, "ANCIENT GALAXIES GLOW IN INFRARED", 1450, 860, 36, PINK, a)

# ---------------- chapter 8 ----------------
def sc_early(cr, t, st, dur, v):
    k1, k2, k3 = s_at(st, 1), s_at(st, 2), s_at(st, 3)
    clear = ease(prog(t, k2 + 1.5, 2.0)); fog = 1 - clear
    glow_circle(cr, 960, 560, 900, (1, 0.6, 0.25), 0.45 * (1 if t < k3 else 1) * (0.6 + 0.4 * fog))
    title_block(cr, "THE EARLY UNIVERSE", 190, t, 80, AMBER)
    rnd = random.Random(3)
    for i in range(70):
        x, y = rnd.uniform(150, 1770), rnd.uniform(270, 880)
        x += math.sin(t * 2 + i) * 8; y += math.cos(t * 1.7 + i) * 8
        if fog > 0.02:   # free electrons + protons
            cr.new_path(); cr.arc(x, y, 6, 0, 6.283); cr.set_source_rgba(0.5, 0.8, 1, fog); cr.fill()
            cr.new_path(); cr.arc(x + 30, y + 14, 10, 0, 6.283); cr.set_source_rgba(1, 0.45, 0.35, fog); cr.fill()
        if clear > 0:    # atoms: proton + orbiting electron
            cr.new_path(); cr.arc(x + 15, y + 7, 9, 0, 6.283); cr.set_source_rgba(1, 0.45, 0.35, clear); cr.fill()
            cr.new_path(); cr.arc(x + 15, y + 7, 22, 0, 6.283); cr.set_source_rgba(0.5, 0.8, 1, 0.5 * clear); cr.set_line_width(2); cr.stroke()
            ang = t * 4 + i; glow_circle(cr, x + 15 + 22 * math.cos(ang), y + 7 + 22 * math.sin(ang), 7, (0.5, 0.8, 1), clear)
    # photon path: zig-zag in fog, straight when clear
    if t > k1 * 0.5:
        if clear < 0.5:
            rnd2 = random.Random(int(t * 2)); px, py = 400, 560
            cr.new_path(); cr.move_to(px, py)
            for k in range(8): px += rnd2.uniform(-120, 160); py += rnd2.uniform(-120, 120); cr.line_to(px, py)
            cr.set_source_rgba(1, 1, 0.6, 0.9); cr.set_line_width(4); cr.stroke(); glow_circle(cr, px, py, 24, (1, 1, 0.6), 1)
        else:
            p = ((t - k2) / 2.5) % 1; photon_ray(cr, 150, 560, 1770, 560, (1, 1, 0.6), clear, t, n=5, width=4, speed=0.5)
    if t > k1 and clear < 0.5: label(cr, "A HOT, GLOWING FOG", 960, 900, 40, AMBER, on(t, st, 1) * (1 - clear * 2))
    if t > k2: label(cr, "380,000 YEARS: THE FOG CLEARS", 960, 900, 40, CYAN, clear)
    if t > k3:
        cr.set_source_rgba(1, 0.62, 0.3, 0.55 * ease(prog(t, k3, 1.0))); cr.paint()
        banner(cr, "THE WHOLE SKY GLOWED LIKE A STAR", 960, 560, AMBER, k3 + 0.6, t, 64)

def sc_cmb(cr, t, st, dur, v):
    title_block(cr, "STRETCHED 1,100 TIMES", 190, t, 80, AMBER)
    st_ = ease(prog(t, 0.6, 4.0))
    lam = 40 + 260 * st_
    wave(cr, 160, 1760, 420, lam, 60, wl_col(0.75 + 0.65 * st_), 1, t * 4, 7)
    text(cr, "VISIBLE GLOW", 260, 540, 34, (1, 0.8, 0.4), HEAD, align="l", alpha=1 - st_, spacing=1)
    text(cr, "MICROWAVES", 1660, 540, 40, CYAN, HEAD, align="r", alpha=st_, spacing=2)
    k1 = on(t, st, 1)
    if k1 > 0:
        cmb_map(cr, 760, 740, 330, 165, k1, t=t)
        text(cr, "2.7 K", 1350, 730, 110, WHITE, HEAD, alpha=k1, spacing=4)
        text(cr, "ABOUT -270 \u00b0C", 1350, 800, 46, CYAN, HEAD, alpha=k1, spacing=2)
        label(cr, "THE COSMIC MICROWAVE BACKGROUND", 960, 920, 38, PINK, ease(prog(t, s_at(st, 1) + 1.0, 0.5)))

def _pigeon(cr, x, y, s, a):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.save(); cr.scale(1.4, 1); cr.arc(0, 0, 20, 0, 6.283); cr.restore(); cr.set_source_rgba(0.6, 0.62, 0.7, a); cr.fill()
    cr.new_path(); cr.arc(26, -16, 11, 0, 6.283); cr.fill()
    cr.new_path(); cr.move_to(36, -16); cr.line_to(46, -12); cr.line_to(36, -10); cr.set_source_rgba(*AMBER, a); cr.fill()
    cr.new_path(); cr.move_to(-26, -4); cr.line_to(-48, -14); cr.line_to(-44, 6); cr.set_source_rgba(0.5, 0.52, 0.6, a); cr.fill()
    cr.restore()

def sc_horn(cr, t, st, dur, v):
    title_block(cr, "1964: A MYSTERIOUS HISS", 190, t, 80, AMBER)
    horn_antenna(cr, 760, 800, 1.3 * back(prog(t, 0, 0.7)), 1)
    label(cr, "PENZIAS & WILSON  \u2022  BELL LABS, NEW JERSEY", 760, 900, 34, CYAN, ease(prog(t, 0.6, 0.5)))
    a1 = on(t, st, 1)
    if a1 > 0:
        for i in range(9):
            ang = -2.6 + i * 0.32; R = 600
            x0, y0 = 1010 + math.cos(ang) * R, 440 + math.sin(ang) * R * 0.7
            wave_a = a1 * (0.5 + 0.5 * math.sin(t * 3 + i))
            photon_ray(cr, x0, y0, 1010, 440, CYAN, wave_a * 0.8, t + i * 0.2, n=3, width=3, line=0.1)
        bubble(cr, 1500, 300, ["Hssssss..."], back(prog(t, s_at(st, 1) + 0.5, 0.5)), 46)
        for i in range(2): _pigeon(cr, 860 + i * 90, 560 - i * 40 + 10 * math.sin(t * 3 + i), 1.0, a1 * (1 - ease(prog(t, s_at(st, 1) + 4.5, 0.8))))
    if t > s_at(st, 2):
        banner(cr, "THE AFTERGLOW OF THE BIG BANG", 1330, 650, AMBER, s_at(st, 2) + 0.2, t, 46)
        label(cr, "NOBEL PRIZE IN PHYSICS, 1978", 1330, 780, 38, PINK, ease(prog(t, s_at(st, 2) + 2.5, 0.5)))

def sc_static(cr, t, st, dur, v):
    k1 = s_at(st, 1)
    if t < k1:
        title_block(cr, "BIG BANG LIGHT ON YOUR TV", 190, t, 76, AMBER)
        old_tv(cr, 840, 570, 620, 440, 1, t, static=1)
        banner(cr, "ROUGHLY 1% OF THE STATIC", 960, 880, PINK, 1.5, t, 48)
    else:
        lt = t - k1; a = ease(prog(lt, 0, 0.6))
        title_block(cr, "IF WE COULD SEE MICROWAVES...", 190, lt, 76, AMBER)
        g = cairo.LinearGradient(0, 260, 0, 900); g.add_color_stop_rgba(0, 0.25, 0.5, 0.85, 0.7 * a); g.add_color_stop_rgba(1, 0.95, 0.55, 0.3, 0.6 * a)
        cr.new_path(); cr.rectangle(0, 250, W, 650); cr.set_source(g); cr.fill()
        cr.new_path(); cr.move_to(0, 900); cr.curve_to(500, 820, 1300, 860, 1920, 800); cr.line_to(1920, 1080); cr.line_to(0, 1080); cr.close_path(); cr.set_source_rgb(0.03, 0.04, 0.09); cr.fill()
        label(cr, "THE WHOLE SKY WOULD GLOW", 960, 560, 52, WHITE, ease(prog(lt, 1.0, 0.5)))

# ---------------- chapter 9 ----------------
def sc_future(cr, t, st, dur, v):
    cx, cy = 960, 560
    title_block(cr, "1998: EXPANSION IS SPEEDING UP", 190, t, 72, AMBER)
    rnd = random.Random(31); acc = prog(t, 0.5, max(1, dur - 1)) ** 2
    for i in range(26):
        gx, gy = rnd.uniform(-1, 1), rnd.uniform(-1, 1); c = rnd.random()
        sc_ = 1 + 2.2 * acc; x, y = cx + gx * 500 * sc_, cy + gy * 230 * sc_
        fade = clamp(1 - acc * 1.2 * math.hypot(gx, gy))
        col = wl_col(0.3 + 1.0 * acc * math.hypot(gx, gy))
        if 230 < y < 900: galaxy(cr, x, y, 30, fade, rot=c * 6, seed=i % 5, col=col)
    galaxy(cr, cx, cy, 60, 1, rot=t * 0.1, seed=1, col=(1, 0.95, 0.8))
    if t > s_at(st, 2): label(cr, "A DARKER, EMPTIER SKY", 960, 880, 44, PINK, on(t, st, 2))

def sc_recap(cr, t, st, dur, v):
    a = ease(prog(t, 0, 1.0))
    starfield(cr, 0, 120, W, 750, 180, a, t, seed=40)
    galaxy(cr, 1450, 330, 140, 0.8 * a, rot=t * 0.05, seed=6)
    cr.new_path(); cr.move_to(0, 870); cr.curve_to(400, 790, 900, 830, 1300, 850); cr.curve_to(1600, 860, 1800, 820, 1920, 830); cr.line_to(1920, 1080); cr.line_to(0, 1080); cr.close_path()
    cr.set_source_rgb(0.03, 0.04, 0.09); cr.fill()
    cr.save(); cr.translate(560, 800); cr.set_source_rgb(0.03, 0.04, 0.09)
    cr.new_path(); cr.arc(0, -70, 26, 0, 6.283); cr.fill(); cr.new_path(); rrect(cr, -30, -45, 60, 110, 26); cr.fill(); cr.restore()
    banner(cr, "THE DARKNESS IS EVIDENCE", 960, 470, AMBER, 4.0, t, 76)
    if t > s_at(st, 1): label(cr, "THE UNIVERSE HAD A BEGINNING", 960, 600, 44, CYAN, on(t, st, 1))

_old_tl = L.SCENES["timeline"]
def sc_timeline(cr, t, st, dur, v):
    if len(st) == len(v["items"]) + 1: st = st[1:]
    return _old_tl(cr, t, st, dur, v)

L.SCENES.update(timeline=sc_timeline, title=sc_title, scatter=sc_scatter, astro=sc_astro, infinite=sc_infinite, forest=sc_forest, shells=sc_shells,
                dust=sc_dust, lightspeed=sc_lightspeed, poe=sc_poe, expand=sc_expand, horizon=sc_horizon, lifetime=sc_lifetime,
                redshift=sc_redshift, webb=sc_webb, early=sc_early, cmb=sc_cmb, horn=sc_horn, static=sc_static, future=sc_future, recap=sc_recap)
