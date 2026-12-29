#!/usr/bin/env python3
#builds the artwork and the generated parts of the readmes from talks.json
#run it from anywhere: python3 tools/gen.py
import base64, datetime, json, math, os, random, re, subprocess, sys, tempfile
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(HERE, ".build")
ASSETS = os.path.join(ROOT, "assets")

INK, PAPER = "#1c1815", "#f2e9d8"
MONO = "ui-monospace, 'SF Mono', 'JetBrains Mono', Menlo, Consolas, 'DejaVu Sans Mono', 'Liberation Mono', monospace"
#talk 1 gets the first colour, talk 2 the second, and it wraps round after the last
PALETTE = ["#12a594", "#f5a524", "#7257ea", "#f0603c", "#3b76e0", "#ef7fb0"]
HERO_ROWS = 3      #line-up rows on the poster
HUB_TICKETS = 3    #full tickets on the hub
TICKET_LIMIT = 120_000
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

written = set()

#helpers that need the two swift tools
def tool(name):
    src = os.path.join(HERE, name + ".swift")
    exe = os.path.join(BUILD, name)
    if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
        os.makedirs(BUILD, exist_ok=True)
        print(f"compiling tools/{name}.swift")
        subprocess.run(["swiftc", "-O", src, "-o", exe], check=True, stderr=subprocess.DEVNULL)
    return exe

_glyphs = {}
def outline(text, size, track=0, font="Impact"):
    key = (text, size, track, font)
    if key not in _glyphs:
        r = subprocess.run([tool("t2p")], input=f"{font}\t{size}\t{track}\t{text}\n",
                           capture_output=True, text=True, check=True).stdout.rstrip("\n")
        w, d = r.split("\t")
        _glyphs[key] = (d, float(w))
    return _glyphs[key]

def duotone(talk, budget):
    #returns the treated photo as base64, stepping the quality down until it fits the budget
    src = os.path.join(ROOT, talk["photo"])
    if not os.path.exists(src):
        sys.exit(f'{talk["id"]}: photo not found: {talk["photo"]}')
    crop = talk.get("crop") or [0, 0, 0, 0]
    mid = "#%02x%02x%02x" % tuple(round(int(talk["accent"][i:i + 2], 16) * 0.93) for i in (1, 3, 5))
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "duo.jpg")
        for quality in (0.7, 0.6, 0.5, 0.42, 0.34, 0.26):
            subprocess.run([tool("duotone"), src, out, *map(str, crop), "688", "640", str(talk.get("gamma", 1)),
                            INK, mid, PAPER, str(quality)], check=True)
            data = open(out, "rb").read()
            if len(data) * 4 / 3 < budget:
                break
    return base64.b64encode(data).decode()

#drawing helpers
def disp(x, y, text, size, fill, anchor="start", track=0, extra=""):
    d, w = outline(text, size, track)
    if anchor == "middle": x -= w / 2
    elif anchor == "end": x -= w
    return f'<path transform="translate({x:.1f} {y})" d="{d}" fill="{fill}"{extra}/>'

def dispw(text, size, track=0):
    return outline(text, size, track)[1]

def monow(text, size, track=0):
    return len(text) * 0.6 * size + (len(text) - 1) * track

def mono(x, y, text, size, fill, weight=500, anchor="start", track=0, extra=""):
    #textLength pins the width, so a different monospace font cannot push text out of its box
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{track}" textLength="{monow(text, size, track):.1f}" lengthAdjust="spacing"{extra}>{escape(text)}</text>')

def regmark(cx, cy, r, col, sw=2):
    return (f'<g stroke="{col}" stroke-width="{sw}" fill="none"><circle cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<path d="M{cx - r - 6} {cy}H{cx + r + 6}M{cx} {cy - r - 6}V{cy + r + 6}"/></g>')

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"

def write(path, s):
    full = os.path.join(ROOT, path)
    written.add(full)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if not os.path.exists(full) or open(full).read() != s:
        open(full, "w").write(s)

