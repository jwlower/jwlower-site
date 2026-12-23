"""Free resource: what the lie factor is, with pictures.

Adapted from my Victoria Data Society talk, "Beyond the Lie Factor".
Every chart is drawn below as SVG, using made-up numbers (except Tufte's
fuel economy example, which uses the real ones). Each figure replaces a
<!--FIG:name--> placeholder in BODY.
"""
# How this file works (it follows the same pattern as lesson_fourier.py):
#   1. A few small helpers write SVG pieces: text, panels, and figure frames.
#   2. One function per figure draws it and returns the SVG as a string.
#   3. BODY is the post itself, as one long HTML string.
#   4. At the bottom, each <!--FIG:name--> in BODY is swapped for its drawing.
#
# Most figures come in pairs: a misleading version and an honest one, side by
# side. styles.css stacks the pair on narrow screens so the text stays
# readable on a phone.
import math

# Site colours, the same ones styles.css uses. Yellow marks the misleading
# version of a chart and blue marks the honest one.
Y, B, INK, MUTE, GRID, PANEL = "#FFD600", "#2B7FFF", "#F8F8F2", "#9a9a92", "#333333", "#1c1c1c"
# Lighter and darker versions of each colour, for the pixel-art gems.
Y_LIGHT, Y_DARK = "#FFF0A0", "#C9A800"
B_LIGHT, B_DARK = "#8FBAFF", "#1F5FC4"
FONT = 'font-family="Inter,sans-serif"'
PIXEL = 'font-family="\'Press Start 2P\',ui-monospace,monospace"'
MINUS = "&#8722;"   # a proper minus sign, which is wider than a hyphen


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
# _txt() writes one SVG <text> element. text-anchor says which part of the
# text sits at x: its start, its middle, or its end.
def _txt(x, y, s, size=14, fill=MUTE, anchor="middle", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{s}</text>')


# _tag() writes a small label in the pixel font, like "AXIS STARTS AT 0" at
# the top of each panel.
def _tag(x, y, s, fill):
    return f'<text x="{x}" y="{y}" {PIXEL} font-size="10" fill="{fill}">{s}</text>'


# _svg() wraps drawing parts in an <svg> element. The viewBox sets up a
# coordinate grid w units wide and h units tall, and the browser scales it to
# fit. role="img" plus aria-label gives screen readers a one-sentence
# description, since they can't see the picture.
def _svg(w, h, label, inner, extra=""):
    return f'<svg class="figure" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"{extra}>{inner}</svg>'


# A <figure> is HTML's container for a picture and its caption (<figcaption>).
# _pair() puts two panels side by side; _single() holds one, and "narrow"
# stops a small drawing from being blown up huge on a wide screen.
def _pair(left, right, caption):
    return f'<figure class="fig"><div class="figpair">{left}{right}</div><figcaption>{caption}</figcaption></figure>'


def _single(svg, caption):
    return f'<figure class="fig narrow">{svg}<figcaption>{caption}</figcaption></figure>'


# A horizontal gridline: a solid hairline, one shade off the background.
def _hline(x1, x2, y):
    return f'<rect x="{x1}" y="{y:.1f}" width="{x2 - x1}" height="1" fill="{GRID}"/>'


# pct() turns a fraction into a signed percent string: 0.1 becomes "+10%".
# :.0f means "no digits after the decimal point".
def pct(frac):
    sign = "+" if frac >= 0 else MINUS
    return f"{sign}{abs(frac) * 100:.0f}%"


# The lie factor itself, written once and used by every figure, so the numbers
# printed on the charts are always calculated, never typed in by hand.
def change(old, new):
    return (new - old) / old


def lie_factor(data_old, data_new, shown_old, shown_new):
    return change(shown_old, shown_new) / change(data_old, data_new)


# ---------------------------------------------------------------------------
# Figure: the lie factor ruler
# ---------------------------------------------------------------------------
# A number line from 0 to 2. sx() converts a lie factor into an x position.
# The blue band is Tufte's "close enough" zone, 0.95 to 1.05.
def ruler_svg():
    w, h = 400, 150
    x0, x1, line_y = 30, 370, 78
    sx = lambda v: x0 + v / 2 * (x1 - x0)
    out = [f'<rect x="{sx(1.05):.1f}" y="{line_y - 1}" width="{sx(2) - sx(1.05) + 8:.1f}" height="3" fill="{Y}"/>',
           f'<rect x="{x0}" y="{line_y - 1}" width="{sx(0.95) - x0:.1f}" height="3" fill="{MUTE}"/>',
           # the arrowhead past 2 says "and it keeps going"
           f'<path d="M{x1 + 8} {line_y - 6} L{x1 + 18} {line_y + 0.5} L{x1 + 8} {line_y + 7} Z" fill="{Y}"/>',
           f'<rect x="{sx(0.95):.1f}" y="{line_y - 14}" width="{sx(1.05) - sx(0.95):.1f}" height="28" fill="{B}"/>']
    for v in (0, 0.5, 1, 1.5, 2):
        out.append(f'<rect x="{sx(v) - 1:.1f}" y="{line_y + 16}" width="2" height="6" fill="{MUTE}"/>')
        out.append(_txt(sx(v), line_y + 40, f"{v:g}", size=13))
    out.append(_tag(sx(1) - 30, line_y - 26, "HONEST", B))
    out.append(_txt(sx(0.45), line_y - 18, "plays it down", size=14, fill=INK))
    out.append(_txt(sx(1.55), line_y - 18, "exaggerates", size=14, fill=INK))
    out.append(_txt(sx(1), h - 12, "the honest zone: 0.95 to 1.05", size=13))
    return _svg(w, h, "A number line of lie factors from 0 to 2. A narrow blue band from 0.95 to 1.05 is honest; below it a chart plays the change down, above it the chart exaggerates.",
                "".join(out))


# ---------------------------------------------------------------------------
# Figure: the truncated bar chart (and the interactive version)
# ---------------------------------------------------------------------------
# One panel of the bar chart. `base` is where the y-axis starts. Bar heights
# are measured from that base, which is the whole trick: from a base of 48,
# the values 50 and 55 become bars 2 and 7 units tall.
A, BVAL, AXIS_MAX = 50, 55, 60


def bars_panel(base, colour, tag):
    w, h = 320, 290
    left, right, top, bottom = 56, 300, 64, 226
    sy = lambda v: bottom - (v - base) / (AXIS_MAX - base) * (bottom - top)
    out = [_tag(16, 28, tag, colour)]
    ticks = (base, (base + AXIS_MAX) / 2, AXIS_MAX)
    for t in ticks:
        out.append(_hline(left, right, sy(t)))
        out.append(_txt(left - 10, sy(t) + 5, f"{t:g}", size=13, anchor="end"))
    for x, v, q in ((128, A, "Q1"), (228, BVAL, "Q2")):
        out.append(f'<rect x="{x - 32}" y="{sy(v):.1f}" width="64" height="{bottom - sy(v):.1f}" fill="{colour}"/>')
        out.append(_txt(x, sy(v) - 10, v, size=16, fill=INK, weight=600))
        out.append(_txt(x, bottom + 22, q, size=13))
    lf = lie_factor(A, BVAL, A - base, BVAL - base)
    out.append(_txt(w / 2, h - 14, f"Picture {pct(change(A - base, BVAL - base))} · lie factor {lf:g}", size=15, fill=INK, weight=600))
    label = (f"Bar chart with the y-axis starting at {base}. Bars for 50 and 55. "
             f"The second bar looks {pct(change(A - base, BVAL - base))} bigger, a lie factor of {lf:g}.")
    return _svg(w, h, label, "".join(out))


def truncated_svg():
    return _pair(bars_panel(48, Y, "AXIS STARTS AT 48"), bars_panel(0, B, "AXIS STARTS AT 0"),
                 f"The same two numbers, 50 and 55 (+10%). Start the axis at 48 and the picture grows 250%, a lie factor of 25. Made-up numbers.")


# The interactive version. The SVG is drawn here with the axis at 0, so it
# makes sense even if JavaScript is off. site.js then reads the data-*
# attributes, unhides the slider, and redraws the bars as you drag it.
# The ids (lf-a, lf-lo and so on) are how site.js finds each piece.
def demo_svg():
    w, h = 400, 270
    left, right, top, bottom = 60, 380, 40, 220
    sy = lambda v: bottom - v / AXIS_MAX * (bottom - top)
    out = []
    for name, t in (("lo", 0), ("mid", AXIS_MAX / 2), ("hi", AXIS_MAX)):
        out.append(_hline(left, right, sy(t)))
        out.append(f'<text id="lf-{name}" x="{left - 10}" y="{sy(t) + 5:.1f}" text-anchor="end" {FONT} font-size="15" fill="{MUTE}">{t:g}</text>')
    for key, x, v, q in (("a", 160, A, "Q1"), ("b", 280, BVAL, "Q2")):
        out.append(f'<rect id="lf-{key}" class="bar" x="{x - 36}" y="{sy(v):.1f}" width="72" height="{bottom - sy(v):.1f}" fill="{B}"/>')
        out.append(f'<text id="lf-{key}-val" x="{x}" y="{sy(v) - 10:.1f}" text-anchor="middle" {FONT} font-size="18" font-weight="600" fill="{INK}">{v}</text>')
        out.append(_txt(x, bottom + 26, q, size=15))
    extra = f' data-top="{top}" data-bottom="{bottom}" data-max="{AXIS_MAX}" data-a="{A}" data-b="{BVAL}"'
    svg = _svg(w, h, "Interactive bar chart of 50 and 55. A slider below moves where the y-axis starts.", "".join(out), extra)
    controls = (f'<div class="lf-controls" hidden>'
                f'<label for="lf-base">Y-axis starts at <output id="lf-base-out" for="lf-base">0</output></label>'
                f'<input type="range" id="lf-base" min="0" max="49" step="1" value="0">'
                f'<p class="lf-read" aria-live="polite">Data +10% · Picture +10% · Lie factor 1</p></div>')
    return (f'<figure class="fig narrow lf-demo">{svg}{controls}'
            f'<figcaption>Drag the slider to raise the bottom of the axis. The bars turn yellow once the lie factor leaves the honest zone. Made-up numbers.</figcaption></figure>')


# ---------------------------------------------------------------------------
# Figure: Tufte's fuel economy chart, redrawn as plain bars
# ---------------------------------------------------------------------------
# These are the real numbers from Tufte's book: the standard went from 18 to
# 27.5 miles per gallon, and the chart's lines went from 0.6 to 5.3 inches.
# Both rows start with a bar of the same length (unit), so you can compare
# how much each one GROWS.
def fuel_svg():
    w, h, x0, unit = 400, 250, 24, 32
    rows = [("IN THE DATA", B, 18, 27.5, "18 mpg (1978)", "27.5 mpg (1985)", 30),
            ("IN THE PICTURE", Y, 0.6, 5.3, "0.6 inches", "5.3 inches", 118)]
    out = []
    for tag, col, old, new, l_old, l_new, y in rows:
        out.append(_tag(x0, y, tag, col))
        for i, (v, lab) in enumerate(((old, l_old), (new, l_new))):
            length = unit * v / old
            by = y + 14 + i * 26
            out.append(f'<rect x="{x0}" y="{by}" width="{length:.1f}" height="16" fill="{col}"/>')
            out.append(_txt(x0 + length + 8, by + 13, lab, size=13, fill=INK, anchor="start"))
        out.append(_txt(w - 16, y, pct(change(old, new)), size=15, fill=INK, anchor="end", weight=600))
    lf = lie_factor(18, 27.5, 0.6, 5.3)
    out.append(_txt(w / 2, h - 18, f"783% ÷ 53% = lie factor {lf:.1f}", size=17, fill=INK, weight=700))
    return _svg(w, h, f"Two rows of bars. In the data, fuel economy grows from 18 to 27.5 miles per gallon, up 53 percent. In the chart, the lines grow from 0.6 to 5.3 inches, up 783 percent. Lie factor {lf:.1f}.",
                "".join(out))


# ---------------------------------------------------------------------------
# Figure: scaling a picture in two dimensions
# ---------------------------------------------------------------------------
# A gem in pixel art: each "#" is one square of size u. Doubling u doubles
# the width AND the height, so the area goes up four times.
GEM = ["..#####..",
       ".#######.",
       "#########",
       ".#######.",
       "..#####..",
       "...###...",
       "....#...."]


def _gem(cx, bottom, u, main, light, dark):
    out = []
    top = bottom - len(GEM) * u
    left = cx - len(GEM[0]) * u / 2
    for r, row in enumerate(GEM):
        for c, ch in enumerate(row):
            if ch == "#":
                # the top two rows are the shiny crown; the right side of
                # the bottom half is in shadow
                col = light if r < 2 else (dark if r > 2 and c > 4 else main)
                out.append(f'<rect x="{left + c * u:.1f}" y="{top + r * u:.1f}" width="{u:.1f}" height="{u:.1f}" fill="{col}"/>')
    # crispEdges tells the browser not to blur the edges of each square, which
    # would otherwise leave faint seams between neighbouring pixels.
    return f'<g shape-rendering="crispEdges">{"".join(out)}</g>'


def area_svg():
    w, h, ground = 320, 270, 200
    yellow = (Y, Y_LIGHT, Y_DARK)
    blue = (B, B_LIGHT, B_DARK)
    left = [_tag(16, 28, "SCALED UP", Y),
            _gem(82, ground, 8, *yellow), _gem(224, ground, 16, *yellow),
            _txt(82, ground + 24, "10", size=16, fill=INK, weight=600),
            _txt(224, ground + 24, "20", size=16, fill=INK, weight=600),
            _txt(w / 2, h - 14, f"Area +300% · lie factor {lie_factor(10, 20, 1, 4):g}", size=15, fill=INK, weight=600)]
    # 72 is one gem's width at u = 8 (9 squares of 8), so two gems with an
    # 8-unit gap sit 40 units either side of the centre.
    right = [_tag(16, 28, "ONE GEM PER 10", B),
             _gem(82, ground, 8, *blue), _gem(184, ground, 8, *blue), _gem(264, ground, 8, *blue),
             _txt(82, ground + 24, "10", size=16, fill=INK, weight=600),
             _txt(224, ground + 24, "20", size=16, fill=INK, weight=600),
             _txt(w / 2, h - 14, f"Gems +100% · lie factor {lie_factor(10, 20, 1, 2):g}", size=15, fill=INK, weight=600)]
    return _pair(_svg(w, h, "Left: a value of 10 drawn as a small gem and 20 as a gem twice as tall and twice as wide, so its area is four times bigger. Lie factor 3.", "".join(left)),
                 _svg(w, h, "Right: 10 drawn as one gem and 20 as two gems of the same size. Lie factor 1.", "".join(right)),
                 "The value doubles (+100%). Doubling the gem's height and width quadruples its area (+300%), a lie factor of 3. Counting same-size gems keeps it at 1. Made-up numbers.")


# ---------------------------------------------------------------------------
# Figure: the flipped axis
# ---------------------------------------------------------------------------
# Eight years of a value rising from 20 to 35 (+75%), on an axis from 0 to 40.
# With zero at the top, a value v sits (40 - v) / 40 of the way up the plot,
# so 20 is halfway up and 35 is near the bottom: the line falls 75%.
RISING = [20, 21, 23, 24, 27, 29, 32, 35]


def line_panel(flipped):
    w, h = 320, 290
    left, right, top, bottom = 52, 300, 64, 226
    frac = (lambda v: (40 - v) / 40) if flipped else (lambda v: v / 40)
    sy = lambda v: bottom - frac(v) * (bottom - top)
    sx = lambda i: left + 16 + i * (right - left - 32) / (len(RISING) - 1)
    col = Y if flipped else B
    out = [_tag(16, 28, "ZERO AT THE TOP" if flipped else "ZERO AT THE BOTTOM", col)]
    for t in (0, 20, 40):
        out.append(_hline(left, right, sy(t)))
        out.append(_txt(left - 10, sy(t) + 5, t, size=13, anchor="end"))
    pts = " ".join(f"{sx(i):.1f},{sy(v):.1f}" for i, v in enumerate(RISING))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>')
    for i in (0, len(RISING) - 1):
        v = RISING[i]
        out.append(f'<rect x="{sx(i) - 5:.1f}" y="{sy(v) - 5:.1f}" width="10" height="10" fill="{col}" stroke="{PANEL}" stroke-width="2"/>')
        dy = 22 if flipped else -14
        out.append(_txt(sx(i), sy(v) + dy, v, size=16, fill=INK, weight=600))
    out.append(_txt((left + right) / 2, bottom + 22, "year 1 to year 8", size=13))
    shown = change(frac(RISING[0]), frac(RISING[-1]))
    lf = lie_factor(RISING[0], RISING[-1], frac(RISING[0]), frac(RISING[-1]))
    out.append(_txt(w / 2, h - 14, f"Picture {pct(shown)} · lie factor {lf:g}".replace("-", MINUS), size=15, fill=INK, weight=600))
    label = ("Line chart with zero at the top of the y-axis: the value rises from 20 to 35, but the line falls. Lie factor minus 1."
             if flipped else "Line chart with zero at the bottom: the value rises from 20 to 35 and the line rises. Lie factor 1.")
    return _svg(w, h, label, "".join(out))


def flipped_svg():
    return _pair(line_panel(True), line_panel(False),
                 "The value rises 75%. With zero at the top, the line drops 75%: right size, wrong direction, a lie factor of &#8722;1. Made-up numbers.")


# ---------------------------------------------------------------------------
# Figure: the convenient time window
# ---------------------------------------------------------------------------
# Ten years of monthly sign-ups: a seasonal wave around 100, with no growth at
# all. The wiggle comes from a fixed list of small offsets, so the drawing is
# the same every build. The last six months run from a seasonal low to a high.
def _signups():
    wiggle = [0, 2, -1, 3, -2, 1, -3, 2, 0, -1, 3, -2]
    # sin() peaks when its input is pi/2. Shifting by 1.5 months puts the last
    # month (i = 119) right at the top of the wave.
    return [round(100 + 15 * math.sin(2 * math.pi * (i - 116) / 12) + wiggle[(i * 7) % 12]) for i in range(120)]


def window_panel(values, highlight_from, tag, col, title):
    w, h = 320, 290
    left, right, top, bottom = 52, 300, 70, 226
    n = len(values)
    sx = lambda i: left + 10 + i * (right - left - 20) / (n - 1)
    sy = lambda v: bottom - v / 120 * (bottom - top)
    out = [_tag(16, 28, tag, col), _txt(16, 52, title, size=15, fill=INK, anchor="start", weight=600)]
    for t in (0, 60, 120):
        out.append(_hline(left, right, sy(t)))
        out.append(_txt(left - 10, sy(t) + 5, t, size=13, anchor="end"))
    pts = " ".join(f"{sx(i):.1f},{sy(v):.1f}" for i, v in enumerate(values))
    width = 2.5 if n < 20 else 1.5
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col if n < 20 else B}" stroke-width="{width}"/>')
    if highlight_from is not None:
        hp = " ".join(f"{sx(i):.1f},{sy(values[i]):.1f}" for i in range(highlight_from, n))
        out.append(f'<polyline points="{hp}" fill="none" stroke="{Y}" stroke-width="3"/>')
    return out, sx, sy, w, h, bottom


