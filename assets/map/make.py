#!/usr/bin/env python3
"""Draws Alpine's GitHub pictures: the map header, the climb (how each game runs) and the trail signs.
usage: python3 make.py <folder with overpass-latin-*.woff2> <out folder>    needs: numpy scipy contourpy fonttools brotli
Change GAMES when a game's speed or status changes, then run it again. Text is drawn as outlines (Overpass, SIL OFL)."""
import sys, math, heapq, numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import splprep, splev
import contourpy
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FD, OUT = sys.argv[1], sys.argv[2]
# name (one or two lines), short name, speed, height on the climb (0 to 1), Great or not. Lowest first
GAMES = [(("Zelda: Ocarina", "of Time"), "Ocarina of Time", "25 to 40 fps", .10, 0),
         (("Mario Kart", "World"), "Mario Kart World", "34 to 51 fps", .24, 0),
         (("Splatoon", "Raiders"), "Splatoon Raiders", "30 to 53 fps", .36, 0),
         (("Donkey Kong", "Bananza"), "Donkey Kong Bananza", "30 to 58 fps", .47, 0),
         (("Orbitals",), "Orbitals", "25 to 30 fps", .57, 0),
         (("Star Fox",), "Star Fox", "55 to 60 fps", .76, 1),
         (("Fire Emblem:", "Fortune\u2019s Weave"), "Fortune\u2019s Weave", "30 fps", .88, 1),
         (("Pok\u00e9mon", "Pokopia"), "Pok\u00e9mon Pokopia", "60 fps", 1.0, 1)]
SNOW = .665
YEL, INK, BLUE = "#FFD100", "#16150F", "#1F6FD0"
PAL = {"light": dict(bands=["#DCE8CF", "#D3E2C4", "#DEE5C6", "#E9EAD0", "#F1EFDF", "#F8F7F0", "#FFFFFF"], line="#A8713F", lo=.42, hi=.85, text="#1C2A20", soft="#4E6152", frame="#1C2A20",
                     bg="#F3F6EE", far="#D5E0CE", rock="#7E9A7C", rockl="#5F7F60", snow="#FFFFFF", snowl="#93A6B5", route="#C8321F", case="#FFFFFF"),
       "dark": dict(bands=["#0C1D16", "#10271D", "#163226", "#1E3F31", "#2C5241", "#4A6F60", "#A9C2B8"], line="#8FBFA2", lo=.20, hi=.46, text="#F1F5EC", soft="#A9BFAF", frame="#6E8F7C",
                    bg="#0C1D16", far="#132E23", rock="#24513E", rockl="#3F7A60", snow="#E9F1F0", snowl="#7F9BA6", route="#FF6A4D", case="#0C1D16")}
_f = {}
def font(w, it=0):
    k = (w, it)
    if k not in _f:
        t = TTFont(f"{FD}/overpass-latin-{w}-{'italic' if it else 'normal'}.woff2"); _f[k] = (t, t.getGlyphSet(), t.getBestCmap(), t["head"].unitsPerEm)
    return _f[k]
def width(s, size, w=700, it=0, tr=0):
    t, gs, cm, u = font(w, it); return sum(gs[cm[ord(c)]].width for c in s) * size / u + tr * (len(s) - 1)
def text(s, x, y, size, fill, w=700, it=0, tr=0, anchor="start", halo=None, hw=6):
    t, gs, cm, u = font(w, it); k = size / u; tw = width(s, size, w, it, tr)
    x -= tw if anchor == "end" else tw / 2 if anchor == "middle" else 0
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in s:
        g = gs[cm[ord(c)]]; g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); x += g.width * k + tr
    h = f' stroke="{halo}" stroke-width="{hw}" stroke-linejoin="round" paint-order="stroke"' if halo else ""
    return f'<path d="{pen.getCommands()}" fill="{fill}"{h}/>'
def pts(a, close=False): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in a) + ("Z" if close else "")
def svg(w, h, label, body, css=""):
    st = f"<style>{css}</style>" if css else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">{st}{body}</svg>\n'

