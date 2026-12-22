import math, random

Y, B, INK, MUTE, DOT = "#FFD600", "#2B7FFF", "#F8F8F2", "#9a9a92", "#77776f"
PX = 'font-family="\'Press Start 2P\',ui-monospace,monospace"'

def _step_line(cols, color, thick, t0, dt):
    """cols: list of (x, y) snapped. Draw a continuous stepped pixel line, revealed left to right."""
    out = []
    prev = cols[0][1]
    for i, (x, y) in enumerate(cols):
        top, bot = min(prev, y), max(prev, y) + thick
        out.append(f'<rect class="px" style="animation-delay:{t0+i*dt:.2f}s" x="{x}" y="{top}" width="10" height="{bot-top}" fill="{color}"/>')
        prev = y
    return "".join(out)

def data_svg():
    rnd = random.Random(11)
    snap = lambda v: int(round(v / 10.0)) * 10
    trend = lambda x: 330 - 200 * ((x - 40) / 470) ** 1.7
    xs = list(range(40, 511, 10))
    ax = 420; ay = snap(trend(ax))
    dots = []
    for i, x in enumerate(xs * 2):
        if rnd.random() < .3:
            continue
        y = snap(trend(x) + rnd.gauss(0, 30))
        y = max(110, min(340, y))
        if abs(y - snap(trend(x))) < 12:
            continue
        if ax - 90 < x < ax + 100 and y < ay - 10:
            continue
        dots.append((x + 1, y + 1, f'<rect class="px" style="animation-delay:{.05+rnd.random()*.45:.2f}s" x="{x+1}" y="{y+1}" width="8" height="8" fill="{DOT}"/>'))
    line = _step_line([(x, snap(trend(x))) for x in xs], Y, 8, .6, .025)
    # "The answer": a detection-style box around one point on the signal, with its label
    # tab sitting on the box, the way a computer vision model marks what it found.
    cx, cy = ax + 5, ay + 4                      # centre of the line pixel at x = ax
    bx, by, bw = cx - 23, cy - 23, 46            # box, 2 px blue border
    tw, th = 146, 22                             # label tab, flush with the box's right edge
    tx, ty = bx + bw - tw, by - th
    clear = lambda x, y: not (bx - 6 < x + 8 and x < bx + bw + 6 and ty - 6 < y + 8 and y < by + bw + 6)
    dots = [d for x, y, d in dots if clear(x, y)]
    return f'''<svg class="art" viewBox="0 0 560 420" role="img" aria-label="Pixel art: scattered grey data points with a yellow trend line through them and one point marked as the answer">
<text x="30" y="46" {PX} font-size="13" fill="{MUTE}">YOUR DATA</text>
<rect x="428" y="33" width="13" height="13" fill="{Y}"/><text x="448" y="46" {PX} font-size="13" fill="{MUTE}">SIGNAL</text>
<rect x="30" y="370" width="500" height="2" fill="#3a3a3a"/>
<rect x="30" y="80" width="2" height="292" fill="#3a3a3a"/>
{"".join(dots)}
{line}
<g class="art-pop" style="animation-delay:2s">
<rect x="{bx}" y="{by}" width="{bw}" height="2" fill="{B}"/><rect x="{bx}" y="{by+bw-2}" width="{bw}" height="2" fill="{B}"/>
<rect x="{bx}" y="{by}" width="2" height="{bw}" fill="{B}"/><rect x="{bx+bw-2}" y="{by}" width="2" height="{bw}" fill="{B}"/>
<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="{B}"/>
<text x="{tx+9}" y="{ty+16}" {PX} font-size="11.5" fill="#141414">THE ANSWER</text>
<rect class="blink" x="{tx+tw-15}" y="{ty+5}" width="6" height="12" fill="#141414"/>
</g>
</svg>'''

