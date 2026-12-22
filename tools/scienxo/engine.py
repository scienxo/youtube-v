"""Scienxo video engine: 1080x1920 Shorts with animated vector scenes,
karaoke captions, header, end card, music bed. Episodes supply scene functions."""
import math, json, random, subprocess, sys
import cairocffi as cairo
import numpy as np

W, H, FPS = 1080, 1920, 30
CYAN = (0.13, 0.83, 0.93); AMBER = (0.98, 0.75, 0.14); PINK = (0.96, 0.45, 0.71)
GREEN = (0.29, 0.87, 0.5); WHITE = (1, 1, 1); NAVY = (0.03, 0.05, 0.13); SOFT = (0.75, 0.82, 0.95)
HEAD = "Anton"; BODY = "Fira Sans"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back(x):
    x = clamp(x); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def prog(t, a, d): return clamp((t - a) / d)

def rrect(cr, x, y, w, h, r):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()

def text(cr, s, x, y, size, color=WHITE, font=BODY, bold=True, align="c", alpha=1.0, spacing=0):
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)
    ext = cr.text_extents(s); w = ext[4] + spacing * max(0, len(s) - 1)
    sx = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    cr.set_source_rgba(*color, alpha)
    if spacing:
        for ch in s:
            cr.move_to(sx, y); cr.show_text(ch); sx += cr.text_extents(ch)[4] + spacing
    else:
        cr.move_to(sx, y); cr.show_text(s)
    cr.new_path()
    return w

def glow_circle(cr, x, y, r, color, alpha=1.0):
    cr.new_path(); g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *color, alpha); g.add_color_stop_rgba(1, *color, 0)
    cr.set_source(g); cr.arc(x, y, r, 0, 2 * math.pi); cr.fill()

def pill(cr, s, x, y, size, fg, bg, alpha=1.0, pad=26):
    cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s)[4]; h = size * 1.55
    rrect(cr, x - w / 2 - pad, y - h / 2, w + 2 * pad, h, h / 2); cr.set_source_rgba(*bg, alpha); cr.fill()
    text(cr, s, x, y + size * 0.36, size, fg, alpha=alpha)

def make_background(seed=7):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.02, 0.04, 0.12); g.add_color_stop_rgb(0.55, 0.05, 0.07, 0.2); g.add_color_stop_rgb(1, 0.02, 0.03, 0.09)
    cr.set_source(g); cr.paint()
    glow_circle(cr, 180, 380, 700, (0.2, 0.15, 0.5), 0.35); glow_circle(cr, 950, 1300, 650, (0.05, 0.35, 0.45), 0.25)
    rnd = random.Random(seed)
    for _ in range(260):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([1, 1, 1.4, 2, 2.6])
        cr.set_source_rgba(1, 1, 1, rnd.uniform(0.15, 0.6)); cr.arc(x, y, r, 0, 6.283); cr.fill()
    return surf

