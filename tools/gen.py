#builds every SVG in assets/ for the myTechTalks readme
import base64, os, random, subprocess, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
INK, PAPER, SHADE = "#1c1815", "#f2e9d8", "#e3d6bd"
MONO = "ui-monospace, 'SF Mono', 'JetBrains Mono', Menlo, Consolas, 'DejaVu Sans Mono', 'Liberation Mono', monospace"

TALKS = {
    "sentivest": dict(
        no="01", accent="#12a594", on=INK, title=["SentiVest"], size=118,
        tag=["An AI banking agent that runs on a laptop,", "built on a personal financial knowledge graph."],
        when="19 March 2026", where="Investec Developer Community meetup",
        short="19 MAR", stubdate="19 MAR 2026", bill=["INVESTEC DEVELOPER COMMUNITY", "MEETUP"],
        desc="Ticket for SentiVest, 19 March 2026, Investec Developer Community meetup."),
    "java": dict(
        no="02", accent="#f5a524", on=INK, title=["One Prompt.", "Many Workers."], size=74,
        tag=["Multi-agent AI in Java, fully local,", "with the audience sending the prompts."],
        when="Wed 12 August 2026", where="Jozi-JUG, Nedbank, Sandton",
        short="12 AUG", stubdate="12 AUG 2026", bill=["JOZI-JUG", "NEDBANK, SANDTON"],
        desc="Ticket for One Prompt. Many Workers., Wednesday 12 August 2026, Jozi-JUG at Nedbank, Sandton."),
    "stokvel": dict(
        no="03", accent="#7257ea", on=PAPER, title=["The Treasurer Is", "a Smart Contract"], size=74,
        tag=["A stokvel rebuilt with Solidity and Investec", "Programmable Banking, then attacked on stage."],
        when="8 December 2026", where="Investec Developer Community Q4 meetup",
        short="08 DEC", stubdate="8 DEC 2026", bill=["INVESTEC DEVELOPER COMMUNITY", "Q4 MEETUP"],
        desc="Ticket for The Treasurer Is a Smart Contract, 8 December 2026, Investec Developer Community Q4 meetup."),
}

_cache = {}
def outline(text, size, track=0, font="Impact"):
    key = (text, size, track, font)
    if key not in _cache:
        r = subprocess.run([os.path.join(HERE, "t2p")], input=f"{font}\t{size}\t{track}\t{text}\n",
                           capture_output=True, text=True, check=True).stdout.rstrip("\n")
        w, d = r.split("\t")
        _cache[key] = (d, float(w))
    return _cache[key]

def disp(x, y, text, size, fill, anchor="start", track=0, extra=""):
    d, w = outline(text, size, track)
    if anchor == "middle": x -= w / 2
    elif anchor == "end": x -= w
    return f'<path transform="translate({x:.1f} {y})" d="{d}" fill="{fill}"{extra}/>'

def dispw(text, size, track=0):
    return outline(text, size, track)[1]

def mono(x, y, text, size, fill, weight=500, anchor="start", track=0, extra=""):
    n = len(text)
    w = n * 0.6 * size + (n - 1) * track
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{track}" textLength="{w:.1f}" lengthAdjust="spacing"{extra}>{escape(text)}</text>')

def monow(text, size, track=0):
    return len(text) * 0.6 * size + (len(text) - 1) * track

def regmark(cx, cy, r, col, sw=2):
    return (f'<g stroke="{col}" stroke-width="{sw}" fill="none"><circle cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<path d="M{cx - r - 6} {cy}H{cx + r + 6}M{cx} {cy - r - 6}V{cy + r + 6}"/></g>')

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"

def write(path, s):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(s)

#motifs, drawn in a 200 x 130 box centred on (cx, cy)
def motif_graph(cx, cy, col, bg):
    nodes = [(0, 0, 13), (-70, -38, 8), (-52, 40, 9), (62, -44, 9), (84, 22, 7), (20, 52, 6), (-8, -54, 6), (-92, 6, 5)]
    edges = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 7), (2, 7), (3, 4), (1, 6), (2, 5)]
    s = f'<g stroke="{col}" stroke-width="2" opacity=".75">'
    for a, b in edges:
        s += f'<path d="M{cx + nodes[a][0]} {cy + nodes[a][1]}L{cx + nodes[b][0]} {cy + nodes[b][1]}"/>'
    s += "</g>"
    for i, (x, y, r) in enumerate(nodes):
        fill = col if i in (0, 3, 2) else bg
        s += (f'<circle class="nd" style="animation-delay:{i * .45:.2f}s" cx="{cx + x}" cy="{cy + y}" r="{r}" '
              f'fill="{fill}" stroke="{col}" stroke-width="2.5"/>')
    css = ".nd{animation:nd 3.6s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes nd{0%,100%{transform:scale(1)}50%{transform:scale(1.28)}}"
    return s, css