def split2(text, measure):
    #the two-line break with the most even lines
    words = text.split()
    best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        m = max(measure(a), measure(b))
        if best is None or m < best[0]:
            best = (m, [a, b])
    return best[1] if best else [text]

def wrap(text, limit):
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > limit:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]

def on_colour(hex_):
    #ink or paper, whichever reads better on the accent
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    a = lum(hex_)
    def ratio(other):
        hi, lo = max(a, lum(other)), min(a, lum(other))
        return (hi + 0.05) / (lo + 0.05)
    return INK if ratio(INK) >= ratio(PAPER) else PAPER

def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

#loading talks.json and working out everything that follows from it
def load():
    data = json.load(open(os.path.join(ROOT, "talks.json")))
    talks = sorted(data["talks"], key=lambda t: t["date"])
    seen = set()
    for i, t in enumerate(talks):
        for need in ("id", "folder", "title", "tagline", "date", "event"):
            if not t.get(need):
                sys.exit(f'talks.json: talk {i + 1} is missing "{need}"')
        if t["id"] in seen:
            sys.exit(f'talks.json: the id "{t["id"]}" is used twice')
        seen.add(t["id"])
        d = datetime.date.fromisoformat(t["date"])
        t["d"] = d
        t["n"] = i + 1
        t["no"] = f"{i + 1:02d}"
        t["accent"] = t.get("colour") or PALETTE[i % len(PALETTE)]
        t["on"] = on_colour(t["accent"])
        month = MONTHS[d.month - 1]
        t["long"] = f"{d.day} {month} {d.year}"
        t["when"] = f"{DAYS[d.weekday()][:3]} {t['long']}" if t.get("weekday") else t["long"]
        t["when_alt"] = f"{DAYS[d.weekday()]} {t['long']}" if t.get("weekday") else t["long"]
        t["short"] = f"{d.day:02d} {month[:3].upper()}"
        t["stubdate"] = f"{d.day} {month[:3].upper()} {d.year}"
        t["monthyear"] = f"{month} {d.year}"
        t["where"] = t["event"] + (", " + t["venue"] if t.get("venue") else "")
        t["bill"] = [t["event"].upper(), t["venue"].upper()] if t.get("venue") else wrap(t["event"].upper(), 28)[:2]
    return data["site"], talks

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