def header(cr, t, series):
    cr.new_path(); a = ease(prog(t, 0.1, 0.6))
    # atom logo
    cx, cy = 118, 128
    cr.save(); cr.translate(cx, cy); cr.set_line_width(4)
    for k in range(3):
        cr.save(); cr.rotate(k * math.pi / 3 + t * 0.6); cr.scale(1, 0.38)
        cr.arc(0, 0, 42, 0, 6.283); cr.restore(); cr.set_source_rgba(*CYAN, a); cr.stroke()
    cr.arc(0, 0, 9, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill(); cr.restore()
    text(cr, "SCIENXO", 180, 150, 60, WHITE, HEAD, align="l", alpha=a, spacing=3)
    cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(30)
    w = cr.text_extents(series)[4]
    pill(cr, series, W - 50 - w / 2 - 22, 130, 30, NAVY, AMBER, a, pad=22)

# ---------- captions ----------
def caption_groups(lines, maxw=4, maxc=24):
    groups = []
    for ln in lines:
        words = ln["text"].split(); dur = ln["end"] - ln["start"]
        total = sum(len(w) + 1 for w in words); t = ln["start"]; cur = []
        timed = []
        for w in words:
            d = dur * (len(w) + 1) / total; timed.append((w, t, t + d)); t += d
        for w in timed:
            if cur and (len(cur) >= maxw or sum(len(x[0]) + 1 for x in cur) + len(w[0]) > maxc or cur[-1][0][-1] in ".,:!?"):
                groups.append(cur); cur = []
            cur.append(w)
        if cur: groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        end = g[-1][2]
        nxt = groups[i + 1][0][1] if i + 1 < len(groups) else end + 0.6
        out.append(dict(words=g, start=g[0][1], end=min(nxt, end + 0.6)))
    return out

def draw_caption(cr, t, groups, y=1420, size=78):
    for g in groups:
        if g["start"] - 0.05 <= t < g["end"]:
            pop = back(prog(t, g["start"] - 0.05, 0.18))
            cr.select_font_face(BODY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
            sp = cr.text_extents(" ")[4]
            ws = [cr.text_extents(w[0])[4] for w in g["words"]]
            tw = sum(ws) + sp * (len(ws) - 1)
            scale = min(1.0, 960 / tw);
            cr.save(); cr.translate(W / 2, y); cr.scale(scale * (0.85 + 0.15 * pop), scale * (0.85 + 0.15 * pop))
            rrect(cr, -tw / 2 - 34, -size * 0.95, tw + 68, size * 1.45, 30); cr.set_source_rgba(0.02, 0.03, 0.1, 0.78); cr.fill()
            x = -tw / 2
            for (w, a, b), ww in zip(g["words"], ws):
                active = a <= t < b + 0.05
                col = AMBER if active else WHITE
                cr.set_font_size(size)
                # outline
                cr.move_to(x, size * 0.3); cr.text_path(w); cr.set_source_rgba(0, 0, 0, 0.9); cr.set_line_width(8); cr.stroke()
                cr.move_to(x, size * 0.3); cr.set_source_rgb(*col); cr.show_text(w)
                x += ww + sp
            cr.restore()
            return

# ---------- end card ----------
def end_card(cr, t, nxt):
    cr.new_path()
    a = ease(prog(t, 0, 0.5))
    cx, cy = W / 2, 560
    glow_circle(cr, cx, cy, 330, CYAN, 0.25 * a)
    cr.save(); cr.translate(cx, cy); cr.set_line_width(10)
    for k in range(3):
        cr.save(); cr.rotate(k * math.pi / 3 + t * 0.9); cr.scale(1, 0.36)
        cr.arc(0, 0, 200 * back(prog(t, 0, 0.6)), 0, 6.283); cr.restore(); cr.set_source_rgba(*CYAN, a); cr.stroke()
        ang = t * 2.2 + k * 2.1
        ex, ey = 200 * math.cos(ang), 200 * 0.36 * math.sin(ang)
        cr.save(); cr.rotate(k * math.pi / 3 + t * 0.9); glow_circle(cr, ex, ey, 26, PINK, a); cr.restore()
    glow_circle(cr, 0, 0, 70, AMBER, a); cr.arc(0, 0, 34, 0, 6.283); cr.set_source_rgba(*AMBER, a); cr.fill()
    cr.restore()
    s = back(prog(t, 0.3, 0.6))
    cr.save(); cr.translate(cx, 900); cr.scale(s, s); text(cr, "SCIENXO", 0, 0, 150, WHITE, HEAD, spacing=6); cr.restore()
    text(cr, "Science made amazing", cx, 980, 44, SOFT, alpha=ease(prog(t, 0.6, 0.5)))
    pulse = 1 + 0.05 * math.sin(t * 6)
    for i, (lab, col, y) in enumerate([("FOLLOW", PINK, 1100), ("SHARE", CYAN, 1100)]):
        b = back(prog(t, 0.9 + i * 0.25, 0.5)); x = cx - 200 + 400 * i
        cr.save(); cr.translate(x, y); cr.scale(b * pulse, b * pulse)
        rrect(cr, -170, -55, 340, 110, 55); cr.set_source_rgb(*col); cr.fill()
        text(cr, lab, 0, 22, 60, NAVY, HEAD, spacing=2); cr.restore()
    if nxt:
        text(cr, "NEXT:  " + nxt, cx, 1240, 46, AMBER, alpha=ease(prog(t, 1.6, 0.5)))

# ---------- music ----------
def music(duration, out, seed=1):
    sr = 44100; n = int(sr * duration); t = np.arange(n) / sr
    rng = np.random.default_rng(seed)
    chords = [[220.0, 277.18, 329.63], [196.0, 246.94, 293.66], [174.61, 220.0, 261.63], [196.0, 246.94, 329.63]]
    pad = np.zeros(n); seg = 4.0
    for i in range(int(duration / seg) + 1):
        ch = chords[i % 4]; s = int(i * seg * sr); e = min(n, int((i + 1) * seg * sr + sr))
        if s >= n: break
        tt = t[s:e] - t[s]; env = np.minimum(1, tt / 1.2) * np.minimum(1, (tt[-1] - tt + 1e-9) / 1.0)
        for f in ch:
            pad[s:e] += env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.003 * tt)) / 6
    # gentle pluck arpeggio
    arp = np.zeros(n); step = 0.25
    for j in range(int(duration / step)):
        ch = chords[int(j * step / seg) % 4]; f = ch[j % 3] * 2
        s = int(j * step * sr); L = min(int(sr * 0.6), n - s)
        if L <= 0: break
        tt = np.arange(L) / sr
        arp[s:s + L] += np.exp(-tt * 7) * np.sin(2 * np.pi * f * tt) * 0.18
    mix = pad * 0.5 + arp
    fade = np.minimum(1, t / 1.5) * np.minimum(1, (duration - t) / 2.0)
    mix = mix * fade; mix = mix / (np.abs(mix).max() + 1e-9) * 0.5
    import soundfile as sf; sf.write(out, np.stack([mix, mix], 1).astype(np.float32), sr)