def motif_fan(cx, cy, col, bg):
    px, py = cx - 78, cy
    ys = [-52, -26, 0, 26, 52]
    s = f'<g stroke="{col}" stroke-width="2" fill="none" class="fl">'
    for y in ys:
        s += f'<path d="M{px + 22} {py}C{px + 70} {py} {cx + 10} {cy + y} {cx + 72} {cy + y}"/>'
    s += "</g>"
    s += f'<rect x="{px - 24}" y="{py - 19}" width="46" height="38" rx="7" fill="{col}"/>'
    s += f'<path d="M{px - 12} {py - 7}l8 7l-8 7M{px + 1} {py + 8}h10" stroke="{bg}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    for i, y in enumerate(ys):
        s += (f'<circle class="wk" style="animation-delay:{i * .5:.1f}s" cx="{cx + 82}" cy="{cy + y}" r="9.5" '
              f'fill="{bg}" stroke="{col}" stroke-width="2.5"/>')
        s += f'<circle class="wd" style="animation-delay:{i * .5:.1f}s" cx="{cx + 82}" cy="{cy + y}" r="4" fill="{col}"/>'
    css = (".fl path{stroke-dasharray:5 7;animation:fl 1.6s linear infinite}@keyframes fl{to{stroke-dashoffset:-24}}"
           ".wd{animation:wd 2.5s ease-in-out infinite}@keyframes wd{0%,100%{opacity:.15}40%,60%{opacity:1}}")
    return s, css

def motif_chain(cx, cy, col, bg):
    s = ""
    w, h, gap = 52, 64, 22
    x0 = cx - (3 * w + 2 * gap) / 2
    for i in range(3):
        x = x0 + i * (w + gap)
        y = cy - h / 2
        if i < 2:
            s += f'<rect x="{x + w - 7}" y="{cy - 7}" width="{gap + 14}" height="14" rx="7" fill="none" stroke="{col}" stroke-width="2.5"/>'
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        s += f'<rect class="bk" style="animation-delay:{i * 1.2:.1f}s" x="{x}" y="{y}" width="{w}" height="15" rx="6" fill="{col}"/>'
        for j in range(3):
            s += f'<path d="M{x + 10} {y + 28 + j * 11}h{[32, 24, 28][(i + j) % 3]}" stroke="{col}" stroke-width="2.5" stroke-linecap="round" opacity=".8"/>'
    css = ".bk{animation:bk 3.6s ease-in-out infinite}@keyframes bk{0%,100%{opacity:.25}30%,50%{opacity:1}}"
    return s, css

MOTIF = {"sentivest": motif_graph, "java": motif_fan, "stokvel": motif_chain}