def motif_mic(cx, cy, col, bg):
    #the fallback: a stage microphone with sound coming off it
    s = f'<rect x="{cx - 14}" y="{cy - 54}" width="28" height="56" rx="14" fill="{col}"/>'
    s += (f'<path d="M{cx - 26} {cy - 14}a26 26 0 0 0 52 0M{cx} {cy + 12}V{cy + 40}M{cx - 20} {cy + 40}H{cx + 20}" '
          f'stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    for j in range(3):
        s += f'<path d="M{cx - 7} {cy - 40 + j * 11}h14" stroke="{bg}" stroke-width="2.5" stroke-linecap="round"/>'
    oy = cy - 22
    for side in (1, -1):
        for k, r in enumerate((46, 66, 86)):
            x = cx + side * r * math.cos(math.radians(32))
            dy = r * math.sin(math.radians(32))
            s += (f'<path class="sw" style="animation-delay:{k * .35:.2f}s" d="M{x:.1f} {oy - dy:.1f}A{r} {r} 0 0 {1 if side == 1 else 0} {x:.1f} {oy + dy:.1f}" '
                  f'stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    css = ".sw{animation:sw 2.4s ease-in-out infinite}@keyframes sw{0%,100%{opacity:.2}35%,55%{opacity:1}}"
    return s, css

MOTIFS = {"graph": motif_graph, "fan": motif_fan, "chain": motif_chain, "mic": motif_mic}

def ticket(t, total):
    acc, on = t["accent"], t["on"]
    shape = ("M18 0H1000A16 16 0 0 0 1032 0H1262A18 18 0 0 1 1280 18V382A18 18 0 0 1 1262 400H1032"
             "A16 16 0 0 0 1000 400H18A18 18 0 0 1 0 382V18A18 18 0 0 1 18 0Z")
    m, mcss = MOTIFS.get(t.get("motif"), motif_mic)(1148, 96, on, acc)
    desc = f'Ticket for {t["title"]}, {t["when_alt"]}, {t["where"]}.'
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1280 400" '
         f'width="1280" height="400" role="img" aria-labelledby="t d" font-family="{MONO}">',
         f'<title id="t">{escape(t["title"])}</title><desc id="d">{escape(desc)}</desc>',
         f'<style>{mcss}{REDUCED}</style>',
         f'<defs><clipPath id="c"><path d="{shape}"/></clipPath>'
         f'<pattern id="h" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
         f'<circle cx="3.5" cy="3.5" r="1.15" fill="{PAPER}"/></pattern></defs>',
         '<g clip-path="url(#c)">',
         f'<rect width="1280" height="400" fill="{PAPER}"/>']
    if t.get("photo"):
        s.append(f'<image x="0" y="0" width="430" height="400" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,@PHOTO@"/>')
        s.append('<rect width="430" height="400" fill="url(#h)" opacity=".16"/>')
    else:
        #no photo yet: the talk number, big, on ink
        s.append(f'<rect width="430" height="400" fill="{INK}"/>')
        s.append(disp(215, 300, t["no"], 260, acc, "middle"))
        s.append('<rect width="430" height="400" fill="url(#h)" opacity=".12"/>')
    s.append(f'<rect x="430" width="8" height="400" fill="{INK}"/>')
    s.append(f'<rect x="1016" width="264" height="400" fill="{acc}"/>')
    s.append(f'<rect x="24" y="24" width="126" height="38" fill="{INK}"/>')
    s.append(mono(87, 49, f'TALK {t["no"]}', 17, PAPER, 700, "middle", 2))
    #body
    bx, bx2 = 470, 986
    room = bx2 - bx
    s.append(mono(bx, 50, SITE["title"].upper(), 15, INK, 700, track=3))
    s.append(mono(bx2, 50, f'NO. {t["no"]} OF {total:02d}', 15, INK, 700, "end", 3))
    s.append(f'<path d="M{bx} 66H{bx2}" stroke="{INK}" stroke-width="3"/>')
    lines = t.get("title_lines")
    if not lines:
        one = min(118, int(118 * room / dispw(t["title"], 118)))
        lines = [t["title"]] if one >= 92 or " " not in t["title"] else split2(t["title"], lambda x: dispw(x, 74))
    if len(lines) == 1:
        size = min(118, int(118 * room / dispw(lines[0], 118)))
        s.append(disp(bx + 5, 186, lines[0], size, acc))
        s.append(disp(bx, 181, lines[0], size, INK))
    else:
        size = min(74, int(74 * room / max(dispw(l, 74) for l in lines)))
        for i, line in enumerate(lines[:2]):
            y = 141 + i * 78
            s.append(disp(bx + 4, y + 4, line, size, acc))
            s.append(disp(bx, y, line, size, INK))
    tag = [t["tagline"]] if len(t["tagline"]) <= 47 else split2(t["tagline"], len)
    tsize = min(18, round(room / (0.6 * max(len(l) for l in tag)), 1))
    for i, line in enumerate(tag):
        s.append(mono(bx, 263 + i * 25, line, tsize, INK, 500))
    s.append(f'<path d="M{bx} 310H{bx2}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="1 7" stroke-linecap="round"/>')
    s.append(mono(bx, 338, "WHEN", 12, INK, 700, track=3, extra=' opacity=".6"'))
    s.append(mono(bx, 364, t["when"], 16, INK, 700))
    s.append(mono(bx + 196, 338, "WHERE", 12, INK, 700, track=3, extra=' opacity=".6"'))
    fit = round((room - 196) / (0.6 * len(t["where"])) - 0.05, 1)
    s.append(mono(bx + 196, 364, t["where"], min(16, fit) if len(t["where"]) <= 30 else min(13.5, fit), INK, 700))
    #stub
    s.append(f'<path d="M1016 24V376" stroke="{PAPER}" stroke-width="3" stroke-dasharray="0 10" stroke-linecap="round"/>')
    s.append(m)
    s.append(disp(1148, 262, t["no"], 96, on, "middle"))
    s.append(mono(1148, 294, t["stubdate"], 17, on, 700, "middle", 2))
    rnd = random.Random(t["id"])
    x, bars = 1066, ""
    while x < 1228:
        w = rnd.choice([2, 2, 3, 5, 7])
        if x + w > 1230: break
        bars += f'<rect x="{x}" y="312" width="{w}" height="30"/>'
        x += w + rnd.choice([3, 4, 6])
    s.append(f'<g fill="{on}">{bars}</g>')
    s.append(mono(1148, 370, "NOTES / CODE / SLIDES", 12, on, 700, "middle", 1.5))
    s.append("</g></svg>")
    out = "\n".join(s) + "\n"
    if t.get("photo"):
        #the photo gets whatever room the drawing leaves
        out = out.replace("@PHOTO@", duotone(t, TICKET_LIMIT - len(out) - 6000))
    if len(out) > TICKET_LIMIT:
        print(f'warning: assets/tickets/{t["id"]}.svg is {len(out) // 1000} KB')
    write(f'assets/tickets/{t["id"]}.svg', out)

def hero(talks):
    L, R = 52, 1228
    shown = talks[-HERO_ROWS:]
    more = len(talks) - len(shown)
    years = sorted({t["d"].year for t in talks})
    span = str(years[0]) if len(years) == 1 else f"{years[0]} / {years[-1]}"
    listing = ", ".join(f'{t["title"]} on {t["long"]}' for t in shown)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1280 634" width="1280" height="634" '
         f'role="img" aria-labelledby="t d" font-family="{MONO}">',
         f'<title id="t">{escape(SITE["title"])} by {escape(SITE["speaker"])}</title>',
         f'<desc id="d">A line-up poster for the talks {escape(SITE["speaker"])} has given. {"Latest" if more else "The line-up"}: {escape(listing)}.</desc>',
         '<style>.disc{mix-blend-mode:multiply;animation:dr 9s ease-in-out infinite alternate}'
         '.d2{animation-delay:-3s}.d3{animation-delay:-6s}'
         '@keyframes dr{from{transform:translate(-5px,3px)}to{transform:translate(5px,-4px)}}'
         '.ring{animation:sp 70s linear infinite;transform-origin:1092px 226px}@keyframes sp{to{transform:rotate(360deg)}}'
         + REDUCED + '</style>',
         f'<defs><pattern id="g" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="{INK}" opacity=".07"/></pattern>'
         '<path id="rp" d="M1092 226m-51 0a51 51 0 1 1 102 0a51 51 0 1 1 -102 0"/></defs>',
         f'<rect width="1280" height="634" rx="14" fill="{PAPER}"/>',
         '<rect width="1280" height="634" rx="14" fill="url(#g)"/>']
    s.append(mono(L, 58, SITE["speaker"].upper(), 16, INK, 700, track=4))
    s.append(mono(640, 58, SITE["place"].upper(), 16, INK, 700, "middle", 4))
    s.append(mono(R, 58, span, 16, INK, 700, "end", 4))
    s.append(f'<path d="M{L} 76H{R}" stroke="{INK}" stroke-width="4"/>')
    #three overprinted discs in the colours of the talks on the bill
    discs = [shown[i % len(shown)]["accent"] for i in range(3)]
    for cls, (cx, cy), col in zip(["disc", "disc d2", "disc d3"], [(1092, 176), (1049, 251), (1135, 251)], discs):
        s.append(f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="86" fill="{col}"/>')
    tsize = min(166, int(166 * 900 / dispw(SITE["title"], 166)))
    s.append(disp(L + 6, 268, SITE["title"], tsize, PALETTE[0], extra=' style="mix-blend-mode:multiply"'))
    s.append(disp(L, 262, SITE["title"], tsize, INK))
    #seal
    s.append(f'<circle cx="1092" cy="226" r="68" fill="{PAPER}"/><circle cx="1092" cy="226" r="68" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    s.append(f'<circle cx="1092" cy="226" r="40" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<g class="ring"><text font-size="12.5" font-weight="700" fill="{INK}" letter-spacing="1.6">'
             f'<textPath href="#rp" xlink:href="#rp" textLength="316" lengthAdjust="spacing">{escape(SITE["seal"])}</textPath></text></g>')
    count = str(len(talks))
    s.append(disp(1092, 240, count, 44 if len(count) == 1 else 38, INK, "middle"))
    s.append(mono(1092, 255, "TALK" if len(talks) == 1 else "TALKS", 9, INK, 700, "middle", 1.5))
    s.append(mono(L, 322, SITE["tagline"], min(19, round(730 / (0.6 * len(SITE["tagline"])), 1)), INK, 500))
    #the bill
    top, rh = 358, 76
    for i, t in enumerate(shown):
        y = top + i * rh
        s.append(f'<path d="M{L} {y}H{R}" stroke="{INK}" stroke-width="{4 if i == 0 else 2}"/>')
        s.append(f'<rect x="{L}" y="{y + 12}" width="168" height="{rh - 22}" fill="{t["accent"]}"/>')
        s.append(disp(L + 84, y + 56, t["short"], 42, t["on"], "middle", 1))
        bw = max(monow(b, 13, 1.5) for b in t["bill"])
        room = R - bw - 28 - (L + 196)
        size = min(44, int(44 * room / dispw(t["title"], 44)))
        s.append(disp(L + 196, y + 56, t["title"], size, INK))
        if len(t["bill"]) == 1:
            s.append(mono(R, y + 46, t["bill"][0], 13, INK, 700, "end", 1.5))
        else:
            s.append(mono(R, y + 35, t["bill"][0], 13, INK, 700, "end", 1.5))
            s.append(mono(R, y + 56, t["bill"][1], 13, INK, 500, "end", 1.5))
    yb = top + HERO_ROWS * rh
    s.append(f'<path d="M{L} {yb}H{R}" stroke="{INK}" stroke-width="4"/>')
    s.append(mono(L, yb + 30, SITE["github"].upper(), 13, INK, 700, track=3))
    if more:
        s.append(mono(640, yb + 30, f'+ {more} EARLIER TALK{"S" if more > 1 else ""} BELOW', 13, INK, 700, "middle", 3))
    #colour bar and registration mark, like the edge of a print sheet
    for i, col in enumerate(discs):
        s.append(f'<rect x="{R - 150 + i * 30}" y="{yb + 17}" width="30" height="16" fill="{col}"/>')
    s.append(f'<rect x="{R - 60}" y="{yb + 17}" width="30" height="16" fill="{INK}"/>')
    s.append(regmark(R - 10, yb + 25, 7, INK, 1.5))
    s.append("</svg>")
    write("assets/banner.svg", "\n".join(s) + "\n")

def header(group, title, accent=None, on=None):
    for theme, fg, bg in (("light", INK, PAPER), ("dark", PAPER, INK)):
        tab = accent or fg
        ton = on if accent else bg
        size = min(56, int(56 * 1000 / dispw(title, 56)))
        d, w = outline(title, size)
        s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 92" width="1280" height="92" role="img" aria-label="{escape(title)}">',
             f'<path d="M10 10H104V34A12 12 0 0 0 104 58V82H10A10 10 0 0 1 0 72V20A10 10 0 0 1 10 10Z" fill="{tab}"/>',
             regmark(50, 46, 11, ton, 2.5),
             f'<path transform="translate(128 67)" d="{d}" fill="{fg}"/>']
        x = 128 + w + 26
        if x < 1200:
            s.append(f'<path d="M{x:.0f} 46H1236" stroke="{fg}" stroke-width="3.5" stroke-dasharray="0 12" stroke-linecap="round" opacity=".55"/>')
        s.append(regmark(1262, 46, 7, fg, 1.5))
        s.append("</svg>")
        write(f"assets/headers/{group}/{slugify(title)}-{theme}.svg", "\n".join(s) + "\n")