def wave_svg():
    snap = lambda v: int(round(v / 6.0)) * 6
    comps = [(1, 44), (3, 22), (7, 11)]
    cols = []
    for i in range(0, 39):
        x = 30 + i * 6
        t = i / 38 * 2 * math.pi
        cols.append((x, snap(210 - sum(a * math.sin(f * t) for f, a in comps))))
    # 6px-wide stepped line
    out, prev = [], cols[0][1]
    for i, (x, y) in enumerate(cols):
        top, bot = min(prev, y), max(prev, y) + 6
        out.append(f'<rect class="px" style="animation-delay:{.2+i*.03:.2f}s" x="{x}" y="{top}" width="6" height="{bot-top}" fill="{INK}"/>')
        prev = y
    wave = "".join(out)
    base = 330
    bars = []
    for j, (f, a) in enumerate(comps):
        x = 330 + j * 66
        n = round(a / 2.2)
        col = Y if j == 0 else B
        op = 1 if j < 2 else .7
        for k in range(n):
            bars.append(f'<rect class="px" style="animation-delay:{1.5+j*.12+k*.035:.2f}s" x="{x}" y="{base-8-k*8}" width="40" height="6" fill="{col}" opacity="{op}"/>')
        bars.append(f'<text x="{x+20}" y="{base+30}" text-anchor="middle" {PX} font-size="11" fill="{MUTE}">{f}HZ</text>')
    head = "".join(f'<rect x="{290+k*6}" y="{192+k*4}" width="6" height="{36-k*8}"/>' for k in range(5))
    arrow = f'<g class="art-pop" style="animation-delay:1.35s" fill="{Y}"><rect x="266" y="206" width="24" height="8"/>{head}</g>'
    return f'''<svg class="art" viewBox="0 0 560 420" role="img" aria-label="Pixel art: a wavy signal on the left and the stacked bars of the three frequencies it is made of on the right">
<text x="30" y="52" {PX} font-size="17" fill="{INK}">x(t)</text>
<text x="30" y="76" {PX} font-size="10" fill="{MUTE}">WHAT YOU MEASURE</text>
<text x="330" y="52" {PX} font-size="17" fill="{INK}">X(f)</text>
<text x="330" y="76" {PX} font-size="10" fill="{MUTE}">WHAT IT IS MADE OF</text>
<rect x="30" y="213" width="232" height="2" fill="#333"/>
{wave}
{arrow}
<rect x="320" y="{base}" width="210" height="2" fill="#3a3a3a"/>
{"".join(bars)}
</svg>'''


# ---------------------------------------------------------------------------
# Home hero: "finding the diamonds in the rough", a looping three-scene story.
#   1. a scatter plot finds its trend line, and the diamonds pop out on it
#   2. a detector boxes items on a shelf, and its hits and misses fill a confusion matrix
#   3. a big table gets three rows picked out, and they distil into three key points
# Each scene is a <g class="sc"> that fades in and out on an 18 s loop (styles.css);
# pieces inside a scene use class "pl" and pop in at their own delay.
LOOP, SCENE = 18, 6
GREY2, LINE = "#5f5f59", "#3a3a3a"

def _gem(cx, cy, delay, u=3):
    """A pixel diamond (flat crown, pointed pavilion), 10u wide, on a dark halo so it reads on the line."""
    rows = [(6, INK), (10, INK), (7, B), (4, B), (1, B)]          # widths in units, each row 2u tall
    top = cy - 5 * u
    halo = "".join(f'<rect x="{cx - w * u / 2 - u:g}" y="{top - u + i * 2 * u}" width="{w * u + 2 * u}" height="{4 * u if i in (0, 4) else 2 * u}" fill="#1c1c1c"/>'
                   for i, (w, c) in enumerate(rows))
    parts = "".join(f'<rect x="{cx - w * u / 2:g}" y="{top + i * 2 * u}" width="{w * u}" height="{2 * u}" fill="{c}"/>' for i, (w, c) in enumerate(rows))
    shine = (f'<rect x="{cx - 3 * u:g}" y="{top + u}" width="{2 * u}" height="{u}" fill="#ffffff"/>'
             f'<rect x="{cx - u / 2:g}" y="{top + 4 * u}" width="{u}" height="{4 * u}" fill="#1f5fcc"/>')
    return f'<g class="pl" style="animation-delay:{delay:.2f}s">{halo}{parts}{shine}</g>'

