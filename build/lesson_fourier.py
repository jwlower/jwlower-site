"""Free resource: a two-session Fourier transform lesson plan.

Built from real tutoring sessions, with every student detail removed.
The body is a raw string, so LaTeX is written with single backslashes.
Figures are generated below and dropped in where the body says
<!--FIG:name-->.
"""
# How this file works: BODY (near the bottom) is the lesson plan as one long
# HTML string. The five functions below draw its figures as SVG, a text format
# for pictures, using nothing but math and string formatting. At the very end,
# each <!--FIG:name--> placeholder in BODY is swapped for its finished drawing.
import math

# Pixel-theme colours
# Colours as hex codes (#RRGGBB: red, green and blue, each from 00 to FF),
# assigned five at a time with tuple unpacking.
Y, B, INK, MUTE, GRID = "#FFD600", "#2B7FFF", "#F8F8F2", "#9a9a92", "#3a3a3a"
FONT = 'font-family="Inter,sans-serif"'


# A leading underscore in a name is a convention meaning "only meant for use
# inside this file". _txt() writes one SVG <text> element. {x:.1f} is format
# syntax for "show this number with one digit after the decimal point", which
# keeps the SVG short. Default arguments (size=13 and so on) can be skipped.
def _txt(x, y, s, size=13, fill=MUTE, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{fill}">{s}</text>'


# _svg() wraps finished drawing parts in an <svg> element. The viewBox sets up
# a coordinate grid w units wide and h units tall; the browser then scales the
# whole drawing to fit the page. role="img" and aria-label give screen readers
# a sentence describing the picture.
def _svg(w, h, label, inner):
    return f'<svg class="figure" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{inner}</svg>'


# _axes() draws an x axis and a y axis as thin rectangles, plus their labels.
# pad is the empty margin around the plot. // is integer (floor) division.
def _axes(w, h, pad, label_x, label_y):
    return (f'<rect x="{pad}" y="{h - pad}" width="{w - 2 * pad}" height="2" fill="{GRID}"/>'
            f'<rect x="{pad}" y="{pad // 2}" width="2" height="{h - pad - pad // 2}" fill="{GRID}"/>'
            + _txt(w - pad, h - pad - 10, label_x, anchor="end")
            + _txt(pad + 8, pad // 2 + 12, label_y, anchor="start"))


# The key trick in every figure: converting MATH coordinates into SCREEN
# coordinates. sx turns a frequency k into an x position, and sy turns an
# amplitude a into a y position. SVG's y axis points DOWN (y = 0 is the top),
# so bigger amplitudes need SMALLER y values. That's why sy subtracts.
# amps.get(k, 0.0) looks up k's amplitude, or gives 0.0 if k isn't in amps.
def spectrum_svg():
    """Magnitude spectrum of sin(2 pi t) + 0.5 sin(2 pi 3t) + 0.25 sin(2 pi 7t)."""
    w, h, pad = 640, 260, 40
    amps = {1: 1.0, 3: 0.5, 7: 0.25}
    kmax = 12
    sx = lambda k: pad + 20 + k * ((w - 2 * pad - 40) / kmax)
    sy = lambda a: h - pad - a * (h - 2 * pad - 20)
    out = []
    for k in range(kmax + 1):
        a, x = amps.get(k, 0.0), sx(k)
        if a:
            col = Y if k == 1 else B
            out.append(f'<line x1="{x:.1f}" y1="{h - pad}" x2="{x:.1f}" y2="{sy(a):.1f}" stroke="{col}" stroke-width="5"/>'
                       f'<rect x="{x - 6:.1f}" y="{sy(a) - 6:.1f}" width="12" height="12" fill="{col}"/>'
                       + _txt(x, sy(a) - 14, f"{a:g}", fill=INK))
        out.append(_txt(x, h - pad + 20, k, size=12))
    return _svg(w, h + 10, "Spectrum with three spikes: height 1 at 1 hertz, 0.5 at 3 hertz and 0.25 at 7 hertz",
                _axes(w, h, pad, "frequency (Hz)", "amplitude") + "".join(out))


# A square wave's Fourier series is (4/pi) * (sin t + sin 3t / 3 + sin 5t / 5 + ...),
# using only odd harmonics. range(1, 2 * terms, 2) produces exactly those odd
# numbers: 1, 3, 5, ... We evaluate the sum at 801 points from 0 to 4*pi and
# join them into one <polyline>, an SVG shape that connects points in order.
# Notice how adding terms makes the curve hug the square shape more closely.
def square_wave_svg():
    """Partial Fourier sums of a square wave: 1, 3 and 15 terms."""
    w, h, pad = 640, 300, 40
    sx = lambda t: pad + (t / (4 * math.pi)) * (w - 2 * pad)
    sy = lambda v: (h - pad) / 2 + 4 - v * ((h - 2 * pad) / 2.8)
    series = [(1, MUTE, "1 term"), (3, B, "3 terms"), (15, Y, "15 terms")]
    out = []
    for i in range(4):
        v = 1 if i % 2 == 0 else -1
        out.append(f'<line x1="{sx(i * math.pi):.1f}" y1="{sy(v):.1f}" x2="{sx((i + 1) * math.pi):.1f}" y2="{sy(v):.1f}" '
                   f'stroke="#555" stroke-width="2" stroke-dasharray="6 5"/>')
    for terms, col, _ in series:
        pts = []
        for i in range(801):
            t = 4 * math.pi * i / 800
            v = sum(4 / math.pi * math.sin(k * t) / k for k in range(1, 2 * terms, 2))
            pts.append(f"{sx(t):.1f},{sy(v):.1f}")
        out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.5"/>')
    for j, (_, c, lab) in enumerate(series):
        out.append(f'<rect x="{pad + 20 + j * 120}" y="{h - 14}" width="14" height="4" fill="{c}"/>'
                   + _txt(pad + 40 + j * 120, h - 8, lab, fill=INK, anchor="start"))
    return _svg(w, h + 10, "A square wave approximated by 1, 3 and 15 sine terms; more terms hug the square shape more closely",
                _axes(w, h - 20, pad, "t", "x(t)") + "".join(out))


# X(w) = 2 sin(w) / w is the transform of a pulse of width 2. At w = 0 the
# formula would divide by zero, so that one point uses the limit value, 2.
# abs(om) < 1e-9 means "om is zero, allowing for tiny rounding errors".
# Labels like &#960; are HTML character codes: 960 is the Greek letter pi.
def sinc_svg():
    """X(w) = 2 sin(w)/w, the transform of a width-2 rectangular pulse."""
    w, h, pad = 640, 280, 36
    wmax = 4 * math.pi
    sx = lambda om: w / 2 + om / wmax * (w / 2 - pad)
    y0 = h - pad - 0.5 * (h - 2 * pad) / 2.6
    sy = lambda v: y0 - v * ((h - 2 * pad) / 2.6)
    out = [f'<rect x="{pad}" y="{y0:.1f}" width="{w - 2 * pad}" height="2" fill="{GRID}"/>',
           f'<rect x="{w / 2 - 1:.1f}" y="{pad / 2:.1f}" width="2" height="{h - pad - pad / 2:.1f}" fill="{GRID}"/>']
    pts = []
    for i in range(801):
        om = -wmax + 2 * wmax * i / 800
        v = 2.0 if abs(om) < 1e-9 else 2 * math.sin(om) / om
        pts.append(f"{sx(om):.1f},{sy(v):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{Y}" stroke-width="3"/>')
    for n, lab in [(-3, "&#8722;3&#960;"), (-2, "&#8722;2&#960;"), (-1, "&#8722;&#960;"), (1, "&#960;"), (2, "2&#960;"), (3, "3&#960;")]:
        x = sx(n * math.pi)
        out.append(f'<rect x="{x - 4:.1f}" y="{y0 - 3:.1f}" width="8" height="8" fill="{B}"/>' + _txt(x, y0 + 24, lab, size=12))
    out.append(_txt(w / 2 + 62, sy(1.75), "X(0) = 2, the area", fill=INK, anchor="start"))
    out.append(_txt(w - pad, y0 - 12, "&#969;", anchor="end"))
    out.append(_txt(w / 2 - 10, pad / 2 + 12, "X(&#969;)", anchor="end"))
    return _svg(w, h, "A sinc-shaped curve: a tall central lobe of height 2 at zero frequency, smaller ripples either side, and zeros at every multiple of pi",
                "".join(out))


# An ideal low-pass filter keeps frequencies with |w| <= 4 (the shaded box)
# and removes the rest. The input cos(2t) has spectral lines at +2 and -2,
# inside the box, so they pass. cos(6t) has lines at +6 and -6, outside, so
# they're crossed out. The red crosses are just two diagonal lines each.
def lowpass_svg():
    """Ideal low-pass filter |w| <= 4 with input lines at +-2 (kept) and +-6 (removed)."""
    w, h, pad = 640, 270, 36
    sx = lambda om: w / 2 + om / 8.5 * (w / 2 - pad)
    base = h - pad - 20
    sy = lambda v: base - v * (h - 2 * pad - 50)
    out = [f'<rect x="{sx(-4):.1f}" y="{sy(1):.1f}" width="{sx(4) - sx(-4):.1f}" height="{base - sy(1):.1f}" '
           f'fill="rgba(255,214,0,.10)" stroke="{Y}" stroke-width="2.5"/>',
           _txt(w / 2, sy(1) - 10, "H(&#969;) = 1 in the passband, |&#969;| &#8804; 4", fill=Y),
           f'<rect x="{pad}" y="{base}" width="{w - 2 * pad}" height="2" fill="{GRID}"/>']
    for om in (-2, 2):
        x = sx(om)
        out.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{sy(.62):.1f}" stroke="{B}" stroke-width="5"/>'
                   f'<rect x="{x - 6:.1f}" y="{sy(.62) - 6:.1f}" width="12" height="12" fill="{B}"/>')
    for om in (-6, 6):
        x = sx(om)
        out.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{sy(.62):.1f}" stroke="{MUTE}" stroke-width="4" stroke-dasharray="5 5"/>'
                   f'<line x1="{x - 9:.1f}" y1="{sy(.62) - 9:.1f}" x2="{x + 9:.1f}" y2="{sy(.62) + 9:.1f}" stroke="#ff5c5c" stroke-width="3"/>'
                   f'<line x1="{x - 9:.1f}" y1="{sy(.62) + 9:.1f}" x2="{x + 9:.1f}" y2="{sy(.62) - 9:.1f}" stroke="#ff5c5c" stroke-width="3"/>')
    for om in range(-8, 9, 2):
        out.append(_txt(sx(om), base + 20, str(om).replace("-", "&#8722;"), size=12))
    out.append(_txt(w - pad, base - 8, "&#969;", anchor="end"))
    out.append(f'<rect x="{pad + 10}" y="{h - 14}" width="14" height="4" fill="{B}"/>' + _txt(pad + 30, h - 8, "cos(2t): lines at &#177;2, kept", fill=INK, anchor="start"))
    out.append(f'<rect x="{w / 2 + 30:.0f}" y="{h - 14}" width="14" height="4" fill="{MUTE}"/>' + _txt(w / 2 + 50, h - 8, "cos(6t): lines at &#177;6, removed", fill=INK, anchor="start"))
    return _svg(w, h, "An ideal low-pass filter passband from minus 4 to 4. The spectral lines of cos 2t at plus and minus 2 sit inside and pass; the lines of cos 6t at plus and minus 6 sit outside and are removed",
                "".join(out))


# The s-plane for the Laplace transform: the horizontal axis is sigma (growth
# or decay) and the vertical axis is j*omega (frequency). The pole at s = -3 is
# drawn as a cross, and the region of convergence, Re(s) > -3, is shaded.
# Because that region includes the vertical axis, the Fourier transform exists.
def splane_svg():
    """s-plane: pole at s = -3, ROC Re(s) > -3 shaded."""
    w, h = 640, 300
    cx, cy, unit = 380, 150, 40
    sx = lambda s: cx + s * unit
    out = [f'<rect x="{sx(-3):.1f}" y="14" width="{w - 20 - sx(-3):.1f}" height="{h - 28}" fill="rgba(43,127,255,.16)"/>',
           f'<line x1="{sx(-3):.1f}" y1="14" x2="{sx(-3):.1f}" y2="{h - 14}" stroke="{B}" stroke-width="2.5" stroke-dasharray="7 6"/>',
           f'<rect x="20" y="{cy}" width="{w - 40}" height="2" fill="{GRID}"/>',
           f'<rect x="{cx - 1}" y="14" width="2" height="{h - 28}" fill="{Y}"/>',
           _txt(cx + 10, 32, "j&#969; axis: this line is the Fourier transform", fill=Y, anchor="start"),
           _txt(w - 26, cy - 10, "&#963;", anchor="end"),
           _txt(sx(-3) + 12, h - 26, "ROC: Re(s) &gt; &#8722;3", fill=INK, anchor="start")]
    px = sx(-3)
    out.append(f'<line x1="{px - 10:.1f}" y1="{cy - 9}" x2="{px + 10:.1f}" y2="{cy + 11}" stroke="#ff5c5c" stroke-width="4"/>'
               f'<line x1="{px - 10:.1f}" y1="{cy + 11}" x2="{px + 10:.1f}" y2="{cy - 9}" stroke="#ff5c5c" stroke-width="4"/>'
               + _txt(px - 16, cy - 16, "pole at s = &#8722;3", fill=INK, anchor="end"))
    for s in (-6, -5, -4, -2, -1, 1, 2, 3, 4, 5):
        out.append(_txt(sx(s), cy + 20, str(s).replace("-", "&#8722;"), size=11))
    return _svg(w, h, "The s-plane with a pole at s equals minus 3. Everything to the right of the line real part of s equals minus 3 is shaded as the region of convergence, and it contains the imaginary axis",
                "".join(out))


# The lesson plan itself. The r in front makes this a "raw string": Python
# leaves backslashes alone, so LaTeX like \omega stays exactly as written
# instead of being read as an escape sequence (in a normal string, \t means a
# tab). The \( ... \) and $$ ... $$ markers are turned into equations in the
# browser by KaTeX.
BODY = r"""
<p class="lede">This plan comes from real one-on-one sessions I've tutored for a second-year signals and systems course. The goal was never speed. It was getting a student from "I can sort of do the integral" to "I know which tool this problem wants, and I can say what the answer means." It's free to use, copy, and adapt. Every student detail has been taken out: the examples are textbook-standard, and the "student" is whoever is sitting across from you.</p>

<h2>At a glance</h2>
<table>
<thead><tr><th>Item</th><th>Detail</th></tr></thead>
<tbody>
<tr><td>Length</td><td>Two one-hour sessions, plus an optional coding extension</td></tr>
<tr><td>Level</td><td>Second-year signals and systems, after Fourier series and before the Laplace transform</td></tr>
<tr><td>Prerequisites</td><td>Complex numbers and Euler's formula, basic integration, and sine and cosine</td></tr>
<tr><td>You need</td><td>A whiteboard (shared, if online), the glossary at the bottom of this page, and Python with NumPy for the extension</td></tr>
<tr><td>Success check</td><td>The student can explain what \(X(\omega)\), \(H(\omega)\), and \(X(s)\) mean in plain English</td></tr>
</tbody>
</table>

<h2>How the two sessions fit</h2>
<table>
<thead><tr><th>Session</th><th>Focus</th><th>The one sentence to remember</th></tr></thead>
<tbody>
<tr><td>1</td><td>What the transform is, and computing it from the definition</td><td>"The transform measures how much each frequency is in the signal."</td></tr>
<tr><td>2</td><td>Properties, LTI systems, periodic signals, and a preview of Laplace</td><td>"Convolution becomes multiplication."</td></tr>
</tbody>
</table>

<h2>Lines worth reusing</h2>
<p>These come up again and again in both sessions. They keep the student doing the thinking:</p>
<ul>
<li>"Before we calculate anything, what type of problem is this?"</li>
<li>"Tell me the plain-English meaning first, then we'll write the math."</li>
<li>"Does this change magnitude, phase, frequency location, or time location?"</li>
<li>"Let's sanity-check at \(\omega = 0\)."</li>
<li>"This isn't new-new. It's the same Fourier idea, used on systems."</li>
</ul>

<h2 class="session">Session 1: what the transform is</h2>

<table>
<thead><tr><th>Time</th><th>Segment</th><th>What happens</th></tr></thead>
<tbody>
<tr><td>0 to 10 min</td><td>Diagnostic</td><td>Three quick questions to find where understanding stops</td></tr>
<tr><td>10 to 20 min</td><td>The big idea</td><td>A signal is a recipe of frequencies; the transform reads the recipe</td></tr>
<tr><td>20 to 30 min</td><td>From series to transform</td><td>Why the transform exists, and its two formulas</td></tr>
<tr><td>30 to 55 min</td><td>Compute from the definition</td><td>Three worked examples: one-sided exponential, rectangular pulse, two-sided exponential</td></tr>
<tr><td>55 to 60 min</td><td>Wrap-up</td><td>Sanity check, hand over the glossary, and assign Parts A and B</td></tr>
</tbody>
</table>

<h3>1. Diagnostic (10 min)</h3>
<p>Ask these, and listen more than you talk:</p>
<ol>
<li>What is \(e^{j\theta}\) in terms of sine and cosine? <em>(Checks Euler's formula. Everything rests on it.)</em></li>
<li>If I add a 2 Hz sine and a 5 Hz sine, what frequencies are in the result? <em>(Checks the core idea.)</em></li>
<li>When you see \(x(t)\) and \(X(\omega)\), what's the difference? <em>(Reveals whether the notation itself is the obstacle. Often it is.)</em></li>
</ol>
<p>If question 1 is shaky, spend five minutes on Euler's formula before going on. If question 3 is shaky, open the glossary now and read the first few entries together.</p>

<h3>2. The big idea (10 min)</h3>
<p>Start with a picture, not a formula. Draw a wobbly signal and say: "This is a smoothie. The Fourier transform tells you the recipe: how much of each frequency went in."</p>
<p>Then build one on the board:</p>
$$x(t) = \sin(2\pi t) + 0.5\,\sin(2\pi \cdot 3t) + 0.25\,\sin(2\pi \cdot 7t)$$
<p>Ask for its recipe. Most students answer by inspection: 1 Hz with amplitude 1, 3 Hz with 0.5, and 7 Hz with 0.25. That <em>is</em> the spectrum:</p>
<!--FIG:spectrum-->
<p>Two notation points to make now, because they cause trouble later. First, \(x(t)\) is the signal over time, and \(X(\omega)\) is the same signal described by frequency; capital X is not a new signal. Second, this course uses angular frequency \(\omega\) in radians per second, related to ordinary frequency by \(\omega = 2\pi f\).</p>

<h3>3. From series to transform (10 min)</h3>
<p>Recall Fourier series. A periodic signal is a sum of harmonics at \(0, \pm\omega_0, \pm 2\omega_0, \dots\), with \(\omega_0 = 2\pi/T\). Show the square wave being rebuilt from sines:</p>
<!--FIG:square-->
<p>Then ask: "What happens to the harmonics if the period gets longer and longer?" They crowd together. In the limit, the signal never repeats, the separate spikes merge into a continuous spectrum, and the sum becomes an integral. That's the transform:</p>
$$\underbrace{X(\omega) = \int_{-\infty}^{\infty} x(t)\, e^{-j\omega t}\, dt}_{\text{forward (analysis): time to frequency}} \qquad \underbrace{x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(\omega)\, e^{j\omega t}\, d\omega}_{\text{inverse (synthesis): frequency to time}}$$
<p><strong>Point out the three classic mistakes:</strong> the wrong sign in the exponent (forward is negative), a missing \(1/2\pi\) on the inverse, and integrating over the wrong variable.</p>
<p><strong>Plain-English reading:</strong> the forward integral compares \(x(t)\) against a complex sinusoid at frequency \(\omega\) and adds up the match over all time. A strong match means a large \(X(\omega)\).</p>

<h3>4. Compute from the definition (25 min)</h3>
<p>Three examples, each teaching one calculus move. Have the student drive; you only prompt.</p>

<h4>Example 1: one-sided exponential, \(x(t) = e^{-2t}u(t)\)</h4>
<p><strong>Move: let the unit step set the limits.</strong> Since \(u(t)\) is 0 before \(t = 0\), the integral starts at 0. Combine exponents, \(e^{-2t}e^{-j\omega t} = e^{-(2+j\omega)t}\), then integrate:</p>
$$X(\omega) = \int_0^\infty e^{-(2+j\omega)t}\, dt = \frac{1}{2 + j\omega}, \qquad |X(\omega)| = \frac{1}{\sqrt{4 + \omega^2}}$$
<p>Ask why it converges. The real part 2 makes the exponential die out. This is the pair \(e^{-at}u(t) \leftrightarrow 1/(a+j\omega)\) for \(a &gt; 0\), and it's worth memorizing.</p>

<h4>Example 2: rectangular pulse, \(x(t) = 1\) for \(|t| \le 1\), else 0</h4>
<p><strong>Move: Euler's formula to tidy the result.</strong> The limits are just \(-1\) to \(1\):</p>
$$X(\omega) = \int_{-1}^{1} e^{-j\omega t}\, dt = \frac{e^{j\omega} - e^{-j\omega}}{j\omega} = \frac{2\sin\omega}{\omega}$$
<p>At \(\omega = 0\), this looks like \(0/0\), so use the limit \(\sin\omega/\omega \to 1\) and get \(X(0) = 2\). The zeros sit wherever \(\sin\omega = 0\) except the origin, so at \(\omega = n\pi\), \(n \ne 0\):</p>
<!--FIG:sinc-->
<p>Then ask: "What happens if the pulse gets <em>shorter</em>?" The spectrum gets <em>wider</em>. Sharp, short features need lots of high frequencies. That trade-off shows up everywhere, from radio to image compression.</p>

<h4>Example 3: two-sided exponential, \(x(t) = e^{-|t|}\)</h4>
<p><strong>Move: split the integral where the formula changes.</strong> The absolute value flips at \(t = 0\):</p>
$$X(\omega) = \int_{-\infty}^{0} e^{(1-j\omega)t}\, dt + \int_{0}^{\infty} e^{-(1+j\omega)t}\, dt = \frac{1}{1-j\omega} + \frac{1}{1+j\omega} = \frac{2}{1+\omega^2}$$
<p>Point out that the answer is real and even. That's no accident: \(x(t)\) is real and even too.</p>

<h3>5. Wrap-up (5 min)</h3>
<p>Teach the single most useful sanity check: set \(\omega = 0\). Then \(e^{-j\omega t} = 1\), so \(X(0) = \int x(t)\,dt\), the area under the signal. Check it against all three examples (areas \(1/2\), \(2\), and \(2\)). Hand over the glossary and assign Parts A and B of the practice set.</p>

<h2 class="session">Session 2: properties, systems, and what comes next</h2>
<p>Open by saying what today is for: make last session feel automatic, then connect it to the next big ideas in the course. You won't cover everything. The goal is to make the next few topics feel less random.</p>

<table>
<thead><tr><th>Time</th><th>Segment</th><th>What happens</th></tr></thead>
<tbody>
<tr><td>0 to 10 min</td><td>Warm-up</td><td>Both formulas from memory, and what \(X(0)\) means</td></tr>
<tr><td>10 to 25 min</td><td>Property decision tree</td><td>Recognize the pattern before doing any algebra</td></tr>
<tr><td>25 to 40 min</td><td>LTI systems</td><td>Convolution becomes multiplication; a worked filter example</td></tr>
<tr><td>40 to 50 min</td><td>Periodic signals</td><td>Spectral lines, and where series meets transform</td></tr>
<tr><td>50 to 60 min</td><td>Why Laplace is next</td><td>\(s = \sigma + j\omega\), the region of convergence, and poles</td></tr>
</tbody>
</table>

<h3>1. Warm-up (10 min)</h3>
<p>Ask the student to write both transform formulas from memory, then answer three quick questions:</p>
<ul>
<li>Forward transform: time to frequency, or frequency to time? <em>(Time to frequency.)</em></li>
<li>What sign does the forward exponent have? <em>(Negative.)</em></li>
<li>What does \(X(0)\) equal? <em>(The area under \(x(t)\), because \(e^0 = 1\).)</em></li>
</ul>
<p>Also ask: "What's one thing from last time that still feels fuzzy?" Use the answer to decide where to slow down today.</p>

<h3>2. The property decision tree (15 min)</h3>
<p>This is an exam strategy segment. Most problems here are pattern recognition first and algebra second. Before calculating, ask: <strong>what changed compared with a signal I already know?</strong></p>
<table>
<thead><tr><th>If you see...</th><th>Use</th><th>Result</th></tr></thead>
<tbody>
<tr><td>\(a\,x_1(t) + b\,x_2(t)\)</td><td>Linearity</td><td>\(a\,X_1(\omega) + b\,X_2(\omega)\)</td></tr>
<tr><td>\(x(t - t_0)\)</td><td>Time shift</td><td>\(e^{-j\omega t_0} X(\omega)\)</td></tr>
<tr><td>\(e^{j\omega_0 t}\, x(t)\)</td><td>Frequency shift</td><td>\(X(\omega - \omega_0)\)</td></tr>
<tr><td>\(x(at)\)</td><td>Time scaling</td><td>\(\frac{1}{|a|} X(\omega/a)\)</td></tr>
<tr><td>\(\frac{dx}{dt}\)</td><td>Differentiation</td><td>\(j\omega\, X(\omega)\)</td></tr>
<tr><td>\(x(t) * h(t)\)</td><td>Convolution</td><td>\(X(\omega)\, H(\omega)\)</td></tr>
</tbody>
</table>
<p>Rapid-fire drill: \(x(t-3)\)? \(e^{j5t}x(t)\)? \(dx/dt\)? The student names the property out loud before writing anything.</p>
<p><strong>Point out:</strong> a time shift multiplies by \(e^{-j\omega t_0}\), which has magnitude 1. So a delay changes only phase, never magnitude. This is a favourite true-or-false question.</p>

<h3>3. LTI systems in the frequency domain (15 min)</h3>
<p>This is why engineers love the Fourier transform. In time, an LTI system's output is the input convolved with the impulse response. In frequency, the same relationship is just multiplication:</p>
$$y(t) = x(t) * h(t) \quad \Longleftrightarrow \quad Y(\omega) = X(\omega)\, H(\omega)$$
<p>\(H(\omega)\), the frequency response, says what the system does to each frequency. Where \(H = 0\), a frequency is removed; where \(|H|\) is small, it's weakened; a phase angle shifts it. <strong>Mental model:</strong> \(H(\omega)\) is an equalizer, with one knob for every frequency.</p>

<h4>Worked example: ideal low-pass filter</h4>
<p>The filter keeps \(|\omega| \le 4\). The input is \(x(t) = \cos(2t) + \cos(6t)\). Each cosine lives at a pair of lines, \(\pm\omega_0\), so check which pairs land in the passband:</p>
<!--FIG:lowpass-->
<p>\(\cos(2t)\) has lines at \(\pm 2\), inside, so it passes. \(\cos(6t)\) has lines at \(\pm 6\), outside, so it's removed. The output is \(y(t) = \cos(2t)\).</p>
<p><strong>Follow-up:</strong> "What if the cutoff were 8?" Both pass, so \(y(t) = \cos(2t) + \cos(6t)\).</p>

<h3>4. Periodic signals and spectral lines (10 min)</h3>
<p>A pure cosine has energy at exactly two frequencies:</p>
$$\cos(\omega_0 t) \;\leftrightarrow\; \pi\left[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\right]$$
<p>The deltas aren't ordinary functions. They mark ideal spikes. Two lines instead of one because a real cosine is built from a positive and a negative complex exponential.</p>
<p>This is where Fourier series and transform meet. A periodic signal repeats forever, so it doesn't have finite energy, and its transform isn't a smooth curve. It's a set of lines at the harmonics, with heights set by the series coefficients:</p>
$$x(t) = \sum_k c_k\, e^{jk\omega_0 t} \quad \Longrightarrow \quad X(\omega) = \sum_k 2\pi c_k\, \delta(\omega - k\omega_0)$$
<p><strong>Rule of thumb:</strong> periodic in time means discrete lines in frequency; a one-off pulse means a continuous spectrum.</p>

<h3>5. Why the Laplace transform is next (10 min)</h3>
<p>Fourier uses \(e^{-j\omega t}\). Laplace uses \(e^{-st}\) with \(s = \sigma + j\omega\). The \(j\omega\) part is still frequency; the new \(\sigma\) part handles growth and decay. That makes Laplace more flexible for signals that start at \(t = 0\), for differential equations, and for stability.</p>
<p><strong>The region of convergence, the non-scary version.</strong> It's just the set of \(s\) values where the integral actually works. For example,</p>
$$\mathcal{L}\{e^{-3t}u(t)\} = \int_0^\infty e^{-(s+3)t}\, dt = \frac{1}{s+3}, \qquad \text{ROC: } \operatorname{Re}(s) &gt; -3$$
<!--FIG:splane-->
<p>The ROC includes the \(j\omega\) axis, so setting \(s = j\omega\) gives back the Fourier transform, \(1/(3 + j\omega)\). That's the bridge: when the ROC contains the imaginary axis, the Fourier transform is the Laplace transform evaluated along it.</p>
<p>Close with the big picture. For systems, Laplace gives \(Y(s) = X(s)H(s)\), where \(H(s)\) is the <strong>transfer function</strong>. Differentiation becomes algebra, so differential equations get easier. And the <strong>poles</strong> (where the denominator is zero) predict behaviour: for a causal system, poles in the left half-plane mean decay and stability; a pole in the right half-plane means growth.</p>

<h2>Optional extension: see it in code (15 min)</h2>
<p>For a student who learns by doing, this makes the spectrum in session 1 tangible. Have them type it rather than paste it; typing makes them read every line.</p>
<pre><code>import numpy as np
import matplotlib.pyplot as plt

fs = 64                      # samples per second
t = np.arange(fs) / fs       # one second of time
x = (np.sin(2*np.pi*1*t)
     + 0.5*np.sin(2*np.pi*3*t)
     + 0.25*np.sin(2*np.pi*7*t))

X = np.fft.fft(x)
freqs = np.fft.fftfreq(len(x), d=1/fs)
amplitude = 2 * np.abs(X) / len(x)   # scale so a sine of amplitude A shows as A

half = len(x) // 2                    # keep the positive frequencies
plt.stem(freqs[:half], amplitude[:half])
plt.xlabel("frequency (Hz)")
plt.ylabel("amplitude")
plt.show()</code></pre>
<p>The plot shows spikes of 1, 0.5, and 0.25 at 1, 3, and 7 Hz, matching the recipe from session 1. Ask them to change an amplitude, predict the new plot, and then run it. Then show aliasing in two lines:</p>
<pre><code>t = np.arange(20) / 10
print(np.allclose(np.sin(2*np.pi*7*t), -np.sin(2*np.pi*3*t)))   # True</code></pre>
<p>Sampled at only 10 per second, a 7 Hz sine is indistinguishable from a flipped 3 Hz one. To capture frequency \(f\), sample faster than \(2f\).</p>

<h2>Practice set</h2>
<p>Before each problem, the student says what type it is: definition, property, filter, periodic spectrum, or Laplace bridge. Once the type is named, the math is much less intimidating. The goal is correct setup and clear explanation, not speed.</p>

<h3>Part A: concepts (no computation)</h3>
<ol>
<li>Write both Fourier transform equations from memory, and say in a sentence what each one does.</li>
<li>Give three differences between Fourier series and the Fourier transform: the kind of signal, the shape of the spectrum, and how the signal is rebuilt.</li>
<li>True or false, with a one-sentence reason: (a) a time shift changes \(|X(\omega)|\); (b) if \(x(t)\) is real, \(|X(\omega)|\) is even; (c) a shorter pulse has a narrower spectrum.</li>
</ol>
<h3>Part B: compute from the definition</h3>
<ol start="4">
<li>Find the transform of \(x(t) = e^{-4t}u(t)\), then check your answer using \(X(0)\).</li>
<li>Find the transform of a rectangular pulse equal to 1 for \(|t| \le 2\) and 0 otherwise. Where are its zeros?</li>
<li>Find the transform of \(x(t) = e^{-2|t|}\).</li>
</ol>
<h3>Part C: properties only (no integrating)</h3>
<ol start="7">
<li>Given \(e^{-2t}u(t) \leftrightarrow 1/(2 + j\omega)\), find the transforms of (a) \(e^{-2(t-3)}u(t-3)\), (b) \(e^{j5t}e^{-2t}u(t)\), and (c) \(e^{-6t}u(t)\) using time scaling.</li>
<li>Express the transform of \(y(t) = \frac{dx}{dt} + 4x(t)\) in terms of \(X(\omega)\).</li>
</ol>
<h3>Part D: systems and spectra</h3>
<ol start="9">
<li>An LTI system has \(h(t) = e^{-t}u(t)\) and input \(x(t) = e^{-3t}u(t)\). Write \(Y(\omega)\), split it with partial fractions, and find \(y(t)\).</li>
<li>An ideal low-pass filter keeps \(|\omega| \le 3\). The input is \(\cos(t) + \cos(5t)\). What is the output?</li>
<li>Where are the spectral lines of \(\cos(8t)\)?</li>
</ol>
<h3>Part E: the Laplace bridge</h3>
<ol start="12">
<li>Find \(\mathcal{L}\{e^{-5t}u(t)\}\) and its ROC. Does the Fourier transform exist? If so, what is it?</li>
<li>Where is the pole of \(H(s) = 1/(s+2)\), and is the causal system stable?</li>
</ol>

<details class="answers"><summary>Show answers</summary>
<ol>
<li>\(X(\omega) = \int x(t)e^{-j\omega t}dt\) takes a signal from time to frequency; \(x(t) = \frac{1}{2\pi}\int X(\omega)e^{j\omega t}d\omega\) rebuilds it from its frequencies.</li>
<li>Series: periodic signals, discrete lines at harmonics, rebuilt by a sum. Transform: aperiodic signals, a continuous spectrum, rebuilt by an integral.</li>
<li>(a) False: \(|e^{-j\omega t_0}| = 1\), so only phase changes. (b) True: for real signals \(X(-\omega) = X(\omega)^*\). (c) False: shorter in time means wider in frequency.</li>
<li>\(X(\omega) = 1/(4 + j\omega)\). Check: \(X(0) = 1/4\), and the area under \(e^{-4t}u(t)\) is \(1/4\).</li>
<li>\(X(\omega) = 2\sin(2\omega)/\omega\), with \(X(0) = 4\). Zeros at \(\omega = n\pi/2\), \(n \ne 0\).</li>
<li>Split at 0: \(\frac{1}{2 - j\omega} + \frac{1}{2 + j\omega} = \frac{4}{4 + \omega^2}\).</li>
<li>(a) \(e^{-j3\omega}/(2 + j\omega)\). (b) \(1/(2 + j(\omega - 5))\). (c) \(e^{-6t}u(t)\) is \(x(3t)\), so \(\frac13 \cdot \frac{1}{2 + j\omega/3} = \frac{1}{6 + j\omega}\).</li>
<li>\(Y(\omega) = (4 + j\omega)X(\omega)\).</li>
<li>\(Y(\omega) = \frac{1}{(1 + j\omega)(3 + j\omega)} = \frac{1/2}{1 + j\omega} - \frac{1/2}{3 + j\omega}\), so \(y(t) = \tfrac12\left(e^{-t} - e^{-3t}\right)u(t)\).</li>
<li>\(\cos(t)\) has lines at \(\pm 1\) and passes; \(\cos(5t)\) at \(\pm 5\) is removed. \(y(t) = \cos(t)\).</li>
<li>At \(\omega = +8\) and \(\omega = -8\) rad/s.</li>
<li>\(1/(s+5)\), ROC \(\operatorname{Re}(s) &gt; -5\). The ROC contains the \(j\omega\) axis, so the Fourier transform exists: \(1/(5 + j\omega)\).</li>
<li>\(s = -2\). It's in the left half-plane, so the response decays and the system is stable.</li>
</ol>
</details>

<h2>Common sticking points</h2>
<ul>
<li><strong>"Why complex exponentials?"</strong> One \(e^{j\omega t}\) carries both a cosine and a sine, so amplitude <em>and</em> phase come out in one number. Complex numbers are bookkeeping here, not something fake.</li>
<li><strong>"What are negative frequencies?"</strong> For a real signal they mirror the positive ones. They make the math symmetric; they aren't a separate physical thing.</li>
<li><strong>"I keep integrating when I shouldn't."</strong> If the problem hands you a known pair and asks about a shift, scaling, derivative, or convolution, it wants the property table, not the integral.</li>
<li><strong>"My integral won't converge."</strong> Check the limits. A \(u(t)\) means start at 0; an \(|t|\) means split at 0; and you need a decaying exponential to land on a finite answer.</li>
</ul>

<details class="answers"><summary>Glossary: the jargon, decoded</summary>
<p>Read it once in order, then use it as a reference while working problems. The goal isn't memorizing; it's taking the mystery out of the notation.</p>
<table>
<thead><tr><th>Term</th><th>Plain meaning</th></tr></thead>
<tbody>
<tr><td>Signal, \(x(t)\)</td><td>A quantity that changes over time. The brackets mean "as a function of", not multiplication.</td></tr>
<tr><td>Time / frequency domain</td><td>Two views of the same signal: "what is its value at time \(t\)?" versus "how much of frequency \(\omega\) is in it?"</td></tr>
<tr><td>\(\omega\) versus \(f\)</td><td>Angular frequency in rad/s versus cycles per second (Hz). \(\omega = 2\pi f\), because one cycle is \(2\pi\) radians.</td></tr>
<tr><td>\(j\)</td><td>\(\sqrt{-1}\). Engineers use \(j\) because \(i\) usually means current.</td></tr>
<tr><td>Euler's formula</td><td>\(e^{j\theta} = \cos\theta + j\sin\theta\). The link between exponentials and oscillation.</td></tr>
<tr><td>Periodic / aperiodic</td><td>Repeats forever (\(x(t+T) = x(t)\)) versus a one-off event like a pulse or a decay.</td></tr>
<tr><td>Fundamental, harmonic</td><td>\(\omega_0 = 2\pi/T\) is the base frequency of a periodic signal; harmonics are its integer multiples.</td></tr>
<tr><td>Finite energy</td><td>\(\int |x(t)|^2 dt\) is finite: the signal dies away or ends. Periodic signals don't have it.</td></tr>
<tr><td>Spectrum</td><td>The frequency-domain picture: discrete lines for periodic signals, a continuous curve for aperiodic ones.</td></tr>
<tr><td>Magnitude and phase</td><td>\(|X(\omega)|\) is how much of a frequency is present; the angle of \(X(\omega)\) is its timing shift.</td></tr>
<tr><td>Unit step, \(u(t)\)</td><td>0 before \(t = 0\), 1 after. It switches a signal on, and moves the integral's lower limit to 0.</td></tr>
<tr><td>Sinc shape</td><td>A tall central lobe with shrinking ripples, from \(\sin\omega/\omega\). It's what a rectangular pulse looks like in frequency.</td></tr>
<tr><td>Transform pair</td><td>A matched time and frequency expression, like \(e^{-at}u(t) \leftrightarrow 1/(a + j\omega)\). Knowing pairs saves integrating.</td></tr>
<tr><td>Convolution, \(*\)</td><td>Sliding one signal across another and measuring overlap. Painful in time, simple multiplication in frequency.</td></tr>
<tr><td>Impulse response, \(h(t)\)</td><td>What an LTI system outputs for an ideal impulse. It completely describes the system.</td></tr>
<tr><td>LTI</td><td>Linear (inputs add predictably) and time-invariant (delay the input, and the output delays the same).</td></tr>
<tr><td>Frequency response, \(H(\omega)\)</td><td>The transform of \(h(t)\): what the system does to each frequency.</td></tr>
<tr><td>Passband / stopband</td><td>The frequencies a filter keeps versus the ones it removes.</td></tr>
<tr><td>Conjugate symmetry</td><td>For real signals, \(X(-\omega) = X(\omega)^*\), so the magnitude spectrum is mirror-symmetric.</td></tr>
<tr><td>Partial fractions</td><td>An algebra move that splits a fraction into simpler pieces, each matching a known pair.</td></tr>
<tr><td>Region of convergence (ROC)</td><td>The values of \(s\) where the Laplace integral is finite.</td></tr>
<tr><td>Transfer function, pole</td><td>\(H(s)\) is a system's output over input in the s-domain; a pole is where its denominator is zero.</td></tr>
</tbody>
</table>
</details>

<p class="note">Free to use and adapt. If it helps you or your students, I'd love to hear about it. And if you'd like a session like this one-on-one, <a href="../../tutoring/">here's how tutoring works</a>.</p>
"""

# Functions are values in Python, so they can be stored in a dictionary just
# like numbers. Note there are no brackets after spectrum_svg and friends here:
# we store the functions themselves, then call each one with _fn() in the loop,
# replacing its placeholder with the finished SVG.
FIGS = {"spectrum": spectrum_svg, "square": square_wave_svg, "sinc": sinc_svg,
        "lowpass": lowpass_svg, "splane": splane_svg}
for _name, _fn in FIGS.items():
    BODY = BODY.replace(f"<!--FIG:{_name}-->", _fn())