def window_svg():
    data = _signups()
    last6 = data[-6:]
    rise = change(last6[0], last6[-1])
    out, sx, sy, w, h, bottom = window_panel(last6, None, "LAST 6 MONTHS", Y, f"Sign-ups surge {pct(rise)}!")
    for i in (0, 5):
        out.append(f'<rect x="{sx(i) - 5:.1f}" y="{sy(last6[i]) - 5:.1f}" width="10" height="10" fill="{Y}" stroke="{PANEL}" stroke-width="2"/>')
        out.append(_txt(sx(i), sy(last6[i]) - 14, last6[i], size=16, fill=INK, weight=600))
    out.append(_txt(176, bottom + 22, "6 months", size=13))
    out.append(_txt(160, h - 14, "Lie factor 1", size=15, fill=INK, weight=600))
    left = _svg(w, h, f"Six months of sign-ups rising from {last6[0]} to {last6[-1]}, titled as a surge.", "".join(out))
    out, sx, sy, w, h, bottom = window_panel(data, len(data) - 6, "LAST 10 YEARS", B, "Same data: a normal year")
    out.append(_txt(176, bottom + 22, "10 years", size=13))
    out.append(_txt(160, h - 14, "Lie factor 1", size=15, fill=INK, weight=600))
    right = _svg(w, h, "Ten years of the same sign-ups: a steady seasonal wave around 100 with no growth. The last six months, highlighted, are just this year's upswing.", "".join(out))
    return _pair(left, right,
                 f"Both charts start at zero, so both have a lie factor of 1. The left one starts the clock at a seasonal low; the yellow stretch on the right is the same six months. Made-up numbers.")


