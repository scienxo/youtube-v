"""Reusable vector drawings for refrigerator / cooling episodes (Short #7, Long #7).
All take (cr, x, y, s, ...) with s a scale factor; they work at 9:16 and 16:9.
  fridge (modern 2-door, door can open, warm coils), monitor_top (GE 1927), icebox (wooden, ice block on top, sinking cold air),
  ice_block, snowflake, yakhchal (Persian ice house cutaway), clay_pot (evaporative cooling), molecule, thermometer,
  ship (sail/steam, cargo of ice or meat), truck (refrigerated), earth, bell_jar + vac_pump (Cullen), heat_wave arrow, arrow,
  sea, bacterium, milk, apple, fish, vial, cycle_diagram (evaporator -> compressor -> condenser -> valve, moving refrigerant)."""
import math, random, sys
sys.path.insert(0, "/home/claude/scienxo")
from engine import clamp, ease, ease_io, back, prog, rrect, text, glow_circle, pill, CYAN, AMBER, PINK, GREEN, WHITE, NAVY, SOFT, HEAD, BODY
import cairocffi as cairo

ICE = (0.72, 0.9, 1.0); ICE_D = (0.45, 0.72, 0.92); HOT = (0.98, 0.38, 0.25); COLD = (0.3, 0.7, 1.0)
WOOD = (0.55, 0.36, 0.2); WOOD_D = (0.38, 0.24, 0.13); MUD = (0.72, 0.55, 0.38); MUD_D = (0.55, 0.4, 0.27)
STEEL = (0.82, 0.85, 0.9); STEEL_D = (0.55, 0.6, 0.68); CREAM = (0.95, 0.94, 0.9); RED = (0.93, 0.27, 0.3)
SAND = (0.86, 0.72, 0.5); SEA = (0.1, 0.3, 0.55); LEAF = (0.25, 0.7, 0.4)

def temp_col(k):
    """0 = cold blue, 1 = hot red."""
    k = clamp(k)
    return (COLD[0] + (HOT[0] - COLD[0]) * k, COLD[1] + (HOT[1] - COLD[1]) * k, COLD[2] + (HOT[2] - COLD[2]) * k)

def arrow(cr, x0, y0, x1, y1, col, w=8, a=1.0, head=26):
    if a <= 0: return
    ang = math.atan2(y1 - y0, x1 - x0)
    cr.new_path(); cr.move_to(x0, y0); cr.line_to(x1 - head * 0.6 * math.cos(ang), y1 - head * 0.6 * math.sin(ang))
    cr.set_source_rgba(*col, a); cr.set_line_width(w); cr.stroke()
    cr.new_path(); cr.move_to(x1, y1)
    cr.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45))
    cr.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45)); cr.close_path(); cr.fill()

def heat_wave(cr, x0, y0, x1, y1, col, t, a=1.0, w=7, amp=12, head=True):
    """Wavy 'heat' arrow from (x0,y0) to (x1,y1), wave travels with t."""
    if a <= 0: return
    L = math.hypot(x1 - x0, y1 - y0); ang = math.atan2(y1 - y0, x1 - x0)
    cr.save(); cr.translate(x0, y0); cr.rotate(ang); cr.new_path()
    for i in range(0, int(L - 20) + 1, 4):
        yy = amp * math.sin(i * 0.08 - t * 8)
        (cr.move_to if i == 0 else cr.line_to)(i, yy)
    cr.set_source_rgba(*col, a); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    if head:
        cr.new_path(); cr.move_to(L, 0); cr.line_to(L - 30, -16); cr.line_to(L - 30, 16); cr.close_path(); cr.fill()
    cr.restore(); cr.new_path()

def snowflake(cr, x, y, r, a=1.0, rot=0.0, col=ICE):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.set_line_width(max(2, r * 0.14)); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(6):
        cr.save(); cr.rotate(k * math.pi / 3); cr.new_path()
        cr.move_to(0, 0); cr.line_to(0, -r)
        cr.move_to(0, -r * 0.55); cr.line_to(-r * 0.25, -r * 0.8); cr.move_to(0, -r * 0.55); cr.line_to(r * 0.25, -r * 0.8)
        cr.set_source_rgba(*col, a); cr.stroke(); cr.restore()
    cr.restore(); cr.new_path()

