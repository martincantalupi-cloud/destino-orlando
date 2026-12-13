"""Fábrica de reels v0 — Había una vez Orlando.
Uso: python3 reels.py [still|render] [id ...]
Vertical 1080x1920, 30 fps, 15 s. Dato curioso + cierre con la web.
"""
import sys, math, random, subprocess, os, json
import numpy as np, cv2, cairocffi as cairo

W, H, FPS, DUR = 1080, 1920, 30, 15.0
FOTOS = "/home/claude/destino-orlando/web/fotos/commons/"
INDIGO = (0x27/255, 0x20/255, 0x5F/255); CREAM = (1, 0xF8/255, 0xEA/255)
MINT = (0x85/255, 0xE8/255, 0xD7/255); VIOLET = (0x5A/255, 0x43/255, 0xC4/255); GOLD = (0xF2/255, 0xB8/255, 0x4B/255)

REELS = json.load(open(os.path.join(os.path.dirname(__file__), "reels.json")))

def ease(t):  # easeOutCubic, t en [0,1]
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def wrap(ctx, text, size, maxw, font="Poppins", bold=True):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if ctx.text_extents(t.replace("*", ""))[4] > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur); return lines

def draw_text(ctx, text, x, y, size, maxw, color=CREAM, font="Poppins", bold=True, alpha=1.0, lh=1.18, hl=MINT):
    """Texto con *resaltado* (palabras entre asteriscos van en otro color, con caja)."""
    lines = wrap(ctx, text, size, maxw, font, bold)
    on = False
    for i, ln in enumerate(lines):
        cx = x; yy = y + i * size * lh
        toks = ln.split(" ")
        for k, tok in enumerate(toks):
            st = tok.startswith("*"); en = tok.endswith("*") and (len(tok) > 1)
            if st: on = True
            word = tok.replace("*", "")
            adv = ctx.text_extents(word + " ")[4]; wadv = ctx.text_extents(word)[4]
            if on:
                last = en or k == len(toks) - 1
                ctx.set_source_rgba(*hl, 0.95 * alpha)
                ctx.rectangle(cx - 8, yy - size * 0.86, (wadv if last else adv) + 16, size * 1.08); ctx.fill()
                ctx.set_source_rgba(*INDIGO, alpha)
            else:
                ctx.set_source_rgba(*color, alpha)
            ctx.move_to(cx, yy); ctx.show_text(word)
            cx += adv
            if en: on = False
    return y + len(lines) * size * lh

def rounded(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi); ctx.close_path()

def fondo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.10, 0.08, 0.27); g.add_color_stop_rgb(0.55, *INDIGO); g.add_color_stop_rgb(1, 0.20, 0.14, 0.45)
    c.set_source(g); c.paint()
    rg = cairo.RadialGradient(W*0.8, H*0.15, 10, W*0.8, H*0.15, 700); rg.add_color_stop_rgba(0, *VIOLET, 0.35); rg.add_color_stop_rgba(1, *VIOLET, 0)
    c.set_source(rg); c.paint()
    return s

LOGO = cairo.ImageSurface.create_from_png("/home/claude/reels/logo-inv.png")
random.seed(7)
STARS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(1.2, 3.2), random.uniform(0, 6.28), random.uniform(0.6, 1.6)) for _ in range(70)]