def ticket(key):
    t = TALKS[key]
    acc, on = t["accent"], t["on"]
    img = base64.b64encode(open(os.path.join(HERE, f"duo_{key}.jpg"), "rb").read()).decode()
    shape = ("M18 0H1000A16 16 0 0 0 1032 0H1262A18 18 0 0 1 1280 18V382A18 18 0 0 1 1262 400H1032"
             "A16 16 0 0 0 1000 400H18A18 18 0 0 1 0 382V18A18 18 0 0 1 18 0Z")
    m, mcss = MOTIF[key](1148, 96, on, acc)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1280 400" '
         f'width="1280" height="400" role="img" aria-labelledby="t d" font-family="{MONO}">',
         f'<title id="t">{escape(" ".join(t["title"]))}</title><desc id="d">{escape(t["desc"])}</desc>',
         f'<style>{mcss}{REDUCED}</style>',
         f'<defs><clipPath id="c"><path d="{shape}"/></clipPath>'
         f'<pattern id="h" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
         f'<circle cx="3.5" cy="3.5" r="1.15" fill="{PAPER}"/></pattern></defs>',
         '<g clip-path="url(#c)">',
         f'<rect width="1280" height="400" fill="{PAPER}"/>',
         f'<image x="0" y="0" width="430" height="400" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{img}"/>',
         '<rect width="430" height="400" fill="url(#h)" opacity=".16"/>',
         f'<rect x="430" width="8" height="400" fill="{INK}"/>',
         f'<rect x="1016" width="264" height="400" fill="{acc}"/>']
    #tag on the photo
    s.append(f'<rect x="24" y="24" width="126" height="38" fill="{INK}"/>')
    s.append(mono(87, 49, f'TALK {t["no"]}', 17, PAPER, 700, "middle", 2))
    #body
    bx, bx2 = 470, 986
    s.append(mono(bx, 50, "MYTECHTALKS", 15, INK, 700, track=3))
    s.append(mono(bx2, 50, f'NO. {t["no"]} OF 03', 15, INK, 700, "end", 3))
    s.append(f'<path d="M{bx} 66H{bx2}" stroke="{INK}" stroke-width="3"/>')
    if len(t["title"]) == 1:
        s.append(disp(bx + 5, 186, t["title"][0], t["size"], acc))
        s.append(disp(bx, 181, t["title"][0], t["size"], INK))
    else:
        for i, line in enumerate(t["title"]):
            y = 141 + i * 78
            s.append(disp(bx + 4, y + 4, line, t["size"], acc))
            s.append(disp(bx, y, line, t["size"], INK))
    for i, line in enumerate(t["tag"]):
        s.append(mono(bx, 263 + i * 25, line, 18, INK, 500))
    s.append(f'<path d="M{bx} 310H{bx2}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="1 7" stroke-linecap="round"/>')
    s.append(mono(bx, 338, "WHEN", 12, INK, 700, track=3, extra=' opacity=".6"'))
    s.append(mono(bx, 364, t["when"], 16, INK, 700))
    s.append(mono(bx + 196, 338, "WHERE", 12, INK, 700, track=3, extra=' opacity=".6"'))
    s.append(mono(bx + 196, 364, t["where"], 13.5 if len(t["where"]) > 30 else 16, INK, 700))
    #stub
    s.append(f'<path d="M1016 24V376" stroke="{PAPER}" stroke-width="3" stroke-dasharray="0 10" stroke-linecap="round"/>')
    s.append(m)
    s.append(disp(1148, 262, t["no"], 96, on, "middle"))
    s.append(mono(1148, 294, t["stubdate"], 17, on, 700, "middle", 2))
    rnd = random.Random(key)
    x = 1066
    bars = ""
    while x < 1228:
        w = rnd.choice([2, 2, 3, 5, 7])
        if x + w > 1230: break
        bars += f'<rect x="{x}" y="312" width="{w}" height="30"/>'
        x += w + rnd.choice([3, 4, 6])
    s.append(f'<g fill="{on}">{bars}</g>')
    s.append(mono(1148, 370, "NOTES / CODE / SLIDES", 12, on, 700, "middle", 1.5))
    s.append("</g></svg>")
    write(f"tickets/{key}.svg", "\n".join(s) + "\n")