def ice_block(cr, x, y, w, h, a=1.0, melt=0.0):
    """Ice block with its top-left at (x, y)."""
    if a <= 0: return
    h2 = h * (1 - 0.5 * melt)
    cr.new_path(); rrect(cr, x, y + h - h2, w, h2, min(w, h2) * 0.12)
    g = cairo.LinearGradient(x, y, x + w, y + h); g.add_color_stop_rgba(0, *ICE, 0.95 * a); g.add_color_stop_rgba(1, *ICE_D, 0.9 * a)
    cr.set_source(g); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, 0.7 * a); cr.set_line_width(3); cr.stroke()
    cr.new_path(); cr.move_to(x + w * 0.15, y + h - h2 + h2 * 0.2); cr.line_to(x + w * 0.45, y + h - h2 + h2 * 0.2)
    cr.set_source_rgba(1, 1, 1, 0.8 * a); cr.set_line_width(4); cr.stroke(); cr.new_path()

def molecule(cr, x, y, r, col, a=1.0):
    if a <= 0: return
    cr.new_path(); g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(0.35, *col, a); g.add_color_stop_rgba(1, col[0] * 0.55, col[1] * 0.55, col[2] * 0.55, a)
    cr.arc(x, y, r, 0, 6.283); cr.set_source(g); cr.fill(); cr.new_path()