def stack(t):
    fs, ch, pad, gap, W = 17, 42, 13, 12, 1280
    cw = fs * 0.6
    rows, cur, x = [], [], 0
    for lab, val in t["stack"]:
        w1 = len(lab) * cw + 2 * pad
        w2 = len(val) * cw + 2 * pad
        if x + w1 + w2 > W - 6 and cur:
            rows.append(cur); cur, x = [], 0
        cur.append((x, w1, w2, lab, val))
        x += w1 + w2 + gap
    rows.append(cur)
    H = len(rows) * ch + (len(rows) - 1) * gap + 4
    label = ", ".join(f"{a} {b}" for a, b in t["stack"])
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
        write(f'assets/stacks/{t["id"]}-{theme}.svg', "\n".join(s) + "\n")

#markdown
def attr(text):
    return escape(text, {'"': "&quot;"})

def pic(src, alt):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{src}-dark.svg">'
            f'<img src="{src}-light.svg" alt="{attr(alt)}" width="100%"></picture>')

def head_md(base, group, title):
    return f'<h2>{pic(f"{base}assets/headers/{group}/{slugify(title)}", title)}</h2>'

OLD_HEAD = re.compile(r'^<h2>(?:<a name="[^"]*"></a>)?<picture>.*?<img [^>]*alt="([^"]*)"[^>]*></picture></h2>$')

