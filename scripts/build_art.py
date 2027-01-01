"""Builds the profile illustrations: python scripts/build_art.py <path to variable Rubik.ttf> (needs fonttools)
Everything is plain SVG + CSS, text is converted to outlines, so GitHub renders it as is."""
import sys, math, random, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
FONT = sys.argv[1]
_fonts = {}

def font(w):
    if w not in _fonts:
        f = TTFont(FONT)
        if "fvar" in f:
            from fontTools.varLib.instancer import instantiateVariableFont
            f = instantiateVariableFont(f, {"wght": w})
        _fonts[w] = (f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
    return _fonts[w]

def text(s, x, y, size, w=500, fill="#fff", anchor="start", track=0, m=None):
    """m: optional (a,b,c,d) matrix to lay the text on an isometric face."""
    f, gs, cm, upm = font(w); k = size / upm
    adv = [gs[cm[ord(c)]].width * k + track for c in s]
    ox = {"start": 0, "middle": -sum(adv) / 2, "end": -sum(adv)}[anchor]
    a, b, c, d = m or (1, 0, 0, 1)
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for ch, ad in zip(s, adv):
        gs[cm[ord(ch)]].draw(TransformPen(pen, (a*k, b*k, -c*k, -d*k, x + a*ox, y + b*ox)))
        ox += ad
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'

def shade(h, f):
    r = [int(h[i:i+2], 16) for i in (1, 3, 5)]
    r = [min(255, max(0, round(v*f if f <= 1 else v + (255-v)*(f-1)))) for v in r]
    return "#%02x%02x%02x" % tuple(r)

T = {
 "dark": dict(bg="#17181b", bg2="#202226", ink="#f6f4f0", mute="#a9a7a3", tile="#34373d", tile2="#2b2e33",
              obj="#dcd8d0", obj2="#6d7179", dark="#101114", sun="#ff4d12", brick=["#e6bd8d", "#dcb07e", "#edc99d"]),
 "light": dict(bg="#ebe8e2", bg2="#dfdbd3", ink="#1b1c1f", mute="#5d5b57", tile="#d3cec5", tile2="#c8c2b8",
              obj="#fbfaf7", obj2="#8d8f95", dark="#26282c", sun="#ff6a33", brick=["#e9b982", "#dfab72", "#f0c794"]),
}
OR, TEAL, BLUE, GLOW = "#ff4d12", "#1fb8ad", "#2a5bd0", "#ffb45e"
n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")

class Iso:
    def __init__(s, ox, oy, a): s.ox, s.oy, s.a = ox, oy, a
    def p(s, x, y, z): return s.ox + (x-y)*s.a, s.oy + (x+y)*s.a/2 - z*s.a
    def poly(s, pts, fill, extra=""):
        d = "M" + "L".join(n(u)+" "+n(v) for u, v in (s.p(*q) for q in pts)) + "Z"
        return f'<path d="{d}" fill="{fill}" {extra}/>'
    def top(s, x, y, z, w, d, c, e=""): return s.poly([(x,y,z),(x+w,y,z),(x+w,y+d,z),(x,y+d,z)], c, e)
    def left(s, x, y, z, w, h, c, e=""): return s.poly([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)], c, e)   # plane y, faces viewer's left
    def right(s, x, y, z, d, h, c, e=""): return s.poly([(x,y,z),(x,y+d,z),(x,y+d,z+h),(x,y,z+h)], c, e)  # plane x
    def box(s, x, y, z, w, d, h, c):
        return (s.left(x, y+d, z, w, h, shade(c, .8)) + s.right(x+w, y, z, d, h, shade(c, .58))
                + s.top(x, y, z+h, w, d, shade(c, 1.12)))
    def mv(s, x, y, z=0): return f"translate({n((x-y)*s.a)}px,{n((x+y)*s.a/2 - z*s.a)}px)"

def svg(name, W, H, css, body, t, label):
    OUT.mkdir(exist_ok=True)
    src = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">'
           f'<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
           f'<clipPath id="r"><rect width="{W}" height="{H}" rx="20"/></clipPath><g clip-path="url(#r)">{body}</g></svg>')
    (OUT / name).write_text(src, encoding="utf-8")