# ---------------------------------------------------------------------------
# Figure: the missing denominator
# ---------------------------------------------------------------------------
# Bike thefts in four neighbourhoods. Totals and rates rank them in
# completely different orders, because the neighbourhoods have very
# different populations (in thousands).
HOODS = [("A", 120, 60), ("B", 80, 20), ("C", 45, 15), ("D", 30, 5)]


def hood_panel(values, top_value, tag, col, title, fmt):
    w, h = 320, 290
    left, right, top, bottom = 30, 300, 92, 226
    sy = lambda v: bottom - v / top_value * (bottom - top)
    out = [_tag(16, 28, tag, col), _txt(16, 52, title, size=15, fill=INK, anchor="start", weight=600),
           _hline(left, right, bottom)]
    step = (right - left) / len(values)
    for i, (name, v) in enumerate(values):
        cx = left + step * (i + 0.5)
        out.append(f'<rect x="{cx - 24:.1f}" y="{sy(v):.1f}" width="48" height="{bottom - sy(v):.1f}" fill="{col}"/>')
        out.append(_txt(cx, sy(v) - 10, fmt(v), size=16, fill=INK, weight=600))
        out.append(_txt(cx, bottom + 22, name, size=14))
    return out, w, h


def denominator_svg():
    totals = [(n, t) for n, t, _ in HOODS]
    rates = [(n, t / p) for n, t, p in HOODS]
    worst_total = max(totals, key=lambda r: r[1])[0]
    worst_rate = max(rates, key=lambda r: r[1])[0]
    out, w, h = hood_panel(totals, 130, "TOTAL", Y, "Bike thefts", lambda v: f"{v:g}")
    out.append(_txt(w / 2, h - 14, f"Worst: neighbourhood {worst_total}", size=15, fill=INK, weight=600))
    left = _svg(w, h, "Total bike thefts by neighbourhood: A 120, B 80, C 45, D 30. A looks worst.", "".join(out))
    out, w, h = hood_panel(rates, 6.5, "PER 1,000 PEOPLE", B, "Bike thefts per 1,000 people", lambda v: f"{v:.1f}")
    out.append(_txt(w / 2, h - 14, f"Worst: neighbourhood {worst_rate}", size=15, fill=INK, weight=600))
    right = _svg(w, h, "Bike thefts per 1,000 people: A 2.0, B 4.0, C 3.0, D 6.0. D looks worst and A looks safest.", "".join(out))
    return _pair(left, right,
                 "Same thefts, two denominators. A has the most because it has the most people (60,000, against 5,000 in D). Per person, A is the safest. Made-up numbers.")