def headings(text, base, group, accent=None, on=None):
    #turns every "## Title" line into a header image, and keeps the ones already there in step
    out, fenced = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        title = None
        if not fenced:
            m = re.match(r"^#{2,3} (.+?)\s*$", line)
            o = OLD_HEAD.match(line)
            title = m.group(1) if m else o.group(1).replace("&quot;", '"').replace("&amp;", "&") if o else None
        if title:
            header(group, title, accent, on)
            line = head_md(base, group, title)
        out.append(line)
    return "\n".join(out)

def fill(text, name, body, path):
    a, b = f"<!-- gen:{name}:start -->", f"<!-- gen:{name}:end -->"
    if a not in text or b not in text:
        sys.exit(f"{path}: the markers {a} and {b} are missing")
    i, j = text.index(a) + len(a), text.index(b)
    return text[:i] + "\n" + body.strip("\n") + "\n" + text[j:]

def ticket_alt(t):
    return f'Talk {t["no"]}: {t["title"]}{"" if t["title"].endswith(".") else "."} {t["tagline"]} {t["when_alt"]}, {t["where"]}.'

def rows_md(talks):
    s = "| # | Talk | Event | When | Links |\n|:-:|---|---|---|---|\n"
    for t in talks:
        links = " · ".join(f"[{a}]({b})" for a, b in t.get("links", []))
        s += f'| {t["n"]} | [{t["title"]}](talks/{t["folder"]}/) | {t["where"]} | {t["long"]} | {links} |\n'
    return s