# ---- the header: a made-up mountain drawn as a map, with the way up found over its own slopes
def terrain(W, H, peak, step=6):
    rng = np.random.default_rng(7); gx, gy = np.meshgrid(np.arange(-step, W + 2 * step, step), np.arange(-step, H + 2 * step, step))
    def noise(s): n = gaussian_filter(rng.standard_normal((400, 400)), s, mode="wrap"); n /= n.std(); return n[:gx.shape[0], :gx.shape[1]]
    px, py = peak; dx, dy = (gx - px), (gy - py); r = np.hypot(dx / 1.25, dy); a = np.arctan2(dy, dx)
    w = np.clip(r / 120, 0, 1); z = 1.05 * np.exp(-(r / 215) ** 1.05) * (1 + w * (.17 * np.cos(3 * a + .6 + r / 160) + .10 * np.cos(5 * a - 1.1 - r / 210)))
    z += .40 * np.exp(-(np.hypot((gx - px + 330) / 1.5, gy - py - 60) / 110) ** 1.6) + .34 * np.exp(-(np.hypot((gx - px - 250), (gy - py + 90) / 1.2) / 100) ** 1.6)
    z += .055 * noise(9) + .022 * noise(4) + .030 * noise(2.6) * np.exp(-r / 260)
    return gx, gy, gaussian_filter(z, 1.1)
def trail(gx, gy, z, a, b):
    s = 2; Z = z[::s, ::s]; X = gx[::s, ::s]; Y = gy[::s, ::s]; n, m = Z.shape
    near = lambda p: np.unravel_index(np.argmin((X - p[0]) ** 2 + (Y - p[1]) ** 2), Z.shape); A, B = near(a), near(b)
    D = {A: 0}; P = {}; q = [(0, A)]; mv = [(i, j) for i in range(-2, 3) for j in range(-2, 3) if (i or j) and math.gcd(i, j) == 1]
    while q:
        d, c = heapq.heappop(q)
        if c == B: break
        if d > D[c]: continue
        for i, j in mv:
            e = (c[0] + i, c[1] + j)
            if 0 <= e[0] < n and 0 <= e[1] < m:
                L = math.hypot(i, j); sl = abs(Z[e] - Z[c]) / L; nd = d + L * (1 + (sl / .017) ** 2.6)
                if nd < D.get(e, 1e9): D[e] = nd; P[e] = c; heapq.heappush(q, (nd, e))
    p = [B]
    while p[-1] != A: p.append(P[p[-1]])
    p = np.array([(X[c], Y[c]) for c in p[::-1]], float); tck, _ = splprep(p.T, s=len(p) * 9); return np.array(splev(np.linspace(0, 1, 170), tck)).T
def blaze(x, y, w, h):   # the mark of an alpine route: white, blue, white
    return f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="{x+1}" y="{y+h/3:.1f}" width="{w-2}" height="{h/3:.1f}" fill="{BLUE}"/></g>'
def compass(cx, cy, R, p):   # a map's compass: a ring of degrees, the four letters, a needle that settles on north
    f = lambda a, q: (cx + q * math.sin(math.radians(a)), cy - q * math.cos(math.radians(a))); tk = {1: "", 2: "", 3: ""}
    for a in range(0, 360, 10):
        k = 3 if a % 90 == 0 else 2 if a % 30 == 0 else 1; (x, y), (u, v) = f(a, R - 3), f(a, R - (.17, .13, .08)[3 - k] * R); tk[k] += f"M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}"
    o = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{p["bg"]}" stroke="{p["text"]}" stroke-width="3"/>'] + [f'<path d="{tk[k]}" stroke="{p["text"]}" stroke-width="{(1.5, 2.5, 4)[k-1]}"/>' for k in tk]
    fs = R * .30
    for a, c in ((0, "N"), (90, "E"), (180, "S"), (270, "W")): x, y = f(a, R * .655); o.append(text(c, x, y + fs * .36, fs, p["route"] if c == "N" else p["text"], 800, anchor="middle"))
    L, w = R * .50, R * .12
    o.append(f'<g class="n" style="transform-origin:{cx}px {cy}px"><path d="M{cx} {cy-L:.1f}L{cx+w:.1f} {cy}H{cx-w:.1f}Z" fill="{p["route"]}"/><path d="M{cx} {cy+L:.1f}L{cx+w:.1f} {cy}H{cx-w:.1f}Z" fill="{p["text"]}"/><circle cx="{cx}" cy="{cy}" r="{R*.05:.1f}" fill="{YEL}" stroke="{INK}" stroke-width="1.5"/></g>')
    return "".join(o)