def _box(x, y, w, h, color, delay, dashed=False):
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    return (f'<rect class="pl" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'fill="none" stroke="{color}" stroke-width="2"{dash}/>')

def _caption(text, n, s):
    pip = f'<rect x="{458 + n * 20}" y="34" width="12" height="12" fill="{Y}"/>'
    return f'{pip}<text x="30" y="404" {PX} font-size="13" fill="{MUTE}">{text}</text>'

def diamonds_svg():
    out = []
    # ---- scene 1: scatter, trend line, diamonds ----
    s = 0
    rnd = random.Random(11)
    snap = lambda v: int(round(v / 10.0)) * 10
    trend = lambda x: 330 - 200 * ((x - 40) / 470) ** 1.7
    xs = list(range(40, 511, 10))
    gems_x = [150, 320, 470]
    dots = []
    for x in xs * 2:
        if rnd.random() < .3:
            continue
        y = snap(trend(x) + rnd.gauss(0, 30))
        y = max(110, min(340, y))
        if abs(y - snap(trend(x))) < 12 or any(abs(x - g) < 22 and abs(y - snap(trend(g))) < 26 for g in gems_x):
            continue
        dots.append(f'<rect class="pl" style="animation-delay:{s + .1 + rnd.random() * .5:.2f}s" x="{x+1}" y="{y+1}" width="8" height="8" fill="{DOT}"/>')
    line, prev = [], snap(trend(xs[0]))
    for i, x in enumerate(xs):
        y = snap(trend(x)); top, bot = min(prev, y), max(prev, y) + 8
        line.append(f'<rect class="pl" style="animation-delay:{s + .8 + i * .025:.2f}s" x="{x}" y="{top}" width="10" height="{bot - top}" fill="{Y}"/>')
        prev = y
    gems = "".join(_gem(g + 5, snap(trend(g)) + 4, s + 2.4 + k * .35) for k, g in enumerate(gems_x))
    out.append(f'''<g class="sc sc1" style="animation-delay:{s}s">
<rect x="30" y="370" width="500" height="2" fill="{LINE}"/><rect x="30" y="80" width="2" height="292" fill="{LINE}"/>
{"".join(dots)}{"".join(line)}{gems}
{_caption("01 FIND THE SIGNAL", 0, s)}
</g>''')

    # ---- scene 2: shelf detections, then a confusion matrix ----
    s = SCENE
    shelf = [f'<rect x="30" y="90" width="6" height="246" fill="{LINE}"/>', f'<rect x="278" y="90" width="6" height="246" fill="{LINE}"/>',
             f'<rect x="30" y="210" width="254" height="6" fill="{LINE}"/>', f'<rect x="30" y="330" width="254" height="6" fill="{LINE}"/>']
    # (x, width, height, is_target) standing on each shelf; light grey items are what we're looking for
    rows = [(210, [(44, 30, 56, 1), (84, 26, 40, 0), (120, 34, 64, 1), (164, 24, 30, 0), (196, 30, 50, 1), (234, 38, 44, 0)]),
            (330, [(44, 36, 48, 0), (90, 26, 62, 1), (126, 30, 36, 0), (166, 28, 54, 1), (200, 32, 42, 0), (240, 30, 58, 1)])]
    items, boxes, t = [], [], s + .7
    for base, row in rows:
        for j, (x, w, h, target) in enumerate(row):
            col = DOT if target else GREY2
            items.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{col}"/>'
                         f'<rect x="{x}" y="{base - h + h // 3}" width="{w}" height="5" fill="#4a4a46"/>')
            missed = base == 330 and j == 5          # one target the detector misses (false negative)
            false_hit = base == 210 and j == 3       # one wrong box (false positive)
            if target and not missed:
                boxes.append(_box(x - 4, base - h - 4, w + 8, h + 6, B, t)); t += .18
            if false_hit:
                boxes.append(_box(x - 4, base - h - 4, w + 8, h + 6, Y, s + 2.0))
            if missed:
                boxes.append(_box(x - 4, base - h - 4, w + 8, h + 6, Y, s + 2.2, dashed=True))
    mx, my, cw, ch, g = 364, 136, 81, 72, 4
    cells = [(0, 0, "5", Y, "#141414"), (1, 0, "1", "#2a2a2a", INK), (0, 1, "1", "#2a2a2a", INK), (1, 1, "5", B, "#141414")]
    matrix = [f'<text x="{mx + cw + g // 2}" y="102" text-anchor="middle" {PX} font-size="11" fill="{MUTE}">PREDICTED</text>',
              f'<text x="{mx + cw // 2}" y="124" text-anchor="middle" {PX} font-size="11" fill="{MUTE}">YES</text>',
              f'<text x="{mx + cw + g + cw // 2}" y="124" text-anchor="middle" {PX} font-size="11" fill="{MUTE}">NO</text>',
              f'<text x="{mx - 10}" y="{my + ch // 2 + 4}" text-anchor="end" {PX} font-size="11" fill="{MUTE}">YES</text>',
              f'<text x="{mx - 10}" y="{my + ch + g + ch // 2 + 4}" text-anchor="end" {PX} font-size="11" fill="{MUTE}">NO</text>',
              f'<text x="{mx - 52}" y="{my + ch + g // 2}" text-anchor="middle" transform="rotate(-90 {mx - 52} {my + ch + g // 2})" {PX} font-size="11" fill="{MUTE}">ACTUAL</text>']
    head = f'<g class="pl" style="animation-delay:{s + 2.6:.2f}s">{"".join(matrix)}</g>'
    for k, (c, r, n, bg, fg) in enumerate(cells):
        x, y = mx + c * (cw + g), my + r * (ch + g)
        head += (f'<g class="pl" style="animation-delay:{s + 2.9 + k * .2:.2f}s"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{bg}"/>'
                 f'<text x="{x + cw // 2}" y="{y + ch // 2 + 11}" text-anchor="middle" {PX} font-size="22" fill="{fg}">{n}</text></g>')
    head += f'<g class="pl" style="animation-delay:{s + 3.9:.2f}s"><text x="{mx + cw + g // 2}" y="{my + 2 * ch + g + 30}" text-anchor="middle" {PX} font-size="12" fill="{INK}">10 OF 12 RIGHT</text></g>'
    out.append(f'''<g class="sc sc2" style="animation-delay:{s}s">
{"".join(shelf)}{"".join(items)}{"".join(boxes)}{head}
{_caption("02 DETECT AND CHECK", 1, s)}
</g>''')

    # ---- scene 3: a big table distilled to three key points ----
    s = 2 * SCENE
    rnd = random.Random(5)
    tx, ty, rh, cols, cwid = 30, 84, 15, 5, 44
    picks = {3: 0, 9: 1, 13: 2}
    table = []
    for i in range(17):
        cells_ = []
        for c in range(cols):
            w = cwid - 8 if i == 0 else int(cwid * (.35 + .55 * rnd.random()))
            fill = INK if i == 0 else (GREY2 if i % 2 else DOT)
            cells_.append(f'<rect x="{tx + c * cwid}" y="{ty + i * rh}" width="{w}" height="7" fill="{fill}"/>')
        table.append(f'<g class="pl" style="animation-delay:{s + .15 + i * .05:.2f}s">{"".join(cells_)}</g>')
    marks = "".join(f'<rect class="pl" style="animation-delay:{s + 1.7 + k * .25:.2f}s" x="{tx - 6}" y="{ty + i * rh - 4}" width="{cols * cwid + 4}" height="15" fill="none" stroke="{Y}" stroke-width="2"/>'
                    for i, k in picks.items())
    arrow = (f'<g class="pl" style="animation-delay:{s + 2.6:.2f}s"><rect x="262" y="208" width="22" height="8" fill="{Y}"/>'
             f'<rect x="284" y="200" width="8" height="24" fill="{Y}"/><rect x="292" y="204" width="6" height="16" fill="{Y}"/><rect x="298" y="208" width="4" height="8" fill="{Y}"/></g>')
    points = ""
    for k, label in enumerate(["THE TREND", "THE OUTLIERS", "NEXT STEPS"]):
        y = 150 + k * 62
        points += _gem(332, y, s + 3.0 + k * .35)
        points += f'<g class="pl" style="animation-delay:{s + 3.1 + k * .35:.2f}s"><text x="360" y="{y + 7}" {PX} font-size="13" fill="{INK}">{label}</text></g>'
    out.append(f'''<g class="sc sc3" style="animation-delay:{s}s">
{"".join(table)}{marks}{arrow}{points}
{_caption("03 DISTIL WHAT MATTERS", 2, s)}
</g>''')

    pips = "".join(f'<rect x="{458 + n * 20}" y="34" width="12" height="12" fill="{LINE}"/>' for n in range(3))
    return f'''<svg class="art diamonds" viewBox="0 0 560 420" role="img" aria-label="Pixel art in three scenes: a trend line found in scattered data with diamonds on it, detection boxes on shelf items summed up in a confusion matrix, and a large table distilled to three key points">
{pips}
{"".join(out)}
</svg>'''