# ---------- hero: Registan out of cubes ----------
def registan():
    V, L = {}, 26
    rnd = random.Random(4)
    def put(x, y, z, c): V[(x, y, z)] = c
    brick = lambda: "b%d" % rnd.choice([0, 0, 0, 1, 1, 2])
    for x in range(0, L+1):                       # wings
        for y in range(0, 6):
            for z in range(0, 9):
                c = brick()
                if y == 5:
                    u = x if x < 8 else L - x
                    if z == 8: c = "teal" if x % 2 else "blue"
                    elif u in (1, 2, 4, 5) and z in (0, 1, 2, 4, 5, 6): c = "dark" if z < 3 else "glow"
                    elif z == 3 and u < 7: c = "blue"
                put(x, y, z, c)
    for x in range(8, 19):                        # portal
        for y in range(1, 8):
            for z in range(0, 18):
                u = abs(x - 13)
                half = 3 if z < 9 else {9: 3, 10: 2, 11: 2, 12: 1, 13: 0}.get(z, -1)
                if u <= half and y > 4: V.pop((x, y, z), None); continue
                c = brick()
                if y == 4 and u <= half: c = "glow" if z < 6 else ("orange" if z < 10 else "teal")
                elif y == 7:
                    if u == 5: c = "blue" if z % 2 else "teal"
                    elif z in (17, 15): c = "blue" if (x + z) % 2 else "teal"
                    elif z > 9 and u > half + 1 and u < 5: c = ["teal", "blue", "orange"][(u + z) % 3]
                    elif u == half + 1: c = "white"
                put(x, y, z, c)
    for cx in (4, 22):                            # domes
        for z in range(9, 12):
            for x in range(-4, 5):
                for y in range(-4, 5):
                    if x*x + y*y <= 7.5: put(cx+x, 2+y, z, "blue" if z == 10 else brick())
        for z in range(0, 7):
            r = [3.3, 3.5, 3.4, 3.0, 2.3, 1.5, .5][z]
            for x in range(-4, 5):
                for y in range(-4, 5):
                    if x*x + y*y <= r*r: put(cx+x, 2+y, 12+z, "teal2" if z == 0 else "teal")
    for cx in (-4, 29):                           # minarets
        for z in range(0, 22):
            for x in range(3):
                for y in range(3):
                    c = brick()
                    if (x + y*2 + z) % 4 == 0: c = "blue"
                    if z % 7 == 6: c = "teal"
                    put(cx+x, 4+y, z, c)
        for z in (22, 23):
            for x in range(-1, 4):
                for y in range(-1, 4): put(cx+x, 4+y, z, "teal" if z == 23 else "white")
    return V

