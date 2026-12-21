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
        dots.append(f'<rect class="px" style="animation-delay:{.05+rnd.random()*.45:.2f}s" x="{x+1}" y="{y+1}" width="8" height="8" fill="{DOT}"/>')
    line = _step_line([(x, snap(trend(x))) for x in xs], Y, 8, .6, .025)
    lx = ax - 80
    return f'''<svg class="art" viewBox="0 0 560 420" role="img" aria-label="Pixel art: scattered grey data points with a yellow trend line through them and one point marked as the answer">
<text x="30" y="46" {PX} font-size="13" fill="{MUTE}">YOUR DATA</text>
<rect x="428" y="33" width="13" height="13" fill="{Y}"/><text x="448" y="46" {PX} font-size="13" fill="{MUTE}">SIGNAL</text>
<rect x="30" y="370" width="500" height="2" fill="#3a3a3a"/>
<rect x="30" y="80" width="2" height="292" fill="#3a3a3a"/>
{"".join(dots)}
{line}
<g class="art-pop" style="animation-delay:2s">
<rect x="{ax-6}" y="{ay-6}" width="22" height="22" fill="{B}"/>
<rect x="{ax-10}" y="{ay-10}" width="22" height="22" fill="{Y}"/>
<rect x="{lx+4}" y="{ay-72}" width="150" height="40" fill="{B}"/>
<rect x="{lx}" y="{ay-76}" width="150" height="40" fill="#141414" stroke="{Y}" stroke-width="2"/>
<text x="{lx+12}" y="{ay-50}" {PX} font-size="11.5" fill="{INK}">THE ANSWER</text>
<rect class="blink" x="{lx+134}" y="{ay-62}" width="6" height="12" fill="{Y}"/>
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