# ---------------------------------------------------------------------------
# Figure: same chart, different legend
# ---------------------------------------------------------------------------
# Identical bars in both panels. Only the legend text changes. There are
# deliberately no numbers on this one: it's about the words.
def legend_panel(tag, col, legend):
    w, h = 320, 250
    left, right, top, bottom = 30, 300, 60, 186
    heights = [0.4, 0.65, 0.95]
    out = [_tag(16, 28, tag, col), _hline(left, right, bottom)]
    for i, (frac, year) in enumerate(zip(heights, ("Year 1", "Year 2", "Year 3"))):
        cx = left + 60 + i * 75
        y = bottom - frac * (bottom - top)
        out.append(f'<rect x="{cx - 22}" y="{y:.1f}" width="44" height="{bottom - y:.1f}" fill="{B}"/>')
        out.append(_txt(cx, bottom + 20, year, size=13))
    out.append(f'<rect x="{left + 30}" y="{h - 30}" width="14" height="14" fill="{B}"/>')
    out.append(_txt(left + 52, h - 18, legend, size=16, fill=INK, anchor="start", weight=600))
    return _svg(w, h, f"Three rising bars with the legend: {legend}.", "".join(out))


def legend_svg():
    return _pair(legend_panel("NEUTRAL WORDING", B, "Unvaccinated"),
                 legend_panel("CHARGED WORDING", Y, "Vulnerable children"),
                 "An illustration of the experiment: the bars are identical, and only the legend changes.")