def hero(mode):
    t = T[mode]; W, H = 1200, 520
    pal = {"b0": t["brick"][0], "b1": t["brick"][1], "b2": t["brick"][2], "teal": TEAL, "teal2": "#27c9bd", "blue": BLUE,
           "orange": OR, "glow": GLOW, "dark": "#4a2f22", "white": "#fff3e0"}
    css = ""
    for k, c in pal.items():
        for s, f in (("t", 1.14), ("l", .96 if k in ("glow", "orange") else .88), ("r", .6)):
            cc = shade(c, f); css += f".{k}{s}{{fill:{cc};stroke:{cc};stroke-width:.5}}"
    css += ("@keyframes in{from{transform:translateY(-70px);opacity:0}}.y{animation:in .6s cubic-bezier(.2,.9,.3,1) backwards}"
            "@keyframes sun{from{transform:translateY(150px)}}.sun{animation:sun 2.4s cubic-bezier(.2,.8,.2,1) backwards}"
            "@keyframes up{0%,55%,100%{transform:none}25%,35%{transform:translateY(-26px)}}.u{animation:up 7s ease-in-out infinite}"
            "@keyframes gl{50%{opacity:.35}}.g{animation:gl 4s ease-in-out infinite}"
            "@keyframes ln{0%{opacity:0;transform:translateY(16px)}4%,30%{opacity:1;transform:none}34%,100%{opacity:0;transform:translateY(-16px)}}"
            ".n{opacity:0;animation:ln 12s infinite}.n0{opacity:1}@media(prefers-reduced-motion:reduce){.n{opacity:0}.n0{opacity:1}}")
    b = f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/><circle class="sun" cx="846" cy="222" r="176" fill="{t["sun"]}"/>'
    # ground slabs
    g = Iso(846, 90, 33); rnd = random.Random(11); tiles = []
    for x in range(-14, 24):
        for y in range(-14, 28):
            u, v = g.p(x, y, 0)
            if x >= 3 and y >= 3 and -60 < u < W+60 and v < H+60: tiles.append((x+y, x, y, u, v))
    bx = Iso(806, 240, 9.4)
    for _, x, y, u, v in sorted(tiles):
        near = 520 < u < 1160 and v < 470
        lift = (not near) and v > 300 and rnd.random() < .26
        c = t["tile"] if (x + y) % 2 else t["tile2"]
        if lift and rnd.random() < .45: c = rnd.choice([OR, OR, TEAL])
        s = g.box(x+.04, y+.04, -1, .92, .92, .9, c)
        b += f'<g class="u" style="animation-delay:{-rnd.random()*7:.1f}s">{s}</g>' if lift else s
    V = registan(); a = bx.a
    for z in range(0, max(k[2] for k in V)+1):
        rows = {}
        for (x, y, zz), c in V.items():
            if zz != z: continue
            for f, nb in (("t", (x, y, z+1)), ("l", (x, y+1, z)), ("r", (x+1, y, z))):
                if nb in V: continue
                # hidden by any cube on the view ray
                if any((nb[0]+i, nb[1]+i, nb[2]+i) in V for i in range(0, 30)) and all(
                   any((nb[0]+i+q[0], nb[1]+i+q[1], nb[2]+i+q[2]) in V for i in range(0, 30)) for q in ((0,0,0),(1,0,0),(0,1,0),(0,0,1))): continue
                X, Y = bx.p(x, y, z)
                h = a/2
                d = {"t": f"M{n(X)} {n(Y-a)}l{n(a)} {n(h)}l{n(-a)} {n(h)}l{n(-a)} {n(-h)}z",
                     "l": f"M{n(X-a)} {n(Y-h)}l{n(a)} {n(h)}v{n(a)}l{n(-a)} {n(-h)}z",
                     "r": f"M{n(X+a)} {n(Y-h)}l{n(-a)} {n(h)}v{n(a)}l{n(a)} {n(-h)}z"}[f]
                rows.setdefault(x+y, {}).setdefault(c+f, []).append(d)
        b += f'<g class="y" style="animation-delay:{.3+z*.07:.2f}s">'
        for s in sorted(rows):
            for cl, ds in rows[s].items():
                b += f'<path class="{cl}{" g" if cl == "glowl" and s % 3 == 0 else ""}" d="{"".join(ds)}"/>'
        b += "</g>"
    b += text("Ozodjon", 56, 146, 96, 800, t["ink"], track=-2) + text("Yuldashev", 56, 238, 96, 800, t["ink"], track=-2)
    for i, s in enumerate(["AI / Software Engineer", "LLM APIs, RAG, assistants", "From schema to deployment"]):
        b += f'<g class="n n{i}" style="animation-delay:{i*4-.5:.1f}s">{text(s, 60, 296, 33, 500, t["ink"])}</g>'
    svg(f"hero-{mode}.svg", W, H, css, b, t, "Ozodjon Yuldashev, AI / Software Engineer from Samarkand. Registan built from cubes")

# ---------- project scenes ----------
SW, SH = 640, 360
def ground(s, t, x0, y0, w, d):
    return s.box(x0, y0, -.5, w, d, .5, t["tile"])
LM = (1, .5, 0, 1)    # text on a left-facing wall