# ---------- render ----------
def render(epdir, scenes, series, nxt, out_mp4, end_scene="end"):
    tl = json.load(open(f"{epdir}/voice.json")); D = tl["duration"]; lines = tl["lines"]
    order = []
    for ln in lines:
        if not order or order[-1][0] != ln["scene"]: order.append([ln["scene"], ln["start"], []])
        order[-1][2].append(ln)
    spans = []
    for i, (name, st, lns) in enumerate(order):
        a = 0 if i == 0 else st - 0.15
        b = D if i + 1 == len(order) else order[i + 1][1] - 0.15
        spans.append((name, a, b, lns))
    groups = caption_groups(lines)
    bg = make_background()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    music(D, f"{epdir}/music.wav")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{epdir}/voice.wav", "-i", f"{epdir}/music.wav",
                           "-filter_complex", "[1:a]aresample=44100,aformat=channel_layouts=stereo,asplit[vo1][vo2];[2:a]volume=0.22[mu];[mu][vo1]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=400[md];[vo2][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", "-shortest", out_mp4], stdin=subprocess.PIPE)
    nf = int(D * FPS)
    for f in range(nf):
        t = f / FPS
        cr.set_source_surface(bg, 0, 0); cr.paint()
        for name, a, b, lns in spans:
            if a <= t < b:
                lt = t - a
                if name == end_scene: end_card(cr, lt, nxt)
                else:
                    rel = [(ln["start"] - a, ln["end"] - a) for ln in lns]
                    cr.save(); scenes[name](cr, lt, rel, b - a); cr.restore()
                # scene fade-in
                fi = prog(lt, 0, 0.25)
                if fi < 1 and a > 0:
                    cr.set_source_rgba(0.02, 0.04, 0.12, 1 - fi); cr.paint()
        header(cr, t, series)
        draw_caption(cr, t, groups)
        surf.flush(); ff.stdin.write(bytes(surf.get_data()))
        if f % 300 == 0: print("frame", f, "/", nf, flush=True)
    ff.stdin.close(); ff.wait()
    return D

def still(epdir, scenes, series, nxt, times, prefix, end_scene="end"):
    """Render selected frames as PNG for checking."""
    tl = json.load(open(f"{epdir}/voice.json")); D = tl["duration"]; lines = tl["lines"]
    order = []
    for ln in lines:
        if not order or order[-1][0] != ln["scene"]: order.append([ln["scene"], ln["start"], []])
        order[-1][2].append(ln)
    spans = []
    for i, (name, st, lns) in enumerate(order):
        a = 0 if i == 0 else st - 0.15
        b = D if i + 1 == len(order) else order[i + 1][1] - 0.15
        spans.append((name, a, b, lns))
    groups = caption_groups(lines); bg = make_background()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    for t in times:
        cr.set_source_surface(bg, 0, 0); cr.paint()
        for name, a, b, lns in spans:
            if a <= t < b:
                lt = t - a
                if name == end_scene: end_card(cr, lt, nxt)
                else:
                    cr.save(); scenes[name](cr, lt, [(ln["start"] - a, ln["end"] - a) for ln in lns], b - a); cr.restore()
        header(cr, t, series); draw_caption(cr, t, groups)
        surf.write_to_png(f"{prefix}_{t:05.1f}.png")
    return spans