def hub(talks):
    path = os.path.join(ROOT, "README.md")
    text = open(path).read()
    shown = talks[-HERO_ROWS:]
    alt = (f'{SITE["title"]} by {SITE["speaker"]}. A line-up poster: '
           + ", ".join(f'{t["title"]} on {t["long"]}' for t in shown) + ".")
    text = fill(text, "hero", f'<h1 align="center"><img src="assets/banner.svg" alt="{attr(alt)}" width="100%"></h1>', path)
    latest = talks[-HUB_TICKETS:]
    b = ["## The talks", ""]
    for t in latest:
        b += [f'<a href="talks/{t["folder"]}/"><img src="assets/tickets/{t["id"]}.svg" alt="{attr(ticket_alt(t))}" width="100%"></a>', ""]
    note = "Each ticket opens the notes for that talk."
    if len(talks) > len(latest):
        note += f" These are the latest {len(latest)} of {len(talks)}, and every talk is in the list below."
    b += [note, ""]
    years = sorted({t["d"].year for t in talks}, reverse=True)
    for k, y in enumerate(years):
        group = [t for t in talks if t["d"].year == y]
        if len(years) == 1:
            b += [rows_md(group)]
        elif k == 0:
            b += [f"**{y}**", "", rows_md(group)]
        else:
            #older years fold away so the page stays short
            b += ["<details>", f'<summary><b>{y}</b>, {len(group)} talk{"s" if len(group) > 1 else ""}</summary>', "", rows_md(group), "</details>", ""]
    stage = [t for t in talks if t.get("photo")][-3:]
    if stage:
        b += ["## On stage", "", "<table>", "  <tr>"]
        for t in stage:
            cap = f'{t["title"]}, {t.get("host") or t["event"]}, {t["monthyear"]}'
            b.append(f'    <td width="{100 // len(stage)}%" valign="top"><img src="{t["photo"]}" alt="{attr(t.get("photo_alt") or cap)}"><br><sub>{escape(cap)}</sub></td>')
        b += ["  </tr>", "</table>"]
    text = fill(text, "talks", "\n".join(b), path)
    text = headings(text, "", "hub")
    open(path, "w").write(text)