def medqueue(mode):
    t = T[mode]; s = Iso(390, 158, 19)
    step = 3
    kf = "".join(f"{i*25}%,{i*25+17}%{{transform:{s.mv(0, -step*i)}}}" for i in range(4)) + f"100%{{transform:{s.mv(0, -step*4)}}}"
    css = (f"@keyframes w{{{kf}}}.w{{animation:w 12s ease-in-out infinite}}"
           "@keyframes k{0%,24.9%{opacity:1}25%,100%{opacity:0}}.k{opacity:0;animation:k 12s infinite}.k0{opacity:1}")
    b = f'<rect width="{SW}" height="{SH}" fill="{t["bg"]}"/>' + ground(s, t, -3, -1, 11, 40)
    b += s.top(1.1, 4, 0, 2.8, 40, t["tile2"])
    b += s.box(-2, 0, 0, 9, 3, 6, t["obj"])                         # clinic
    b += s.left(1.1, 3, 0, 2.8, 3.6, t["dark"])                     # doorway
    b += s.left(4.5, 3, 1.6, 1.8, 1.8, GLOW)
    px, _ = s.p(3.9, 3, 0)
    pw = ""
    for i in range(0, 13):
        y = 3.2 + i*step - step*0
        c = OR if i % 4 == 2 else t["obj2"] if i % 2 else t["obj"]
        pw = pw + f'<g>{s.box(1.9, y, 0, 1.2, .8, 1.7, c)}{s.box(2.1, y+.05, 1.8, .8, .7, .8, shade(c, 1.15))}</g>'
    b += f'<clipPath id="d"><rect x="-200" y="-100" width="{n(px+200)}" height="700"/></clipPath><g clip-path="url(#d)"><g class="w">{pw}</g></g>'
    # board above the door
    b += s.left(-1.4, 3, 4.1, 7.8, 1.5, t["dark"])
    X, Y = s.p(2.5, 3, 4.42)
    for i in range(4):
        b += f'<g class="k k{i}" style="animation-delay:{i*3+.0:.1f}s">{text(f"A-0{14+i}", X, Y, 23, 700, GLOW, "middle", 1, LM)}</g>'
    svg(f"medqueue-{mode}.svg", SW, SH, css, b, t, "Patients move through an electronic queue while the ticket number changes")

def tradeout(mode):
    t = T[mode]; s = Iso(150, 142, 20); rnd = random.Random(8)
    css = ("@keyframes c{0%{transform:translateY(16px);opacity:0}6%,86%{transform:none;opacity:1}94%,100%{transform:none;opacity:0}}"
           ".c{animation:c 10s cubic-bezier(.2,.8,.2,1) infinite backwards}")
    b = f'<rect width="{SW}" height="{SH}" fill="{t["bg"]}"/>' + ground(s, t, -1, -1, 20, 6)
    for k in range(0, 19, 2): b += s.top(k-.04, -1, 0, .08, 6, t["tile2"])
    lv = 1.6
    moves = [1.9, 1.3, -1.5, 2.2, -2.0, -1.1, 1.9, 1.5, -2.3]
    for i, m in enumerate(moves):
        x = i*2.05; o, c = lv, lv+m; lo, hi = min(o, c), max(o, c); lv = c
        col = OR if m < 0 else t["obj"]; wk = shade(col, .85)
        g = (s.top(x, 0, .01, 1.3, 1.3, t["tile2"]) + s.box(x+.55, .55, lo-.7, .2, .2, .7, wk) + s.box(x, 0, lo, 1.3, 1.3, hi-lo, col)
             + s.box(x+.55, .55, hi, .2, .2, .7, wk) + s.box(x, 3.2, 0, 1.3, 1.1, .25+abs(m)*.4*rnd.uniform(.6, 1.2), t["obj2"]))
        b += f'<g class="c" style="animation-delay:{i*.5:.2f}s">{g}</g>'
    svg(f"tradeout-{mode}.svg", SW, SH, css, b, t, "Market candles and volume appear one by one")