def hero():
    L, R = 52, 1228
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1280 634" width="1280" height="634" '
         f'role="img" aria-labelledby="t d" font-family="{MONO}">',
         '<title id="t">myTechTalks by Nevin Tom</title>',
         '<desc id="d">A line-up poster for the talks Nevin Tom gave at South African tech meetups in 2026: SentiVest on 19 March, '
         'One Prompt. Many Workers. on 12 August, and The Treasurer Is a Smart Contract on 8 December.</desc>',
         '<style>.disc{mix-blend-mode:multiply;animation:dr 9s ease-in-out infinite alternate}'
         '.d2{animation-delay:-3s}.d3{animation-delay:-6s}'
         '@keyframes dr{from{transform:translate(-5px,3px)}to{transform:translate(5px,-4px)}}'
         '.ring{animation:sp 70s linear infinite;transform-origin:1092px 226px}@keyframes sp{to{transform:rotate(360deg)}}'
         + REDUCED + '</style>',
         f'<defs><pattern id="g" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="{INK}" opacity=".07"/></pattern>'
         '<path id="rp" d="M1092 226m-51 0a51 51 0 1 1 102 0a51 51 0 1 1 -102 0"/></defs>',
         f'<rect width="1280" height="634" rx="14" fill="{PAPER}"/>',
         '<rect width="1280" height="634" rx="14" fill="url(#g)"/>']
    s.append(mono(L, 58, "NEVIN TOM", 16, INK, 700, track=4))
    s.append(mono(640, 58, "SOUTH AFRICA", 16, INK, 700, "middle", 4))
    s.append(mono(R, 58, "2026", 16, INK, 700, "end", 4))
    s.append(f'<path d="M{L} 76H{R}" stroke="{INK}" stroke-width="4"/>')
    #three overprinted discs, one per talk
    for cls, (cx, cy), k in zip(["disc", "disc d2", "disc d3"], [(1092, 176), (1049, 251), (1135, 251)], TALKS):
        s.append(f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="86" fill="{TALKS[k]["accent"]}"/>')
    s.append(disp(L + 6, 268, "myTechTalks", 166, TALKS["sentivest"]["accent"], extra=' style="mix-blend-mode:multiply"'))
    s.append(disp(L, 262, "myTechTalks", 166, INK))
    #seal
    s.append(f'<circle cx="1092" cy="226" r="68" fill="{PAPER}"/><circle cx="1092" cy="226" r="68" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    s.append(f'<circle cx="1092" cy="226" r="40" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<g class="ring"><text font-size="12.5" font-weight="700" fill="{INK}" letter-spacing="1.6">'
             f'<textPath href="#rp" xlink:href="#rp" textLength="316" lengthAdjust="spacing">EVERY TALK SHIPS WITH CODE + LIVE DEMO +</textPath></text></g>')
    s.append(disp(1092, 240, "3", 44, INK, "middle"))
    s.append(mono(1092, 255, "TALKS", 9, INK, 700, "middle", 1.5))
    s.append(mono(L, 322, "Talks I have given, with the code, the slides and the write-ups.", 19, INK, 500))
    #the bill
    top, rh = 358, 76
    for i, k in enumerate(TALKS):
        t = TALKS[k]
        y = top + i * rh
        s.append(f'<path d="M{L} {y}H{R}" stroke="{INK}" stroke-width="{4 if i == 0 else 2}"/>')
        s.append(f'<rect x="{L}" y="{y + 12}" width="168" height="{rh - 22}" fill="{t["accent"]}"/>')
        s.append(disp(L + 84, y + 56, t["short"], 42, t["on"], "middle", 1))
        s.append(disp(L + 196, y + 56, " ".join(t["title"]), 44, INK))
        s.append(mono(R, y + 35, t["bill"][0], 13, INK, 700, "end", 1.5))
        s.append(mono(R, y + 56, t["bill"][1], 13, INK, 500, "end", 1.5))
    yb = top + 3 * rh
    s.append(f'<path d="M{L} {yb}H{R}" stroke="{INK}" stroke-width="4"/>')
    s.append(mono(L, yb + 30, "GITHUB.COM/NEVVYBOI", 13, INK, 700, track=3))
    #colour bar and registration mark, like the edge of a print sheet
    for i, k in enumerate(TALKS):
        s.append(f'<rect x="{R - 150 + i * 30}" y="{yb + 17}" width="30" height="16" fill="{TALKS[k]["accent"]}"/>')
    s.append(f'<rect x="{R - 60}" y="{yb + 17}" width="30" height="16" fill="{INK}"/>')
    s.append(regmark(R - 10, yb + 25, 7, INK, 1.5))
    s.append("</svg>")
    write("banner.svg", "\n".join(s) + "\n")

def header(path, title, accent=None, on=None, no=None):
    for theme, fg, bg in (("light", INK, PAPER), ("dark", PAPER, INK)):
        tab = accent or fg
        ton = on if accent else bg
        d, w = outline(title, 56)
        s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 92" width="1280" height="92" role="img" aria-label="{escape(title)}">',
             f'<path d="M10 10H104V34A12 12 0 0 0 104 58V82H10A10 10 0 0 1 0 72V20A10 10 0 0 1 10 10Z" fill="{tab}"/>']
        if no:
            s.append(disp(50, 66, no, 48, ton, "middle"))
        else:
            s.append(regmark(50, 46, 11, ton, 2.5))
        s.append(f'<path transform="translate(128 67)" d="{d}" fill="{fg}"/>')
        x = 128 + w + 26
        s.append(f'<path d="M{x:.0f} 46H1236" stroke="{fg}" stroke-width="3.5" stroke-dasharray="0 12" stroke-linecap="round" opacity=".55"/>')
        s.append(regmark(1262, 46, 7, fg, 1.5))
        s.append("</svg>")
        write(f"headers/{path}-{theme}.svg", "\n".join(s) + "\n")