def header(mode, small):
    p = PAL[mode]; W, H = (720, 560) if small else (1280, 440); peak = (500, 165) if small else (930, 175)
    gx, gy, z = terrain(W, H, peak); cg = contourpy.contour_generator(gx, gy, z, fill_type="OuterCode"); o = [f'<clipPath id="m"><rect x="14" y="14" width="{W-28}" height="{H-28}"/></clipPath><g clip-path="url(#m)"><rect width="{W}" height="{H}" fill="{p["bands"][0]}"/>']
    top = z.max(); ed = [.10, .24, .40, .56, .72, .86]
    for i, e in enumerate(ed):
        ps, cs = cg.filled(e * top, 99); d = ""
        for q, c in zip(ps, cs):
            for k in range(len(q)):
                d += ("M" if c[k] == 1 else "L") + f"{q[k][0]:.0f} {q[k][1]:.0f}" if c[k] != 79 else "Z"
        o.append(f'<path d="{d}" fill="{p["bands"][i+1]}"/>')
    lv = np.arange(-.2, top, top / 30); thin = heavy = ""
    for i, v in enumerate(lv):
        for l in cg.lines(v):
            l = l[0] if isinstance(l, tuple) else l
            if len(l) < 9: continue
            d = pts(l)
            if i % 5 == 0: heavy += d
            else: thin += d
    o.append(f'<path d="{thin}" fill="none" stroke="{p["line"]}" stroke-width="1" opacity="{p["lo"]}"/><path d="{heavy}" fill="none" stroke="{p["line"]}" stroke-width="2" opacity="{p["hi"]}"/>')
    i = np.unravel_index(np.argmax(np.where(np.hypot(gx - peak[0], gy - peak[1]) < 80, z, -9)), z.shape); s = (gx[i], gy[i])
    t = trail(gx, gy, z, (W - 60, H - 20) if small else (W - 330, H + 4), s); L = np.hypot(*np.diff(t, axis=0).T).sum(); d = pts(t)
    o.append(f'<path d="{d}" fill="none" stroke="{p["case"]}" stroke-width="9" stroke-linejoin="round"/><path class="r" d="{d}" fill="none" stroke="{p["route"]}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'<path d="M{s[0]:.0f} {s[1]-15:.0f}l14 25h-28z" fill="{INK}" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')
    if small:
        x, y, f = 44, 392, 176; o.append(text("Alpine", x - 6, y, f, p["text"], 900, tr=-5, halo=p["bands"][0], hw=16)); o.append(text("Your own games, running", x, y + 82, 34, p["text"], 700, halo=p["bands"][0], hw=10)); o.append(text("natively on Android", x, y + 122, 34, p["text"], 700, halo=p["bands"][0], hw=10))
    else:
        x, y, f = 52, 300, 208; o.append(text("Alpine", x - 9, y, f, p["text"], 900, tr=-7, halo=p["bands"][0], hw=18)); o.append(text("Your own games, running natively on Android", x, y + 92, 32, p["text"], 700, halo=p["bands"][0], hw=10))
    o.append("</g>" + (compass(116, 116, 72, p) if small else blaze(x, 44, 46, 66) + compass(1150, 304, 88, p)))
    o.append(f'<rect x="5" y="5" width="{W-10}" height="{H-10}" fill="none" stroke="{p["frame"]}" stroke-width="2"/><rect x="14" y="14" width="{W-28}" height="{H-28}" fill="none" stroke="{p["frame"]}" stroke-width="1"/>')
    tk = "".join(f"M{q} 5v9M{q} {H-14}v9" for q in range(14 + 124, W - 20, 124)) + "".join(f"M5 {q}h9M{W-14} {q}h9" for q in range(14 + 103, H - 20, 103)); o.append(f'<path d="{tk}" stroke="{p["frame"]}" stroke-width="2"/>')
    css = f"@media (prefers-reduced-motion:no-preference){{.r{{stroke-dasharray:{L+20:.0f};animation:w 3.2s ease-in-out .3s 1 backwards}}@keyframes w{{from{{stroke-dashoffset:{L+20:.0f}}}to{{stroke-dashoffset:0}}}}.n{{animation:c 3.6s ease-in-out .2s 1 backwards}}@keyframes c{{0%{{transform:rotate(-95deg)}}28%{{transform:rotate(42deg)}}50%{{transform:rotate(-19deg)}}70%{{transform:rotate(9deg)}}86%{{transform:rotate(-3deg)}}100%{{transform:rotate(0)}}}}}}"
    return svg(W, H, "Alpine: your own games, running natively on Android", "".join(o), css)

# ---- the climb
def alt(): return "How each game runs, from the slowest up: " + ", ".join(f"{' '.join(g[0])} {g[2]}" for g in GAMES)
def ridge(xs, ys, x0, x1, seed, rough):
    rng = np.random.default_rng(seed); X = np.arange(x0, x1 + 22, 7.); Y = np.interp(X, xs, ys); n = np.zeros_like(X)
    for s, a in ((9, 1.), (4, .55), (1.3, .3)): v = gaussian_filter(rng.standard_normal(len(X)), s); n += a * v / v.std()
    d = np.min(np.abs(X[:, None] - np.array(xs)[None]), axis=1); return X, Y + n * rough * np.clip(d / 45, 0, 1)
def climb(mode):
    p = PAL[mode]; W, H = 1280, 640; x0, dx = 100, 154; yb, yt = 560, 205; y = lambda a: yb - 60 - a * (yb - 60 - yt)
    gx = [x0 + i * dx for i in range(8)]; gy = [y(g[3]) for g in GAMES]; X, Y = ridge([-40] + gx + [W + 60], [y(-.05)] + gy + [y(.80)], 0, W, 5, 9)
    FX, FY = ridge([-40, 260, 420, 640, 820, 1010, W], [430, 330, 395, 270, 335, 180, 300], 0, W, 11, 13); ys = y(SNOW)
    o = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/><path d="{pts(list(zip(FX, FY)))}L{W} {H}L0 {H}Z" fill="{p["far"]}"/>']
    body = pts(list(zip(X, Y))) + f"L{W} {H}L0 {H}Z"
    q = np.arange(W + 20, 772, -6.); rs = np.random.default_rng(4); n = gaussian_filter(rs.standard_normal(len(q)), 2.4); m = gaussian_filter(rs.standard_normal(len(q)), 9)
    sl = ys + 14 + 13 * n / n.std() + 12 * m / m.std(); f = np.clip((q - 772) / 80, 0, 1); sl = f * sl + (1 - f) * np.interp(q, X, Y); jag = "".join(f"L{a:.0f} {b:.0f}" for a, b in zip(q, sl))   # the snow's lower edge
    o.append(f'<clipPath id="b"><path d="{body}"/></clipPath><path d="{body}" fill="{p["rock"]}"/><g clip-path="url(#b)"><path d="M772 0H{W+20}V{ys:.0f}{jag}Z" fill="{p["snow"]}"/>')
    for k in range(1, 9): o.append(f'<path d="{pts([(a, b + k * 34 + 7 * math.sin(a / 90 + k)) for a, b in zip(X[::3], gaussian_filter(Y, 2 + k * 1.6)[::3])])}" fill="none" stroke="{p["rockl"]}" stroke-width="1.5" opacity=".55"/>')
    o.append("</g>")
    d = pts(list(zip(X, Y))); L = 2200
    o.append(f'<path d="{d}" fill="none" stroke="{p["case"]}" stroke-width="10" stroke-linejoin="round"/><path class="r" d="{d}" fill="none" stroke="{p["route"]}" stroke-width="5" stroke-linejoin="round"/>')
    for i, g in enumerate(GAMES):
        a, b = gx[i], gy[i]; n = len(g[0]); base = b - 60
        o.append(f'<path d="M{a} {b-12:.0f}V{b-44:.0f}" stroke="{p["text"]}" stroke-width="2"/>')
        o.append(f'<circle cx="{a}" cy="{b:.0f}" r="10" fill="{YEL}" stroke="{INK}" stroke-width="3"/>')
        o.append(text(g[2], a, base, 20, p["text"], 600, anchor="middle", halo=p["bg"], hw=7))
        for k, l in enumerate(g[0]): o.append(text(l, a, base - 27 - 25 * (n - 1 - k), 22, p["text"], 800, anchor="middle", halo=p["bg"], hw=7))
    o.append(text("How each game runs", 40, 66, 38, p["text"], 900)); o.append(text("The higher up, the closer to full speed.", 40, 102, 22, p["soft"], 600))
    tc = "#fff" if mode == "light" else p["text"]
    o.append(text("Above the snow line is at or close to full speed. Below it runs well, with some slower spots.", 40, H - 41, 22, tc, 700))
    css = f"@media (prefers-reduced-motion:no-preference){{.r{{stroke-dasharray:{L};animation:w 3.2s ease-in-out .3s 1 backwards}}@keyframes w{{from{{stroke-dashoffset:{L}}}to{{stroke-dashoffset:0}}}}}}"
    return svg(W, H, alt(), "".join(o), css)
def climb_small(mode):
    p = PAL[mode]; W, H = 720, 1190; rows = GAMES[::-1]; y0, dy = 236, 118; o = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
    P = [((92 if i % 2 else 176), y0 + i * dy) for i in range(8)]; ys = (P[2][1] + P[3][1]) / 2
    # the slope the way goes up: rock below the snow line, snow above
    rng = np.random.default_rng(3); E = [(232 + 26 * math.sin(k * .9) + rng.uniform(-10, 10), 176 + k * 30) for k in range(36)]
    body = "M0 " + f"{E[0][1]:.0f}" + "L120 150" + "L" + "L".join(f"{a:.0f} {b:.0f}" for a, b in E) + f"L{E[-1][0]:.0f} {H}L0 {H}Z"
    q = np.arange(300, -20, -6.); n = gaussian_filter(np.random.default_rng(8).standard_normal(len(q)), 2.6); jag = "".join(f"L{a:.0f} {b:.0f}" for a, b in zip(q, ys + 11 * n / n.std()))
    o.append(f'<clipPath id="b"><path d="{body}"/></clipPath><path d="{body}" fill="{p["rock"]}"/><path clip-path="url(#b)" d="M0 0H300V{ys:.0f}{jag}Z" fill="{p["snow"]}"/>')
    way = [(60, H)] + P[::-1]; d = f"M{way[0][0]} {way[0][1]}"
    for (a, b), (c, e) in zip(way, way[1:]): m = (b + e) / 2; d += f"C{a} {m:.0f} {c} {m:.0f} {c} {e}"
    o.append(f'<path d="{d}" fill="none" stroke="{p["case"]}" stroke-width="13"/><path class="r" d="{d}" fill="none" stroke="{p["route"]}" stroke-width="7"/>')
    for (a, b), g in zip(P, rows):
        o.append(f'<circle cx="{a}" cy="{b}" r="14" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'); o.append(text(g[1], 290, b + 2, 36, p["text"], 800)); o.append(text(g[2], 290, b + 40, 29, p["soft"], 600))
    o.append(text("How each game runs", 34, 66, 46, p["text"], 900)); o.append(text("The higher up, the closer to full speed.", 34, 108, 29, p["soft"], 600))
    o.append(f'<path d="M290 {ys+4:.0f}H{W-34}" stroke="{p["frame"]}" stroke-width="2" stroke-dasharray="8 7"/>')
    o.append(text("Great", W - 34, ys - 10, 26, p["soft"], 700, 1, anchor="end") + text("Good", W - 34, ys + 34, 26, p["soft"], 700, 1, anchor="end"))
    css = "@media (prefers-reduced-motion:no-preference){.r{stroke-dasharray:1500;animation:w 3.2s ease-in-out .3s 1 backwards}@keyframes w{from{stroke-dashoffset:1500}to{stroke-dashoffset:0}}}"
    return svg(W, H, alt(), "".join(o), css)

# ---- the signs: the yellow plates on Swiss hiking trails
def sign(label, mark=False):
    h, f = 64, 27; x = 58 if mark else 24; w = round(x + width(label, f, 800) + 52); b = f'<path d="M3 3H{w-31}L{w-4} {h/2}L{w-31} {h-3}H3Z" fill="{YEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return svg(w, h, label, b + (blaze(20, 17, 22, 30) if mark else "") + text(label, x, 42, f, INK, 800))
for m in PAL:
    for n, fn in (("header", lambda: header(m, 0)), ("header-small", lambda: header(m, 1)), ("climb", lambda: climb(m)), ("climb-small", lambda: climb_small(m))): open(f"{OUT}/{n}-{m}.svg", "w").write(fn())
for n, l, k in (("download", "Download", 1), ("start", "Getting started", 0), ("report", "Report a problem", 0), ("kofi", "Ko-fi", 0)): open(f"{OUT}/sign-{n}.svg", "w").write(sign(l, k))