SCAFFOLD = """<!-- gen:top:start -->
<!-- gen:top:end -->

| **Event** | {where} |
|---|---|
| **When** | {when} |

<!-- gen:stack:start -->
<!-- gen:stack:end -->

## Abstract

Write the abstract here.

## Key takeaways

1. First takeaway.

## Materials

- Code:
- Slides:
"""

def page(t):
    path = os.path.join(ROOT, "talks", t["folder"], "README.md")
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(SCAFFOLD.format(where=t["where"], when=t["when_alt"]))
        print(f'made talks/{t["folder"]}/README.md, fill in the prose')
    text = open(path).read()
    base = "../../"
    top = [f'<h1 align="center"><img src="{base}assets/tickets/{t["id"]}.svg" alt="{attr("Talk " + t["no"] + ": " + t["title"] + ", " + t["when_alt"] + ", " + t["where"])}" width="100%"></h1>', ""]
    if t.get("subtitle"):
        top += [f'**{t["subtitle"]}**', ""]
    top += [f"[Back to all talks]({base}README.md)"]
    text = fill(text, "top", "\n".join(top), path)
    body = ""
    if t.get("stack"):
        stack(t)
        alt = "Tech stack: " + ", ".join(f"{a} {b}" for a, b in t["stack"])
        body = f'<p>{pic(f"{base}assets/stacks/" + t["id"], alt)}</p>'
    text = fill(text, "stack", body, path)
    text = headings(text, base, t["id"], t["accent"], t["on"])
    open(path, "w").write(text)

def sweep():
    #drop artwork that no talk or heading asks for any more
    for sub in ("tickets", "headers", "stacks"):
        for d, _, files in os.walk(os.path.join(ASSETS, sub), topdown=False):
            for f in files:
                full = os.path.join(d, f)
                if f.endswith(".svg") and full not in written:
                    os.remove(full)
                    print("removed", os.path.relpath(full, ROOT))
            if not os.listdir(d):
                os.rmdir(d)

SITE, TALKS = load()
hero(TALKS)
for t in TALKS:
    ticket(t, len(TALKS))
    page(t)
hub(TALKS)
sweep()
print(f"{len(TALKS)} talks, {len(written)} files in assets/ up to date")
