# jwlower.ca

The source for [jwlower.ca](https://jwlower.ca), my consulting and tutoring site.

It is built in the open on purpose. If you're one of my students, or just curious how a fast,
framework-free personal site works, this repo is meant to be read. Everything here is small
enough to understand in an afternoon, and every file is commented for a first-year
programming student: open any of them and start at the top.

## How it works

```
jwlower-site/
├── build/
│   ├── build.py           # one Python script that writes every page
│   ├── hero_art.py        # draws the pixel-art hero graphics with code
│   ├── posts.py           # the blog posts, as a list of dictionaries
│   ├── lesson_fourier.py  # the free Fourier lesson plan and its figures
│   └── lesson_lie_factor.py  # the lie factor post and its charts
├── index.html             # generated pages (home, plus one folder per page)
├── consulting/  tutoring/  writing/  about/
├── styles.css             # all the styling, hand-written
├── site.js                # the contact form and the lie factor slider, hand-written
├── img/                   # photos
├── sitemap.xml            # generated, tells search engines which pages exist
├── robots.txt             # generated, tells search engines they're welcome
└── CNAME                  # tells GitHub Pages to serve this at jwlower.ca
```

### 1. One script builds the whole site

There's no framework or template engine. `build/build.py` is plain Python: each page's content
is an HTML string built with f-strings and small helpers like `cards()` and `steps()`, and a
shared `page()` function wraps it in the same header, footer, and search-engine tags. Change the
header once, and every page updates.

```bash
python build/build.py
```

That rewrites the HTML pages, `sitemap.xml`, and `robots.txt` in place. Commit and push, and
GitHub Pages serves the new version within a minute.

**Ideas to try:** add a new page by copying one of the `page(...)` calls, or change the `NAV` list
at the top of the script and watch every page's menu change.

### 2. The pixel art is drawn with math

The hero graphics aren't image files. `build/hero_art.py` writes SVG (a text format for
drawings) by placing small rectangles on a grid:

- **Home page:** "finding the diamonds in the rough", a three-scene loop. A trend line is found
  in scattered data, a detector boxes items on a shelf and its hits and misses fill a confusion
  matrix, and a big table is distilled into three key points. CSS animations take turns showing
  each scene.
- **Consulting page:** a trend curve `y = a - b·x^1.7` with random scatter around it
  (`random.gauss`), snapped to a 10-pixel grid so it looks like a retro game, with "the answer"
  marked like a computer vision detection.
- **Tutoring page:** a signal made of three sine waves, `x(t) = sin(t) + 0.5·sin(3t) + 0.25·sin(7t)`,
  next to bars showing how much of each frequency it contains. That's the core idea of the
  Fourier transform, which is what I teach in signals and systems.

Change the frequencies or amplitudes in `wave_svg()`, rebuild, and the picture changes to match.

### 3. A contact form without a server

GitHub Pages only serves files; it can't receive form submissions. So the form in `site.js`
sends messages to [Formspree](https://formspree.io), which emails them to me. It's about 40
lines of JavaScript using `fetch()`, with a hidden "honeypot" field that catches spam bots
(humans never see it, bots fill it in).

### 4. Search engines and structured data

Each page has its own `<title>` and description, and a block of
[JSON-LD](https://json-ld.org) that tells Google in machine-readable form who I am, what I
offer, and which papers I've written. Search engines use it for rich results.

### 5. Styling and phones

`styles.css` uses CSS variables for the colour palette, CSS Grid for layouts, and a few media
queries so the site works on small screens (card rows become swipeable on phones). It also
respects `prefers-reduced-motion` for visitors who turn animations off.

## Reading the code

A good order, if you're new to this:

1. **`build/build.py`, top to bottom.** Start with the header comment, then `page()`. Once you
   see how one page is assembled, the rest of the file is the same pattern repeated.
2. **`styles.css`.** Open a page in your browser, right click something and choose "Inspect",
   then find the matching rule in the file. The comments explain the less obvious CSS: grid,
   `clamp()`, `::before`, counters, and animations.
3. **`site.js`.** The only JavaScript on the site: events, `fetch()`, `async`/`await`, and
   `try`/`catch` in about 40 lines.
4. **`build/hero_art.py`.** Turning maths into pictures: coordinate systems, seeded random
   numbers, sine waves, and a confusion matrix.
5. **`build/posts.py` and `build/lesson_fourier.py`.** How the blog posts are stored, and how the
   lesson plan's figures (a Fourier spectrum, a square wave, a sinc function) are plotted by hand.
6. **`build/lesson_lie_factor.py` and the end of `site.js`.** Bar and line charts drawn from
   scratch, a reusable `lie_factor()` function that computes every number shown on them, and a
   slider that redraws a chart live in the browser.

The comments are only comments: they don't change a single character of the generated pages.

## Hosting

GitHub Pages, free, from the `main` branch. The domain points at GitHub with four `A` records
(185.199.108.153 to 185.199.111.153) and a `CNAME` for `www` pointing to `jwlower.github.io`.

## Reuse

The **code** (the build scripts, `styles.css`, and `site.js`) is MIT-licensed: copy it, learn from
it, and use it for your own site. The **content** (my writing, photos, name, and branding) is
mine; please don't republish it. See [LICENSE](LICENSE).