def soliq(mode):
    t = T[mode]; s = Iso(250, 150, 20)
    css = (f"@keyframes o{{0%,12%{{transform:none}}28%,78%{{transform:{s.mv(0, 4.6)}}}94%,100%{{transform:none}}}}.o{{animation:o 7s cubic-bezier(.6,0,.2,1) infinite}}"
           "@keyframes f{0%,10%{opacity:0}18%,84%{opacity:1}94%,100%{opacity:0}}.f{animation:f 7s infinite}"
           "@keyframes q{0%,30%{transform:scale(0)}37%,80%{transform:none}87%,100%{transform:scale(0)}}.q{transform-origin:400px 210px;animation:q 7s cubic-bezier(.3,1.3,.5,1) infinite}"
           "@keyframes ty{0%,40%{transform:scaleX(0)}52%,100%{transform:none}}.ty{transform-origin:428px 0;animation:ty 7s ease-out infinite}")
    b = f'<rect width="{SW}" height="{SH}" fill="{t["bg"]}"/>' + ground(s, t, -2, -2, 13, 13)
    rnd = random.Random(5)
    for st, (x, cnt) in enumerate([(-1, 9), (3.3, 12)]):
        for i in range(cnt):
            c = [t["obj"], t["obj"], t["obj2"]][rnd.randrange(3)]
            z = i*.55
            if st == 1 and i == 7:
                pg = s.box(x, 0, z, 3.6, 4.4, .42, OR)
                for k in range(4): pg += s.top(x+.5+k*.65, .7, z+.43, .22, 3 if k % 2 else 2.3, "#fff3e0")
                b += f'<g class="o">{pg}</g>'
            else: b += s.box(x+rnd.random()*.25, rnd.random()*.3, z, 3.6, 4.4, .42, c)
    # answer bubble
    b += (f'<g class="q"><path d="M420 52h168a18 18 0 0 1 18 18v96a18 18 0 0 1-18 18h-150l-38 26 8-38a18 18 0 0 1-6-14v-88a18 18 0 0 1 18-18z" fill="{t["ink"]}"/>'
          + "".join(f'<rect class="ty" style="animation-delay:{i*.18:.2f}s" x="428" y="{80+i*23}" width="{w}" height="9" rx="2" fill="{OR if i == 3 else t["bg"]}"/>' for i, w in enumerate([150, 128, 142, 74])) + "</g>")
    svg(f"soliq-{mode}.svg", SW, SH, css, b, t, "A page of the Tax Code slides out of the stack and becomes an answer")

def modapos(mode):
    t = T[mode]; s = Iso(290, 172, 18.5)
    css = ("@keyframes pr{0%,8%{transform:translateY(118px)}20%,26%{transform:translateY(84px)}38%,44%{transform:translateY(44px)}56%,86%{transform:none;opacity:1}93%{transform:translateY(-30px);opacity:0}94%,100%{transform:translateY(118px);opacity:0}}"
           ".p{animation:pr 7s ease-in-out infinite}"
           f"@keyframes bx{{0%{{transform:{s.mv(0,0)}}}100%{{transform:{s.mv(0,12)}}}}}.b{{animation:bx 7s linear infinite}}"
           "@keyframes s{0%,7%{opacity:.25}10%,88%{opacity:1}92%,100%{opacity:.25}}.s{animation:s 7s infinite}")
    b = f'<rect width="{SW}" height="{SH}" fill="{t["bg"]}"/>' + ground(s, t, -3, -3, 15, 14)
    # shelf with folded clothes
    b += s.box(-2.5, -2.5, 0, 12, 2.4, .4, t["obj2"])
    for lvl in range(2):
        z = .4 + lvl*2.6
        for i in range(5):
            for k in range(3):
                c = [t["obj"], TEAL, t["obj2"], OR, t["obj"]][(i*2+k+lvl) % 5]
                b += s.box(-2.1+i*2.3, -2.2, z+k*.55, 1.8, 1.8, .45, c)
        b += s.box(-2.5, -2.5, z+2.2, 12, 2.4, .4, t["obj2"])
    # counter and terminal
    b += s.box(0, 4, 0, 9, 4, 2, t["obj"])
    b += s.box(1.2, 5, 2, 3, 2, .3, t["obj2"]) + s.box(1, 5.6, 2.3, 3.6, .4, 2.7, t["dark"])
    b += s.left(1.25, 6.01, 2.55, 3.1, 2.2, t["bg2"] if mode == "dark" else "#3a3d43")
    for i in range(3): b += f'<g class="s" style="animation-delay:{i*.9:.1f}s">{s.left(1.5, 6.02, 4.2-i*.6, [2.2,1.7,2.5][i], .28, [OR, GLOW, "#fff3e0"][i])}</g>'
    # printer
    b += s.box(5.9, 5, 2, 2.4, 2, 1.5, t["obj2"]) + s.top(6.15, 5.9, 3.51, 1.9, .3, t["dark"])
    X1, Y1 = s.p(6.2, 6.05, 3.5); X2, Y2 = s.p(8.0, 6.05, 3.5)
    b += f'<clipPath id="pc"><path d="M{n(X1)} {n(Y1)}L{n(X2)} {n(Y2)}V-80H{n(X1)}z"/></clipPath>'
    rc = s.left(6.2, 6.05, 3.5, 1.8, 5.6, "#fffaf2")
    for i, w in enumerate([1.2, .8, 1.3, 1.0, 1.3, .7]): rc += s.left(6.45, 6.05, 8.4-i*.55, w, .2, OR if i == 5 else "#8b8880")
    for i in range(7): rc += s.left(6.42+i*.19, 6.05, 4.2, .09 if i % 3 else .13, .7, "#26282c")
    b += f'<g clip-path="url(#pc)"><g class="p">{rc}</g></g>'
    svg(f"modapos-{mode}.svg", SW, SH, css, b, t, "A cash register prints a receipt in a clothing store")