def foto_frame(img, t, x0, y0, cw, ch):
    """Ken Burns suave dentro de la tarjeta: devuelve BGRA del tamaño de la tarjeta."""
    z = 1.04 + 0.10 * (t / DUR)
    ih, iw = img.shape[:2]
    sc = max(cw / iw, ch / ih) * z
    dx = -(iw * sc - cw) / 2 - 18 * (t / DUR); dy = -(ih * sc - ch) / 2
    M = np.float32([[sc, 0, dx], [0, sc, dy]])
    return cv2.warpAffine(img, M, (cw, ch), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def render(r, modo, tiempos=None):
    BG = fondo()
    img = cv2.imread(FOTOS + r["foto"]); img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    CX, CY, CW, CH = 60, 300, 960, 640
    frames = tiempos if tiempos else [i / FPS for i in range(int(DUR * FPS))]
    out = None
    if modo == "render":
        tmp = f"/home/claude/reels/out/{r['id']}.tmp.mp4"
        out = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    beats = r["beats"]; T_HOOK, T_BEAT, T_END = 3.0, 3.0, 12.0
    for t in frames:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        c.set_source_surface(BG); c.paint()
        for (sx, sy, sr, ph, sp) in STARS:
            a = 0.25 + 0.55 * (0.5 + 0.5 * math.sin(ph + t * sp * 2))
            c.set_source_rgba(1, 1, 1, a); c.arc(sx, (sy - t * 6) % H, sr, 0, 6.283); c.fill()
        # logo arriba
        c.save(); c.translate((W - LOGO.get_width() * 0.62) / 2, 96); c.scale(0.62, 0.62); c.set_source_surface(LOGO); c.paint(); c.restore()
        fin = ease((t - T_END) / 0.6)
        # tarjeta de foto
        ap = ease(t / 0.5) * (1 - fin)
        if ap > 0.01:
            fr = foto_frame(img, t, CX, CY, CW, CH)
            ps = cairo.ImageSurface.create_for_data(bytearray(np.ascontiguousarray(fr).tobytes()), cairo.FORMAT_ARGB32, CW, CH, CW * 4)
            yoff = 40 * (1 - ease(t / 0.5))
            c.save(); rounded(c, CX, CY + yoff, CW, CH, 36); c.clip(); c.set_source_surface(ps, CX, CY + yoff); c.paint_with_alpha(ap); c.restore()
            c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(22)
            c.set_source_rgba(1, 1, 1, 0.75 * ap); c.move_to(CX + 4, CY + CH + 36 + yoff); c.show_text("Foto: " + r["credito"])
        # gancho
        if t < T_HOOK + 0.35:
            a = ease(t / 0.45) * (1 - ease((t - T_HOOK) / 0.35))
            dy = 30 * (1 - ease(t / 0.45))
            draw_text(c, r["hook"], 80, 1110 + dy, 86, 900, font="Gelasio", bold=True, alpha=a, lh=1.12)
        # datos
        for i, b in enumerate(beats):
            t0 = T_HOOK + i * T_BEAT
            if t0 - 0.05 <= t < t0 + T_BEAT + 0.35 and t < T_END + 0.3:
                a = ease((t - t0) / 0.4) * (1 - ease((t - (t0 + T_BEAT)) / 0.35))
                dx = 60 * (1 - ease((t - t0) / 0.4))
                c.set_source_rgba(*MINT, a); c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
                c.move_to(80 + dx, 1100); c.show_text(f"{i+1} / {len(beats)}")
                draw_text(c, b, 80 + dx, 1200, 70, 920, alpha=a, lh=1.22)
        # cierre
        if fin > 0:
            yy = 760 - 50 * (1 - fin)
            yy = draw_text(c, r.get("cierre", "Guárdenlo para su viaje."), 80, yy, 84, 920, font="Gelasio", alpha=fin, lh=1.12)
            yy = draw_text(c, r.get("cta", "Más trucos y la calculadora del viaje, gratis en:"), 80, yy + 70, 46, 920, bold=False, alpha=fin)
            c.set_source_rgba(*MINT, fin); rounded(c, 80, yy + 10, 860, 110, 55); c.fill()
            c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(50)
            tw = c.text_extents("habiaunavezorlando.com")[4]
            c.set_source_rgba(*INDIGO, fin); c.move_to(80 + (860 - tw) / 2, yy + 83); c.show_text("habiaunavezorlando.com")
            yy += 190
            c.set_source_rgba(*GOLD, fin); c.select_font_face("Gelasio", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(44)
            c.move_to(80, yy + 40); c.show_text("Que sea como lo soñaron.")
        # barra de avance
        c.set_source_rgba(1, 1, 1, 0.18); c.rectangle(0, H - 10, W, 10); c.fill()
        c.set_source_rgba(*MINT, 0.9); c.rectangle(0, H - 10, W * t / DUR, 10); c.fill()
        s.flush()
        buf = np.ndarray((H, W, 4), np.uint8, s.get_data())
        if modo == "render":
            out.stdin.write(buf.tobytes())
        else:
            cv2.imwrite(f"/home/claude/reels/stills/{r['id']}-{t:04.1f}.jpg", cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
    if out:
        out.stdin.close(); rc = out.wait()
        if rc == 0: os.replace(f"/home/claude/reels/out/{r['id']}.tmp.mp4", f"/home/claude/reels/out/{r['id']}-mudo.mp4")

if __name__ == "__main__":
    modo = sys.argv[1]; ids = sys.argv[2:] or [r["id"] for r in REELS]
    os.makedirs("/home/claude/reels/out", exist_ok=True); os.makedirs("/home/claude/reels/stills", exist_ok=True)
    for r in REELS:
        if r["id"] in ids:
            render(r, modo, [1.6, 4.4, 10.4, 14.0] if modo == "still" else None); print("listo", r["id"])