def thermometer(cr, x, y, h, level, a=1.0, col=None):
    """Bulb centre at (x, y); tube goes up by h. level 0..1."""
    if a <= 0: return
    col = col or temp_col(level)
    cr.new_path(); rrect(cr, x - 16, y - h, 32, h, 16); cr.set_source_rgba(1, 1, 1, 0.9 * a); cr.fill()
    cr.new_path(); cr.arc(x, y, 30, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.9 * a); cr.fill()
    cr.new_path(); cr.arc(x, y, 22, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    lh = (h - 20) * clamp(level)
    cr.new_path(); rrect(cr, x - 8, y - 10 - lh, 16, lh + 12, 8); cr.set_source_rgba(*col, a); cr.fill(); cr.new_path()

# ---------- foods ----------
def milk(cr, x, y, s, a=1.0):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    cr.move_to(-30, 0); cr.line_to(-30, -80); cr.line_to(-18, -100); cr.line_to(18, -100); cr.line_to(30, -80); cr.line_to(30, 0); cr.close_path()
    cr.set_source_rgba(1, 1, 1, a); cr.fill()
    cr.new_path(); cr.rectangle(-30, -60, 60, 30); cr.set_source_rgba(*CYAN, a); cr.fill(); cr.restore(); cr.new_path()

def apple(cr, x, y, s, a=1.0, col=RED):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    cr.arc(-12, 0, 24, 0, 6.283); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.arc(12, 0, 24, 0, 6.283); cr.fill()
    cr.new_path(); cr.move_to(0, -20); cr.line_to(4, -38); cr.set_source_rgba(*WOOD_D, a); cr.set_line_width(4); cr.stroke()
    cr.new_path(); cr.save(); cr.translate(14, -32); cr.scale(1, 0.5); cr.arc(0, 0, 12, 0, 6.283); cr.restore(); cr.set_source_rgba(*LEAF, a); cr.fill()
    cr.restore(); cr.new_path()

def fish(cr, x, y, s, a=1.0, col=(0.6, 0.75, 0.85)):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    cr.save(); cr.scale(1, 0.45); cr.arc(0, 0, 50, 0, 6.283); cr.restore(); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.move_to(42, 0); cr.line_to(75, -22); cr.line_to(75, 22); cr.close_path(); cr.fill()
    cr.new_path(); cr.arc(-30, -5, 5, 0, 6.283); cr.set_source_rgba(*NAVY, a); cr.fill(); cr.restore(); cr.new_path()

def meat(cr, x, y, s, a=1.0, col=(0.85, 0.35, 0.38)):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    cr.save(); cr.scale(1, 0.75); cr.arc(0, 0, 40, 0, 6.283); cr.restore(); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.save(); cr.scale(1, 0.75); cr.arc(8, 4, 14, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 0.95, 0.9, a); cr.fill()
    cr.restore(); cr.new_path()

def vial(cr, x, y, s, a=1.0, col=CYAN):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path()
    rrect(cr, -18, -70, 36, 70, 8); cr.set_source_rgba(1, 1, 1, 0.85 * a); cr.fill()
    cr.new_path(); rrect(cr, -18, -40, 36, 40, 8); cr.set_source_rgba(*col, a); cr.fill()
    cr.new_path(); cr.rectangle(-20, -86, 40, 18); cr.set_source_rgba(*PINK, a); cr.fill(); cr.restore(); cr.new_path()

def bacterium(cr, x, y, r, a=1.0, t=0.0, col=GREEN):
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.rotate(math.sin(t * 2 + x) * 0.4); cr.new_path()
    rrect(cr, -r, -r * 0.45, 2 * r, r * 0.9, r * 0.45); cr.set_source_rgba(*col, 0.85 * a); cr.fill()
    cr.set_line_width(2)
    for k in range(4):
        cr.new_path(); cr.move_to(-r + k * r * 0.6, r * 0.4); cr.curve_to(-r + k * r * 0.6, r * 0.8, -r * 0.8 + k * r * 0.6, r * 0.7, -r * 0.7 + k * r * 0.6, r)
        cr.set_source_rgba(*col, 0.7 * a); cr.stroke()
    cr.restore(); cr.new_path()

# ---------- fridges ----------
def fridge(cr, x, y, s, a=1.0, door=0.0, t=0.0, coils=0.0, food=True, cold=0.0):
    """Modern two-door fridge, bottom centre at (x, y); 640*s tall, 340*s wide.
    door 0..1 opens the main (lower) door; coils 0..1 shows warm coils at the back (drawn to the right)."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    W_, H_ = 340, 640
    if coils > 0:
        for i in range(9):
            yy = -H_ + 80 + i * 58
            cr.new_path(); cr.move_to(W_ / 2 + 6, yy); cr.line_to(W_ / 2 + 40, yy); cr.line_to(W_ / 2 + 40, yy + 29); cr.line_to(W_ / 2 + 6, yy + 29)
            cr.set_source_rgba(*HOT, coils * a * (0.6 + 0.4 * math.sin(t * 4 + i))); cr.set_line_width(6); cr.stroke()
        glow_circle(cr, W_ / 2 + 30, -H_ / 2, 200, HOT, 0.3 * coils * a)
    # body
    cr.new_path(); rrect(cr, -W_ / 2, -H_, W_, H_, 26)
    g = cairo.LinearGradient(-W_ / 2, 0, W_ / 2, 0); g.add_color_stop_rgba(0, *STEEL, a); g.add_color_stop_rgba(1, *STEEL_D, a)
    cr.set_source(g); cr.fill()
    # interior (visible when door opens)
    top = -H_ + 210
    cr.new_path(); rrect(cr, -W_ / 2 + 16, top + 10, W_ - 32, H_ - 230, 12); cr.set_source_rgba(0.85, 0.95, 1.0, a); cr.fill()
    if cold > 0: glow_circle(cr, 0, top + 200, 220, COLD, 0.35 * cold * a)
    for sy in (top + 140, top + 270):
        cr.new_path(); cr.rectangle(-W_ / 2 + 16, sy, W_ - 32, 6); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    if food:
        milk(cr, -90, top + 138, 0.9, a); apple(cr, 10, top + 118, 0.85, a); apple(cr, 70, top + 120, 0.75, a, (0.95, 0.75, 0.2))
        fish(cr, -40, top + 240, 0.9, a); cr.new_path(); rrect(cr, 50, top + 210, 80, 56, 8); cr.set_source_rgba(*AMBER, a); cr.fill()
        cr.new_path(); rrect(cr, -110, top + 320, 220, 70, 10); cr.set_source_rgba(*LEAF, 0.8 * a); cr.fill()
    # freezer door
    cr.new_path(); rrect(cr, -W_ / 2 + 6, -H_ + 6, W_ - 12, 196, 22); cr.set_source_rgba(*STEEL, a); cr.fill()
    cr.new_path(); rrect(cr, W_ / 2 - 46, -H_ + 60, 14, 90, 7); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    # main door (swings, shown as horizontal squash)
    k = 1 - 0.85 * ease(door)
    dw = (W_ - 12) * k
    cr.new_path(); rrect(cr, -W_ / 2 + 6, top + 2, dw, H_ - 214, 22)
    g = cairo.LinearGradient(-W_ / 2, 0, -W_ / 2 + dw, 0); g.add_color_stop_rgba(0, *STEEL, a); g.add_color_stop_rgba(1, *(STEEL_D if door > 0 else STEEL), a)
    cr.set_source(g); cr.fill()
    if door < 0.5:
        cr.new_path(); rrect(cr, -W_ / 2 + 6 + dw - 40, top + 40, 14, 140, 7); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    if door > 0.1:
        for i in range(5):
            p = ((t * 0.5 + i / 5) % 1)
            cr.new_path(); cr.move_to(-60 + i * 30, top + 380 + p * 160); cr.curve_to(-40 + i * 30, top + 400 + p * 160, -80 + i * 30, top + 420 + p * 160, -60 + i * 30, top + 440 + p * 160)
            cr.set_source_rgba(*ICE, 0.6 * (1 - p) * a * door); cr.set_line_width(5); cr.stroke()
    cr.restore(); cr.new_path()

def monitor_top(cr, x, y, s, a=1.0, t=0.0):
    """GE Monitor Top style: white cabinet on short legs with a round machine housing on top. Bottom centre at (x, y)."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for lx in (-110, 100):
        cr.new_path(); cr.rectangle(lx, -60, 14, 60); cr.set_source_rgba(0.2, 0.2, 0.25, a); cr.fill()
    cr.new_path(); rrect(cr, -140, -480, 280, 420, 18); cr.set_source_rgba(*CREAM, a); cr.fill()
    cr.new_path(); rrect(cr, -126, -466, 252, 392, 12); cr.set_source_rgba(0.88, 0.87, 0.82, a); cr.set_line_width(4); cr.stroke()
    cr.new_path(); rrect(cr, 80, -320, 26, 70, 8); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    # cylinder housing
    cr.new_path(); rrect(cr, -110, -530, 220, 50, 8); cr.set_source_rgba(0.9, 0.9, 0.88, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(0, -640); cr.rectangle(-95, 0, 190, 110); cr.restore(); cr.set_source_rgba(*CREAM, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(0, -640); cr.scale(1, 0.25); cr.arc(0, 0, 95, 0, 6.283); cr.restore(); cr.set_source_rgba(0.98, 0.98, 0.96, a); cr.fill()
    for i in range(6):
        cr.new_path(); cr.move_to(-95, -620 + i * 16); cr.line_to(95, -620 + i * 16); cr.set_source_rgba(0.7, 0.7, 0.68, a); cr.set_line_width(3); cr.stroke()
    hum = 0.5 + 0.5 * math.sin(t * 12)
    for k in range(2):
        cr.new_path(); cr.arc(0, -600, 120 + k * 40 + hum * 10, -2.6, -0.5); cr.set_source_rgba(*CYAN, 0.35 * a); cr.set_line_width(4); cr.stroke()
    cr.restore(); cr.new_path()

def icebox(cr, x, y, s, a=1.0, t=0.0, flow=1.0, melt=0.0):
    """Wooden icebox, bottom centre (x, y), 560*s tall. Front cut open: ice block top, food below, cold air sinking."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -180, -560, 360, 560, 14); cr.set_source_rgba(*WOOD, a); cr.fill()
    cr.new_path(); rrect(cr, -160, -540, 320, 520, 8); cr.set_source_rgba(*STEEL, a); cr.fill()
    cr.new_path(); cr.rectangle(-160, -380, 320, 10); cr.set_source_rgba(*WOOD_D, a); cr.fill()
    ice_block(cr, -110, -520, 220, 120, a, melt)
    milk(cr, -80, -40, 1.1, a); meat(cr, 40, -80, 1.1, a); apple(cr, 90, -230, 0.9, a); fish(cr, -50, -250, 0.9, a)
    if flow > 0:
        for side in (-1, 1):
            for i in range(3):
                p = ((t * 0.4 + i / 3) % 1)
                yy = -360 + p * 300
                cr.new_path(); cr.arc(side * 130, yy, 14 * (1 - p * 0.4), 0, 6.283); cr.set_source_rgba(*COLD, 0.7 * (1 - p) * a * flow); cr.fill()
            arrow(cr, side * 130, -360, side * 130, -150, COLD, 6, 0.5 * a * flow, 20)
    cr.restore(); cr.new_path()

# ---------- old ways ----------
def yakhchal(cr, x, y, s, a=1.0, t=0.0, cut=1.0, ice=1.0):
    """Persian yakhchal: tall mud-brick dome over a deep pit. Ground level at y, centre x. cut 0..1 reveals the cutaway pit."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    # ground
    cr.new_path(); cr.rectangle(-520, 0, 1040, 260); cr.set_source_rgba(*MUD_D, a * 0.9); cr.fill()
    # pit (cutaway)
    if cut > 0:
        cr.new_path(); cr.move_to(-200, 0); cr.line_to(-140, 230); cr.line_to(140, 230); cr.line_to(200, 0); cr.close_path()
        cr.set_source_rgba(0.12, 0.1, 0.12, a * cut); cr.fill()
        if ice > 0:
            for r in range(3):
                for c in range(4 - (r == 0)):
                    bx = -150 + c * 76 + (r % 2) * 30 + (r == 0) * 20; by = 160 - r * 62
                    ice_block(cr, bx, by, 70, 56, a * cut * ease(clamp(ice * 4 - (r * 4 + c) * 0.25)))
    # dome (stepped cone)
    cr.new_path(); cr.move_to(-260, 0); cr.curve_to(-230, -200, -90, -420, 0, -470); cr.curve_to(90, -420, 230, -200, 260, 0); cr.close_path()
    g = cairo.LinearGradient(-260, 0, 260, 0); g.add_color_stop_rgba(0, *MUD, a); g.add_color_stop_rgba(1, *MUD_D, a)
    cr.set_source(g)
    if cut > 0:
        cr.fill_preserve(); cr.set_source_rgba(0.12, 0.1, 0.12, a * cut * 0.0); cr.new_path()
        # cut away front half of dome: draw it as outline + inner shade
        cr.move_to(-260, 0); cr.curve_to(-230, -200, -90, -420, 0, -470); cr.curve_to(90, -420, 230, -200, 260, 0); cr.close_path()
        cr.set_source_rgba(0.2, 0.16, 0.16, a * cut * 0.75); cr.fill()
        cr.new_path(); cr.move_to(-260, 0); cr.curve_to(-230, -200, -90, -420, 0, -470); cr.curve_to(90, -420, 230, -200, 260, 0)
        cr.set_source_rgba(*MUD, a); cr.set_line_width(34); cr.stroke()
    else:
        cr.fill()
    for i in range(1, 6):
        yy = -i * 75; hw = 255 * math.sqrt(max(0, 1 - (i * 75 / 470) ** 1.6))
        cr.new_path(); cr.move_to(-hw, yy); cr.line_to(hw, yy); cr.set_source_rgba(0.45, 0.32, 0.2, 0.5 * a * (1 - cut)); cr.set_line_width(3); cr.stroke()
    cr.restore(); cr.new_path()

def clay_pot(cr, x, y, s, a=1.0, t=0.0, evap=1.0):
    """Porous clay pot, bottom centre (x, y), ~300*s tall, with water droplets on the surface evaporating."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.move_to(-60, 0); cr.curve_to(-190, -40, -190, -230, -80, -270); cr.line_to(-70, -310); cr.line_to(70, -310); cr.line_to(80, -270)
    cr.curve_to(190, -230, 190, -40, 60, 0); cr.close_path()
    g = cairo.LinearGradient(-180, 0, 180, 0); g.add_color_stop_rgba(0, 0.78, 0.45, 0.3, a); g.add_color_stop_rgba(1, 0.55, 0.3, 0.2, a)
    cr.set_source(g); cr.fill()
    rnd = random.Random(3)
    for i in range(14):
        px = rnd.uniform(-130, 130); py = rnd.uniform(-240, -40)
        cr.new_path(); cr.arc(px, py, 6, 0, 6.283); cr.set_source_rgba(*ICE, 0.8 * a); cr.fill()
    if evap > 0:
        for i in range(8):
            p = ((t * 0.35 + i / 8) % 1); px = -150 + i * 42 + 20 * math.sin(t + i)
            yy = -150 - p * 260
            cr.new_path()
            for j in range(0, 60, 4):
                xx = px + 10 * math.sin(j * 0.2 + t * 3 + i); (cr.move_to if j == 0 else cr.line_to)(xx, yy - j)
            cr.set_source_rgba(1, 1, 1, 0.5 * (1 - p) * a * evap); cr.set_line_width(4); cr.stroke()
    cr.restore(); cr.new_path()

def sea(cr, x0, x1, y, t, a=1.0, col=SEA):
    if a <= 0: return
    cr.new_path(); cr.move_to(x0, y)
    for x in range(int(x0), int(x1) + 1, 10): cr.line_to(x, y + 10 * math.sin(x * 0.02 + t * 2))
    cr.line_to(x1, y + 400); cr.line_to(x0, y + 400); cr.close_path(); cr.set_source_rgba(*col, a); cr.fill(); cr.new_path()

def ship(cr, x, y, s, a=1.0, t=0.0, cargo="ice", sails=True, cut=1.0):
    """Sailing ship at waterline (x, y), facing right; hull ~520*s long. cargo 'ice'|'meat' shown in a cutaway hold."""
    if a <= 0: return
    cr.save(); cr.translate(x, y + 6 * math.sin(t * 2)); cr.rotate(0.02 * math.sin(t * 1.6)); cr.scale(s, s)
    cr.new_path(); cr.move_to(-260, -90); cr.line_to(270, -90); cr.line_to(200, 20); cr.line_to(-220, 20); cr.close_path()
    cr.set_source_rgba(*WOOD_D, a); cr.fill()
    if cut > 0:
        cr.new_path(); rrect(cr, -200, -80, 380, 86, 8); cr.set_source_rgba(0.1, 0.08, 0.1, a * cut); cr.fill()
        for i in range(8):
            bx = -190 + i * 46
            if cargo == "ice": ice_block(cr, bx, -70, 40, 66, a * cut)
            else: meat(cr, bx + 20, -36, 0.5, a * cut)
        if cargo == "meat":
            for k in range(5): snowflake(cr, -170 + k * 85, -58, 10, a * cut * 0.8, t)
    cr.new_path(); cr.rectangle(-260, -100, 530, 12); cr.set_source_rgba(*WOOD, a); cr.fill()
    if sails:
        for mx, hgt in ((-120, 360), (60, 420), (200, 300)):
            cr.new_path(); cr.rectangle(mx - 5, -90 - hgt, 10, hgt); cr.set_source_rgba(*WOOD, a); cr.fill()
            for k in range(2):
                sy = -90 - hgt + 30 + k * hgt * 0.45; sw = 120 - k * 10; sh = hgt * 0.38
                bulge = 14 + 6 * math.sin(t * 2 + mx)
                cr.new_path(); cr.move_to(mx - sw / 2, sy); cr.line_to(mx + sw / 2, sy)
                cr.curve_to(mx + sw / 2 + bulge, sy + sh / 2, mx + sw / 2 + bulge, sy + sh / 2, mx + sw / 2, sy + sh)
                cr.line_to(mx - sw / 2, sy + sh); cr.curve_to(mx - sw / 2 + bulge, sy + sh / 2, mx - sw / 2 + bulge, sy + sh / 2, mx - sw / 2, sy)
                cr.set_source_rgba(*CREAM, a); cr.fill()
    cr.restore(); cr.new_path()

def truck(cr, x, y, s, a=1.0, t=0.0):
    """Refrigerated truck, wheels on y, facing right; ~560*s long."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -280, -250, 380, 200, 12); cr.set_source_rgba(0.95, 0.96, 1, a); cr.fill()
    snowflake(cr, -90, -150, 55, a, t * 0.5, COLD)
    cr.new_path(); rrect(cr, -270, -290, 70, 40, 6); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    cr.new_path(); cr.move_to(110, -50); cr.line_to(110, -200); cr.line_to(210, -200); cr.line_to(270, -120); cr.line_to(270, -50); cr.close_path()
    cr.set_source_rgba(*CYAN, a); cr.fill()
    cr.new_path(); cr.move_to(130, -185); cr.line_to(200, -185); cr.line_to(245, -125); cr.line_to(130, -125); cr.close_path(); cr.set_source_rgba(*NAVY, a); cr.fill()
    cr.new_path(); cr.rectangle(-290, -55, 570, 20); cr.set_source_rgba(0.2, 0.2, 0.25, a); cr.fill()
    for wx in (-200, -120, 190):
        cr.new_path(); cr.arc(wx, -20, 36, 0, 6.283); cr.set_source_rgba(0.1, 0.1, 0.12, a); cr.fill()
        cr.new_path(); cr.arc(wx, -20, 14, 0, 6.283); cr.set_source_rgba(*STEEL, a); cr.fill()
    cr.restore(); cr.new_path()

def earth(cr, x, y, r, a=1.0, t=0.0):
    if a <= 0: return
    glow_circle(cr, x, y, r * 1.35, CYAN, 0.25 * a)
    cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(0.08, 0.28, 0.6, a); cr.fill()
    cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    for (ox, oy, rr) in [(-0.4, -0.3, 0.45), (0.45, 0.35, 0.38), (-0.1, 0.55, 0.3), (0.6, -0.5, 0.26), (-0.8, 0.3, 0.25)]:
        px = x + ((ox * r + t * r * 0.15 + 2 * r) % (4 * r) - 2 * r)
        cr.new_path(); cr.arc(px, y + oy * r, rr * r, 0, 6.283); cr.set_source_rgba(0.2, 0.65, 0.42, a); cr.fill()
    cr.new_path(); cr.save(); cr.translate(x, y + r * 0.95); cr.scale(1, 0.25); cr.arc(0, 0, r * 0.6, 0, 6.283); cr.restore(); cr.set_source_rgba(1, 1, 1, 0.9 * a); cr.fill()
    cr.restore(); cr.new_path()

def bell_jar(cr, x, y, s, a=1.0, t=0.0, boil=0.0, frost=0.0):
    """Glass bell jar on a plate (base at y), with a dish of ether inside boiling, and a vacuum pipe on the right."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -220, 0, 440, 30, 8); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    cr.new_path(); cr.rectangle(200, 5, 200, 18); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    # dish
    cr.new_path(); cr.move_to(-110, -70); cr.line_to(110, -70); cr.line_to(90, 0); cr.line_to(-90, 0); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.35 * a); cr.fill()
    cr.new_path(); cr.rectangle(-104, -50, 208, 50); cr.set_source_rgba(*ICE, 0.55 * a); cr.fill()
    if frost > 0:
        cr.new_path(); cr.move_to(-112, -72); cr.line_to(112, -72); cr.line_to(92, 2); cr.line_to(-92, 2); cr.close_path()
        cr.set_source_rgba(1, 1, 1, 0.75 * frost * a); cr.set_line_width(12); cr.stroke()
        for k in range(5): snowflake(cr, -80 + k * 40, -95, 14, frost * a, t)
    if boil > 0:
        rnd = random.Random(5)
        for i in range(16):
            p = ((t * (0.7 + rnd.random() * 0.6) + rnd.random()) % 1)
            bx = rnd.uniform(-90, 90); by = -10 - p * 260
            cr.new_path(); cr.arc(bx + 6 * math.sin(t * 5 + i), by, 5 + 5 * rnd.random(), 0, 6.283)
            cr.set_source_rgba(*ICE, (0.9 - 0.8 * p) * a * boil); cr.set_line_width(3); cr.stroke()
    # jar glass
    cr.new_path(); cr.move_to(-190, 0); cr.line_to(-190, -300); cr.curve_to(-190, -420, 190, -420, 190, -300); cr.line_to(190, 0)
    cr.set_source_rgba(0.8, 0.92, 1, 0.12 * a); cr.fill_preserve(); cr.set_source_rgba(0.85, 0.95, 1, 0.7 * a); cr.set_line_width(6); cr.stroke()
    cr.new_path(); cr.arc(0, -430, 22, 0, 6.283); cr.set_source_rgba(0.85, 0.95, 1, 0.7 * a); cr.fill()
    cr.new_path(); cr.move_to(-150, -320); cr.curve_to(-150, -360, -120, -380, -90, -385); cr.set_source_rgba(1, 1, 1, 0.5 * a); cr.set_line_width(8); cr.stroke()
    cr.restore(); cr.new_path()

def vac_pump(cr, x, y, s, a=1.0, t=0.0, run=1.0):
    """Hand vacuum pump (base at y): cylinder with a lever that pumps."""
    if a <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); rrect(cr, -90, 0, 180, 30, 8); cr.set_source_rgba(*WOOD_D, a); cr.fill()
    cr.new_path(); rrect(cr, -45, -300, 90, 300, 14); cr.set_source_rgba(0.82, 0.62, 0.3, a); cr.fill()
    py = -300 - 60 - 50 * math.sin(t * 5) * run
    cr.new_path(); cr.rectangle(-8, py, 16, -300 - py); cr.set_source_rgba(*STEEL_D, a); cr.fill()
    cr.new_path(); rrect(cr, -70, py - 14, 140, 24, 10); cr.set_source_rgba(*STEEL, a); cr.fill()
    cr.restore(); cr.new_path()

# ---------- the refrigeration cycle ----------
def _loop_pt(u, x0, y0, x1, y1):
    """Point at fraction u along rectangle loop: top edge L->R, right edge down, bottom R->L, left edge up."""
    w, h = x1 - x0, y1 - y0; per = 2 * (w + h); d = (u % 1) * per
    if d < w: return x0 + d, y0
    d -= w
    if d < h: return x1, y0 + d
    d -= h
    if d < w: return x1 - d, y1
    d -= w
    return x0, y1 - d

def cycle_diagram(cr, x0, y0, x1, y1, t, a=1.0, step=-1, labels=True, size=34, flow=1.0, box=True):
    """Fridge cycle as a loop. Left edge = evaporator (inside the cold box), bottom = compressor,
    right edge = condenser (outside, hot), top = expansion valve. Refrigerant flows: left edge downward? -> we use
    the order evaporator(left, going down) -> compressor(bottom) -> condenser(right, going up) -> valve(top) -> back.
    step 0..3 highlights a part (-1 none)."""
    if a <= 0: return
    w, h = x1 - x0, y1 - y0
    if box:
        cr.new_path(); rrect(cr, x0 - w * 0.22, y0 - h * 0.12, w * 0.5, h * 1.24, 26); cr.set_source_rgba(*COLD, 0.12 * a); cr.fill_preserve()
        cr.set_source_rgba(*COLD, 0.6 * a); cr.set_line_width(4); cr.stroke()
        text(cr, "INSIDE THE FRIDGE", x0 + w * 0.03, y0 - h * 0.17, size * 0.75, COLD, HEAD, alpha=a, spacing=2)
        text(cr, "YOUR KITCHEN", x1, y0 - h * 0.17, size * 0.75, HOT, HEAD, alpha=a, spacing=2)
    # pipe: path order (clockwise in screen coords starting top-left going right): we want flow
    # evaporator: left edge downward; compressor: bottom left->right; condenser: right edge upward; valve: top right->left.
    def pt(u):  # u 0..1 counter-clockwise: start top-left, go down left edge...
        per = 2 * (w + h); d = (u % 1) * per
        if d < h: return x0, y0 + d, 0.05
        d -= h
        if d < w: return x0 + d, y1, 0.05 + 0.9 * (d / w)
        d -= w
        if d < h: return x1, y1 - d, 0.95 - 0.55 * (d / h)
        d -= h
        return x1 - d, y0, 0.4 * (1 - d / w) if d / w < 0.55 else 0.0
    # pipe segments coloured by temperature
    N = 240
    for i in range(N):
        xa, ya, ka = pt(i / N); xb, yb, kb = pt((i + 1) / N)
        cr.new_path(); cr.move_to(xa, ya); cr.line_to(xb, yb); cr.set_source_rgba(*temp_col(ka), 0.85 * a); cr.set_line_width(16); cr.stroke()
    # zig-zag coils on evaporator (left) and condenser (right)
    for xx, col in ((x0, COLD), (x1, HOT)):
        cr.new_path()
        for j in range(13):
            yy = y0 + h * 0.15 + j * h * 0.7 / 12
            cr.line_to(xx + (-1 if j % 2 else 1) * w * 0.07, yy)
        cr.set_source_rgba(*col, a); cr.set_line_width(10); cr.stroke()
    # compressor (bottom middle)
    cx, cy = (x0 + x1) / 2, y1
    hl = lambda i: 1.0 if step == i else (0.55 if step >= 0 else 0.9)
    cr.new_path(); rrect(cr, cx - w * 0.13, cy - h * 0.13, w * 0.26, h * 0.26, 20); cr.set_source_rgba(0.2, 0.22, 0.3, a); cr.fill_preserve()
    cr.set_source_rgba(*AMBER, a * hl(1)); cr.set_line_width(6 if step == 1 else 3); cr.stroke()
    # piston pump: crank wheel turning, piston rod going up and down
    r = h * 0.06; ang = t * 6 * flow; px_, py_ = cx + r * math.cos(ang), cy + h * 0.04 + r * math.sin(ang)
    cr.new_path(); cr.arc(cx, cy + h * 0.04, r * 1.4, 0, 6.283); cr.set_source_rgba(*AMBER, 0.35 * a); cr.fill()
    cr.new_path(); cr.move_to(px_, py_); cr.line_to(cx, cy - h * 0.06 + r * math.sin(ang) * 0.6); cr.set_source_rgba(*AMBER, a); cr.set_line_width(5); cr.stroke()
    cr.new_path(); rrect(cr, cx - w * 0.05, cy - h * 0.1 + r * math.sin(ang) * 0.6, w * 0.1, h * 0.05, 4); cr.set_source_rgba(*AMBER, a); cr.fill()
    cr.new_path(); cr.arc(px_, py_, 5, 0, 6.283); cr.set_source_rgba(1, 1, 1, a); cr.fill()
    # valve (top middle-left)
    vx, vy = x0 + w * 0.5, y0
    cr.new_path(); cr.move_to(vx - 30, vy - 26); cr.line_to(vx + 30, vy + 26); cr.line_to(vx + 30, vy - 26); cr.line_to(vx - 30, vy + 26); cr.close_path()
    cr.set_source_rgba(*PINK, a * hl(3)); cr.fill()
    # highlight glow
    spots = [(x0, (y0 + y1) / 2, COLD), (cx, cy, AMBER), (x1, (y0 + y1) / 2, HOT), (vx, vy, PINK)]
    if 0 <= step < 4:
        sx, sy, sc = spots[step]; glow_circle(cr, sx, sy, h * 0.45, sc, 0.35 * a)
    # moving refrigerant blobs
    for i in range(14):
        u = (i / 14 + t * 0.06 * flow) % 1; px, py, k = pt(u)
        molecule(cr, px, py, 13, temp_col(k), a)
    if labels:
        ly = y1 + h * 0.13 + size * 1.3
        names = [("1 EVAPORATOR", x0 - w * 0.02, ly, COLD, "c"), ("2 COMPRESSOR", cx, ly, AMBER, "c"),
                 ("3 CONDENSER", x1 + w * 0.02, ly, HOT, "c"), ("4 VALVE", vx, y0 - size * 0.9, PINK, "c")]
        for i, (nm, lx, ly, col, al) in enumerate(names):
            al_ = a * (1.0 if step < 0 or step == i else 0.45)
            if al == "r": text(cr, nm, lx - w * 0.1, ly + size * 0.35, size, col, HEAD, align="r", alpha=al_, spacing=2)
            elif al == "l": text(cr, nm, lx + w * 0.1, ly + size * 0.35, size, col, HEAD, align="l", alpha=al_, spacing=2)
            else: text(cr, nm, lx, ly, size, col, HEAD, alpha=al_, spacing=2)