def stack(mode):
    t = T[mode]; W, H = 1200, 470; s = Iso(330, 95, 27)
    rows = [("Infrastructure", "Docker Compose, Linux, GitHub Actions, Vercel", t["obj2"]), ("Data", "PostgreSQL, PostGIS, Prisma, Redis", BLUE),
            ("Backend", "FastAPI, Fastify, aiogram 3, grammY, Celery", TEAL), ("AI and ML", "Claude API, RAG with pgvector, LightGBM", OR),
            ("Frontend", "React, Next.js, Tailwind, Telegram Mini Apps", t["obj"])]
    css = ("@keyframes dr{from{transform:translateY(-120px);opacity:0}}.d{animation:dr .8s cubic-bezier(.2,.9,.3,1) backwards}"
           "@keyframes hv{0%,20%,100%{transform:none}6%,14%{transform:translateX(-26px)}}.h{animation:hv 10s ease-in-out infinite}")
    b = f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>' + Iso(330, 260, 27).box(-.9, -.9, -.6, 8.8, 8.8, .4, t["tile"])
    lay = Iso(330, 260, 27); rnd = random.Random(3)
    for i, (nm, ds, c) in enumerate(rows):
        z = i*1.5
        g = lay.box(0, 0, z, 7, 7, .8, c)
        for x in range(7):                                       # relief, different on every layer
            for y in range(7):
                if i == 4 and rnd.random() < .42: g += lay.box(x+.12, y+.12, z+.8, .76, .76, [.25, .5, 1.1][rnd.randrange(3)], rnd.choice([c, c, OR, TEAL]))
        for k in range(6): g += lay.left(.5+k*1.05, 7.0, z+.3, .6, .2, shade(c, .5)) 
        _, ly = lay.p(7, 3.5, z+.4)
        ly = 410 - i*82
        ex, ey = lay.p(7, 2+0*i, z+.4)
        lbl = (f'<path d="M{n(ex)} {n(ey)}L{n(600)} {n(ly-12)}H640" fill="none" stroke="{shade(c,.9) if c != t["obj"] else t["mute"]}" stroke-width="2.5"/>'
               + text(nm, 660, ly-4, 32, 700, t["ink"]) + text(ds, 660, ly+25, 20.5, 400, t["mute"]))
        b += lbl + f'<g class="d" style="animation-delay:{.2+i*.22:.2f}s"><g class="h" style="animation-delay:{2+i*2}s">{g}</g></g>'
    svg(f"stack-{mode}.svg", W, H, css, b, t, "Technology stack in five layers: infrastructure, data, backend, AI and ML, frontend")

for m in T:
    hero(m); medqueue(m); tradeout(m); soliq(m); modapos(m); stack(m)
for f in sorted(OUT.glob("*-dark.svg")): print(f.name, f.stat().st_size//1024, "KB")