# ---------------------------------------------------------------------------
# The post
# ---------------------------------------------------------------------------
BODY = """
<p class="lede">Some charts shout when the data whispers. Edward Tufte gave us a quick way to measure how loud: the lie factor. Here's what it is, how to calculate it, and the sneakier tricks it can't catch, with lots of pictures, because this is a topic you have to see.</p>

<div class="tldr">
<p class="tag">TL;DR</p>
<ul>
<li><strong>Lie factor</strong> = how much a chart's picture changes ÷ how much the data changes.</li>
<li><strong>1 is honest.</strong> Tufte's rule of thumb: below 0.95 or above 1.05 is a substantial distortion.</li>
<li><strong>Usual suspects:</strong> bar charts that don't start at zero, pictures scaled in two directions, and flipped axes.</li>
<li><strong>It's not the whole story.</strong> A chart can score a perfect 1 and still mislead you with its time window, its denominator, or its words.</li>
</ul>
</div>

<p>Every chart below uses made-up numbers, except Tufte's classic example, so the tricks are easy to see.</p>

<h2>The one-line definition</h2>
<p>In <em>The Visual Display of Quantitative Information</em> (1983), Tufte defines it like this:</p>
<p class="formula"><span class="lhs">Lie factor =</span> <span class="frac"><span>size of effect shown in the graphic</span><span>size of effect in the data</span></span></p>
<p>"Size of effect" means percent change: (new &#8722; old) ÷ old. You measure it twice, once with the numbers and once with a ruler on the picture (bar heights, line lengths, or areas), then divide the first by the second.</p>
<!--FIG:ruler-->
<p>A lie factor of 1 means the picture changes exactly as much as the data. Above 1, the chart exaggerates. Below 1, it plays the change down.</p>

<h2>Worked example: a bar chart that skips zero</h2>
<p>Say sales went from 50 in the first quarter to 55 in the second. That's a 10% increase. Now draw it with the y-axis starting at 48 instead of 0.</p>
<!--FIG:truncated-->
<p>On the left, the bars stick up 2 and 7 units above the axis. The second bar looks three and a half times as tall, a 250% increase. So the lie factor is 250% ÷ 10% = <strong>25</strong>. Every number on that chart is correct, and the picture is still off by a factor of 25.</p>
<p>Bars show amounts with their length, so a bar chart needs its zero. (Line charts are a different story, which I'll get to below.)</p>

<h3>Try it yourself</h3>
<p>Drag the slider to move where the y-axis starts. The data never changes: it's 50 and 55 the whole time.</p>
<!--FIG:demo-->
<p>Notice how fast it runs away. Raise the floor to 45 and the lie factor is already 10. At 49, it's 50.</p>

<h2>The classic: a lie factor of 14.8</h2>
<p>Tufte's most famous example is a 1978 <em>New York Times</em> chart of fuel economy standards for US cars. The standard went from 18 miles per gallon in 1978 to 27.5 in 1985, an increase of 53%. The chart showed those years as lines across a highway that grew from 0.6 inches to 5.3 inches long, an increase of 783%. Here are the same numbers as plain bars:</p>
<!--FIG:fuel-->
<p>783 ÷ 53 = 14.8. The chart stretched the change almost fifteen times over.</p>
<details class="answers">
<summary>Nerd corner: why not just divide the ratios?</summary>
<p>You could compare growth ratios instead. The picture grew 8.8 times (5.3 ÷ 0.6) and the data grew 1.53 times (27.5 ÷ 18), which gives 5.8. Tufte's definition uses percent changes, which gives 14.8. Both say "badly exaggerated," but the percent version climbs much faster for big distortions. People <a href="https://www.edwardtufte.com/notebook/computing-lie-factor-by-dividing-percentages/">have debated this on Tufte's own forum</a>. Use his version so your numbers match everyone else's, and say which one you used.</p>
</details>

<h2>Other ways to get a lie factor that isn't 1</h2>
<h3>Scale a picture in two directions</h3>
<p>Swapping bars for icons is fun, until the icon grows in height and width at the same time. Double the value, double both sides, and the area goes up four times.</p>
<!--FIG:area-->
<p>The value went up 100%, and the area went up 300%, so the lie factor is 3. Draw the gems as 3D objects and the volume goes up eight times, for a lie factor of 7. The fix: keep icons the same size and change how many there are.</p>

<h3>Flip the axis</h3>
<p>Put zero at the top of the y-axis, and a rising number draws a falling line. The size of the change is right, but the direction is backwards. The picture changes by &#8722;75% while the data changes by +75%, so the lie factor is &#8722;1.</p>
<!--FIG:flipped-->
<p>This one is often an accident, like a copied style or a misread setting. But readers form a first impression before they check the axis, and here the first impression is wrong.</p>
<p>A lie factor below 1 is rarer. It happens when a chart plays a change down, for example when the axis starts below zero, or when a log scale shows up unannounced in a chart for a general audience.</p>

<h2>What the lie factor can't catch</h2>
<p>Here's the catch: the lie factor only checks whether the picture matches the numbers on it. It can't tell you whether those were the right numbers to show. Every chart in this section has a lie factor of exactly 1.</p>

<h3>The convenient time window</h3>
<!--FIG:window-->
<p>Start the clock at the bottom of a seasonal dip, and almost anything is "surging." Ask yourself: would a different start date change the story?</p>

<h3>The missing denominator</h3>
<!--FIG:denominator-->
<p>Big places have more of everything. Totals answer "where is there the most?", and rates answer "where is it most likely?" A chart that uses one to answer the other misleads, even when every bar is drawn perfectly.</p>

<h3>Mismatched baselines</h3>
<p>"Groceries up 20% since January 2021" next to "wages up 4% since last September" invites you to compare two numbers that started counting at different times. Put them on the same start date, or don't put them side by side.</p>

<h3>The words around the chart</h3>
<p>Titles, labels, and annotations do a lot of the persuading. During my degree, I ran a directed studies project on exactly this: people saw the same chart of kindergarten vaccination data, with only the legend wording changed, from "unvaccinated" to "vulnerable children."</p>
<!--FIG:legend-->
<p>With 98 responses, the wording alone made a significant difference in 12 of the 42 cases I analysed. The paper was rejected 4 to 1. The idea aged annoyingly well.</p>

<h2>Warning labels don't fix it</h2>
<p>You might think a little "axis doesn't start at zero" note solves the truncation problem. Research says it mostly doesn't. In <a href="https://arxiv.org/abs/1907.02035">"Truncating the Y-Axis: Threat or Menace?"</a> (CHI 2020), Correll, Bertini, and Franconeri found that truncated axes made differences feel bigger across chart designs, even when people knew about the truncation and read the numbers correctly.</p>
<p>They also don't recommend a blanket "always start at zero" rule. Bars show amounts with length, so they need zero. A line chart is usually about the shape of a trend, and forcing it to start at zero can flatten a change that genuinely matters. Their advice is to pick a scale that fits the size of the effects you actually need to show.</p>
<p>And truncation is just one trick. A 2022 study by <a href="https://arxiv.org/abs/2204.09548">Lo and colleagues</a> coded over a thousand real-world charts that had been reported as misleading and found 74 different types of issues.</p>

<h2>Six questions before you publish a chart</h2>
<ul class="check">
<li><strong>Does the picture's change match the data's change?</strong> That's the lie factor.</li>
<li><strong>Does the denominator match the story?</strong> Totals, rates, per person, or share.</li>
<li><strong>Would a different start date change the conclusion?</strong></li>
<li><strong>Are the groups really comparable?</strong> Same start date, same units, same kind of thing.</li>
<li><strong>Is uncertainty visible where it matters?</strong> A tiny difference inside the noise isn't news.</li>
<li><strong>If I argued the opposite, could I use the same chart?</strong> If so, the chart isn't proving your point.</li>
</ul>

<h2>Calculate it in a few lines of Python</h2>
<pre><code>def change(old, new):
    return (new - old) / old

def lie_factor(data_old, data_new, shown_old, shown_new):
    # Tufte's lie factor: change in the picture / change in the data
    return change(shown_old, shown_new) / change(data_old, data_new)

# The bar chart above: data 50 to 55, bars 2 to 7 units tall
print(lie_factor(50, 55, 2, 7))                    # 25.0

# Tufte's fuel economy chart: 18 to 27.5 mpg, lines 0.6 to 5.3 inches
print(round(lie_factor(18, 27.5, 0.6, 5.3), 1))   # 14.8</code></pre>
<p>Every number on the charts in this post comes from those same two functions, in <a href="https://github.com/jwlower/jwlower-site/blob/main/build/lesson_lie_factor.py">this site's code</a>.</p>

<h2>The short version</h2>
<p>Data doesn't lie to people. People lie to people. And sometimes Excel just helps. Check the lie factor, then check the window, the denominator, and the words, and try not to be that person.</p>

<p class="note">This post is the short version of a talk I built for the Victoria Data Society, "Beyond the Lie Factor." Free to share and adapt. If you'd like a second pair of eyes on a dashboard or report before it goes out, <a href="../../consulting/">that's the kind of thing I help with</a>.</p>
"""

# Swap each placeholder for its drawing. The dictionary maps placeholder
# names to the functions that draw them (no brackets: we store the functions
# themselves, then call each one with _fn()).
FIGS = {"ruler": lambda: _single(ruler_svg(), "Lie factors near 1 are honest. Tufte treats anything outside 0.95 to 1.05 as a substantial distortion."),
        "truncated": truncated_svg, "demo": demo_svg,
        "fuel": lambda: _single(fuel_svg(), "Tufte's numbers, redrawn as bars. Both rows start with the same length so you can compare how much each grows."),
        "area": area_svg, "flipped": flipped_svg, "window": window_svg,
        "denominator": denominator_svg, "legend": legend_svg}
for _name, _fn in FIGS.items():
    BODY = BODY.replace(f"<!--FIG:{_name}-->", _fn())