def stack(key, chips):
    t = TALKS[key]
    fs, ch, pad, gap, W = 17, 42, 13, 12, 1280
    cw = fs * 0.6
    rows, cur, x = [], [], 0
    for lab, val in chips:
        w1 = len(lab) * cw + 2 * pad
        w2 = len(val) * cw + 2 * pad
        if x + w1 + w2 > W - 6 and cur:
            rows.append(cur); cur, x = [], 0
        cur.append((x, w1, w2, lab, val))
        x += w1 + w2 + gap
    rows.append(cur)
    H = len(rows) * ch + (len(rows) - 1) * gap + 4
    label = ", ".join(f"{a} {b}" for a, b in chips)
    for theme, fg in (("light", INK), ("dark", PAPER)):
        s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
             f'aria-label="{escape(label)}" font-family="{MONO}">']
        for r, row in enumerate(rows):
            y = 2 + r * (ch + gap)
            for x, w1, w2, lab, val in row:
                x += 2
                s.append(f'<rect x="{x:.1f}" y="{y}" width="{w1 + w2:.1f}" height="{ch}" rx="6" fill="none" stroke="{fg}" stroke-width="2"/>')
                s.append(f'<path d="M{x + 6:.1f} {y}H{x + w1:.1f}V{y + ch}H{x + 6:.1f}A6 6 0 0 1 {x:.1f} {y + ch - 6}V{y + 6}A6 6 0 0 1 {x + 6:.1f} {y}Z" fill="{t["accent"]}"/>')
                s.append(mono(round(x + pad, 1), y + 27, lab.upper(), fs, t["on"], 700))
                s.append(mono(round(x + w1 + pad, 1), y + 27, val, fs, fg, 500))
        s.append("</svg>")
        write(f"stacks/{key}-{theme}.svg", "\n".join(s) + "\n")

hero()
for k in TALKS:
    ticket(k)

for slug, title in [("the-talks", "The talks"), ("on-stage", "On stage"), ("layout", "How this repo is laid out"), ("get-in-touch", "Get in touch")]:
    header(f"hub/{slug}", title)
for k, title in [("sentivest", "SentiVest"), ("java", "One Prompt. Many Workers."), ("stokvel", "The Treasurer Is a Smart Contract")]:
    header(f"hub/talk-{TALKS[k]['no']}", title, TALKS[k]["accent"], TALKS[k]["on"], TALKS[k]["no"])

COMMON = [("on-the-night", "On the night"), ("abstract", "Abstract"), ("takeaways", "Key takeaways"), ("tech-stack", "Tech stack"), ("materials", "Materials")]
EXTRA = {"sentivest": [], "java": [("try-it", "Try it")],
         "stokvel": [("demos", "The eight demos"), ("try-it", "Try it"), ("credits", "Credits")]}
for k in TALKS:
    for slug, title in COMMON + EXTRA[k]:
        header(f"{k}/{slug}", title, TALKS[k]["accent"], TALKS[k]["on"])

stack("sentivest", [("Python", "3.10+"), ("FastAPI", "async"), ("Ollama", "Qwen 2.5"), ("knowledge graph", "custom, in memory"),
                    ("D3.js", "graph view"), ("WebSocket", "real time"), ("Investec", "Open API")])
stack("java", [("Java", "17"), ("Spring Boot", "3.3"), ("LangChain4j", "1.x"), ("Ollama", "Qwen 2.5"),
               ("SSE", "live to the projector"), ("runs", "100% local")])
stack("stokvel", [("Solidity", "0.8.24"), ("Foundry", "forge + anvil"), ("OpenZeppelin", "5.7"), ("TypeScript", "viem"),
                  ("Next.js", "16"), ("chain", "Base Sepolia"), ("Investec", "sandbox only")])
