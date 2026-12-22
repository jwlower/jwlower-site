"""Generate the static jwlower.ca site (shared header/footer, per-page SEO)."""
# =============================================================================
# HOW THIS FILE WORKS (start here)
# =============================================================================
# This script is a "static site generator": a program whose output is a website.
# Run it with:
#
#     python build/build.py
#
# and it builds every page of jwlower.ca as one long string of HTML, then saves
# each page as an index.html file. There's no server, database or framework.
# The web host (GitHub Pages) just hands those finished files to browsers.
#
# The file reads top to bottom like a recipe:
#   1. Settings: the site's address, email, menu links and fonts.
#   2. page(): ONE function that wraps any page's content in the shared header,
#      search-engine tags and footer, then writes the file to disk.
#   3. Small helpers (cards(), steps()) that turn Python lists into HTML.
#   4. One section per page: Home, Consulting, Tutoring, Writing, About.
#      Each builds a big HTML string and hands it to page().
#   5. sitemap.xml and robots.txt, two small files for search engines.
#
# Python ideas you'll see over and over:
#   - f-strings: f"Hello {name}" drops the value of the variable `name` into the
#     text. Inside an f-string, {{ and }} print a literal { or }.
#   - Triple quotes: """ ... """ make a string that can span many lines,
#     which is perfect for chunks of HTML.
#   - "".join(...): build a list of small strings, then glue them into one.
#     "".join(["<li>a</li>", "<li>b</li>"]) gives "<li>a</li><li>b</li>".
#   - List comprehensions: [f(x) for x in items] makes a new list by running
#     f on every item. With round brackets inside join() it's the same idea.
#
# Try it: change some text below, run the script, and open index.html in your
# browser. Then run `git diff` to see exactly which generated lines changed.
# =============================================================================
import json
from pathlib import Path

# ---------------- Settings ----------------
# Path(__file__) is the location of this script (build/build.py). .resolve()
# turns it into a full, absolute path, and each .parent goes up one folder,
# so .parent.parent is the repository's root folder, where the pages live.
OUT = Path(__file__).resolve().parent.parent  # the repo root: pages are written next to this build/ folder
SITE = "https://jwlower.ca"
EMAIL = "hello@jwlower.ca"
FORM_ENDPOINT = "https://formspree.io/f/xoewkbvv"  # Formspree form; set to "" to fall back to opening an email
# The menu. Each entry is a tuple (folder, label). Every page's menu is
# generated from this one list, so adding a page to the menu is one line here.
NAV = [("", "Home"), ("consulting/", "Consulting"), ("tutoring/", "Tutoring"),
       ("writing/", "Writing"), ("about/", "About")]

# Tags that load the three web fonts from Google Fonts. Two string literals
# written next to each other inside brackets are joined into one string by
# Python, which is a handy way to split a long string over several lines.
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')

# A dictionary describing me in JSON-LD, a format that search engines read
# (the vocabulary comes from schema.org). Visitors never see it: page() puts
# it inside a <script type="application/ld+json"> tag. "@id" gives this entry
# a name that other entries can point to, instead of repeating everything.
PERSON = {
    "@type": "Person", "@id": f"{SITE}/#jacob", "name": "Jacob Lower", "alternateName": "Jacob W. Lower", "url": SITE,
    "jobTitle": "Software Developer, Applied Machine Learning",
    "knowsAbout": ["Data analytics", "Data mining", "Machine learning", "Computer vision", "Computer science",
                   "Python", "Mathematics", "Statistics", "Signals and systems", "Research and development funding"],
    "address": {"@type": "PostalAddress", "addressLocality": "Victoria",
                "addressRegion": "BC", "addressCountry": "CA"},
    "sameAs": ["https://www.linkedin.com/in/jacob-lower-7850ba177/", "https://github.com/jwlower", "https://orcid.org/0009-0001-2280-5809", "https://scholar.google.com/citations?user=PVTHdBIAAAAJ"], "identifier": {"@type": "PropertyValue", "propertyID": "ORCID", "value": "0009-0001-2280-5809"}, "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Victoria"}, "image": f"{SITE}/img/jacob.jpg",
}


# ---------------- The shared page wrapper ----------------
# page() is the heart of the build. Every page on the site goes through it.
#   path       the page's folder: "" for the home page, "about/" for About.
#   title      the text in the browser tab and in search results.
#   desc       the one- or two-sentence summary search engines show.
#   body       the page's own HTML (everything between header and contact form).
#   schema     a list of JSON-LD dictionaries for search engines.
#   search     a plain-language summary of the page, written into a <meta> tag.
#   extra_head extra tags for <head>, such as the math library on math posts.
#   og_type    "website" or "article", used by link previews on social media.
# Parameters with "=" have default values, so callers can leave them out.
def page(path, title, desc, body, schema, search, extra_head="", og_type="website"):
    # Pages live in folders, so links have to climb back up to the site root.
    # "writing/my-post/" contains two slashes, so it's two folders deep and its
    # links need to start with "../../". "../" * 2 repeats the string twice.
    depth = path.count("/")
    up = "../" * depth
    # Build the menu: one <a> link per NAV entry. The bit in the middle is a
    # one-line if/else: on the page you're viewing, the link gets aria-current,
    # which screen readers announce and styles.css underlines in yellow.
    nav = "".join(
        f'<a href="{up}{href}"{" aria-current=page" if href == path else ""}>{label}</a>'
        for href, label in NAV)
    # The canonical URL is the one official address of this page, so search
    # engines don't count jwlower.ca/about and jwlower.ca/about/ as two pages.
    canonical = f"{SITE}/{path}"
    # json.dumps turns Python dictionaries and lists into JSON text. "@graph"
    # lets one block hold several connected entries (me, the page, its offers).
    ld = json.dumps({"@context": "https://schema.org", "@graph": schema}, indent=1)
    # The whole page as one f-string. {title}, {desc} and the rest are filled in
    # from the arguments. Near the bottom, body.replace("{up}", up) swaps every
    # {up} marker in the page content for the right number of "../", so links
    # work no matter how deep the page sits. The <meta name="viewport"> line is
    # what makes the site scale properly on phones.
    html = f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#1c1c1c">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta name="geo.region" content="CA-BC">
<meta name="geo.placename" content="Victoria">
{FONTS}
<link rel="stylesheet" href="{up}styles.css">
{extra_head}
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="{up}">JW LOWER</a><nav>{nav}</nav></div></header>
{body.replace("{up}", up)}
{contact(up)}
<script src="{up}site.js"></script>
</body>
</html>
"""
    # Path objects use / to join folder names. Each page is saved as index.html
    # inside its own folder, which is why the address reads jwlower.ca/about/
    # rather than jwlower.ca/about.html. mkdir(parents=True, exist_ok=True)
    # creates the folder (and any missing parents) and doesn't complain if it
    # already exists. write_text saves the string; UTF-8 keeps characters like
    # the middle dot (·) intact.
    f = OUT / path / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")


# The "Get in touch" section and footer, shared by every page. `up` is the
# "../" prefix that page() worked out, so the footer links point to the right
# place. The form sends messages through Formspree; site.js explains how.
# The hidden "_gotcha" input is a honeypot: people never see it, but spam bots
# fill in every field they find, so any message with that field filled in is
# thrown away as spam.
def contact(up):
    return f"""<section class="contact" id="contact"><div class="wrap">
<div class="grid2">
<div>
<h2>Get in touch</h2>
<p class="lead">Tutoring question or a project idea? Tell me what you're working on and when you need it.</p>
<ul class="direct">
<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>LinkedIn: <a href="https://www.linkedin.com/in/jacob-lower-7850ba177/">linkedin.com/in/jacob-lower</a></li>
<li>GitHub: <a href="https://github.com/jwlower">github.com/jwlower</a></li>
<li>ORCID: <a href="https://orcid.org/0009-0001-2280-5809">0009-0001-2280-5809</a></li>
<li>Google Scholar: <a href="https://scholar.google.com/citations?user=PVTHdBIAAAAJ">Jacob Lower</a></li>
</ul>
</div>
<form class="ask" data-email="{EMAIL}" action="{FORM_ENDPOINT}" method="POST">
<label>Your name<input id="f-name" name="name" required autocomplete="name"></label>
<label>Your email<input id="f-email" name="email" type="email" required autocomplete="email" inputmode="email"></label>
<label>I'm interested in<select id="f-kind" name="interest"><option>Tutoring</option><option>Mentorship (pay what you can)</option><option>Consulting or a workshop</option><option>Something else</option></select></label>
<label>Course, company, or project<input id="f-topic" name="topic"></label>
<label>What do you need?<textarea id="f-msg" name="message" required></textarea></label>
<input type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
<button class="btn" type="submit">Send message</button>
<p class="sent" role="status" hidden></p>
</form>
</div>
<footer><span>Jacob Lower · Victoria, BC · <a href="https://github.com/jwlower/jwlower-site">Built in the open: view the source</a></span><nav><a href="{up}consulting/">Consulting</a><a href="{up}tutoring/">Tutoring</a><a href="{up}writing/">Writing</a><a href="{up}about/">About</a></nav></footer>
</div></section>"""









# ---------------- Pictures and small helpers ----------------
# The hero pictures are drawn by code in hero_art.py. Each function returns
# an SVG drawing as a string. We call them once here and reuse the results.
# (Imports usually go at the top of a file; these sit next to where they're
# used so the file reads in order.)
from hero_art import data_svg, wave_svg, diamonds_svg
DATA_SVG = data_svg()
DIAMONDS_SVG = diamonds_svg()
WAVE_SVG = wave_svg()


# cards() turns a list of dictionaries into a grid of HTML cards. Each dict
# has a title "t", a description "d" and, optionally, "tags", "href" (a link
# address) and "link" (the link's text).
#   - it.get("tags", []) returns an empty list when a card has no tags,
#     instead of crashing with a KeyError like it["tags"] would.
#   - `A if condition else B` is Python's one-line if/else.
# The "SWIPE >>" hint is hidden on big screens and shown on phones, where the
# cards become a sideways-scrolling row (see the "phones" part of styles.css).
def cards(items):
    out = []
    for it in items:
        tags = "".join(f"<li>{t}</li>" for t in it.get("tags", []))
        more = f'<a class="more" href="{it["href"]}">{it["link"]}</a>' if it.get("href") else ""
        out.append(f'<article class="card"><h3>{it["t"]}</h3><p>{it["d"]}</p>'
                   f'{"<ul class=tags>" + tags + "</ul>" if tags else ""}{more}</article>')
    return f'<p class="swipe-hint" aria-hidden="true">SWIPE &gt;&gt;</p><div class="grid">{"".join(out)}</div>'


# steps() takes (title, description) pairs and makes a numbered list. The
# loop unpacks each pair straight into t and d. The 01, 02, 03 labels aren't
# written here at all: a CSS counter in styles.css adds them.
def steps(items):
    return '<ol class="steps">' + "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in items) + "</ol>"


# ---------------- Home ----------------
# Every page is built the same way: one big f-string of HTML, then a call to
# page(). Notice {{up}} below: in an f-string, doubled braces print as single
# braces, so the finished string still contains the marker {up}, which page()
# replaces with the right "../" path. {DIAMONDS_SVG} with single braces, on
# the other hand, is filled in right now with the drawing from hero_art.py.
home = f"""<section class="hero"><div class="wrap">
<div>
<h1>Finding the diamonds in the rough.</h1>
<p>You're sitting on video, images, and logs you never look at. I build the computer vision and data mining that turns them into counts, trends, and answers you can act on. I also help students level up.</p>
<div class="cta"><a class="btn" href="{{up}}consulting/">Work with me</a><a class="btn ghost" href="{{up}}tutoring/">Learn with me</a></div>
</div>
{DIAMONDS_SVG}
</div></section>
<section class="band"><div class="wrap">
<h2>Two ways I can help</h2>
<p class="lead">The same skills, pointed at different problems.</p>
<div class="grid">
<a class="door" href="{{up}}consulting/"><small>For teams</small><h3>Consulting and workshops</h3><p>Data analytics, computer vision, and machine learning for small businesses: data audits, prototypes, and pipelines that keep running after I leave.</p></a>
<a class="door" href="{{up}}tutoring/"><small>For students</small><h3>Tutoring</h3><p>One-on-one help with computer science, math, statistics, and engineering, online or in person in Victoria.</p></a>
</div>
</div></section>
<section class="band tint"><div class="wrap split">
<div><img class="portrait" src="{{up}}img/jacob.jpg" alt="Jacob Lower" width="480" height="600" onerror="this.remove()" loading="lazy">
<h2>About me</h2><p class="lead" style="margin-bottom:20px">Software developer building practical AI for real-world problems, out in the field and on messy data.</p>
<p>I have a computer science degree from the University of Victoria with a focus on machine learning. I've co-authored peer-reviewed research with UVic computer vision researchers. I also coordinate co-op students and mentor junior developers.</p>
<a class="more" href="{{up}}about/">More about me</a></div>
<ul class="creds"><li><strong>Machine learning in production</strong><span>Computer vision and data pipelines on real-world data</span></li><li><strong>R&amp;D project management</strong><span>Work packages on IRAP and NSERC Alliance projects</span></li><li><strong>Teaching</strong><span>Tutoring, co-op coordination, and mentoring</span></li></ul>
</div></section>"""

# page(path, title, description, body, schema, search). The schema list holds
# the search-engine entries for this page: PERSON plus a WebSite entry.
page("", "Jacob Lower | Data and Computer Vision Consulting, STEM Tutoring | Victoria",
     "Your data already knows the answer. Jacob Lower is a data analytics and computer vision consultant in Victoria, BC, offering machine learning for small business plus computer science and math tutoring.",
     home, [PERSON, {"@type": "WebSite", "url": SITE, "name": "Jacob Lower", "publisher": {"@id": f"{SITE}/#jacob"}}],
     "Home page of a personal website for a machine learning developer in Victoria, BC. Visitors choose between consulting and tutoring services, read a short bio and get in touch. Deep teal design with raw video and data points flowing into gold bars.")

# ---------------- Consulting ----------------
# Data first, HTML second: the services live in a list of dictionaries. The
# same list feeds the cards on the page AND the OfferCatalog in the search
# data below, so the two can never disagree.
services = [
    {"t": "Data audit", "d": "A fixed-price look at the data you already collect: video, images, logs, sensors, or spreadsheets. You get a short, plain-language report on what it can tell you, what it can't, and what's worth building first.", "tags": ["Fixed price", "Feasibility", "Roadmap"]},
    {"t": "Computer vision prototypes", "d": "Detect, count, track, or measure things in your camera footage or images. Built and tested on your data, not a demo dataset, in a few weeks.", "tags": ["Object detection", "Tracking", "Video", "PyTorch"]},
    {"t": "Data mining and analytics", "d": "Find the patterns, outliers, and trends hiding in your records, then turn them into dashboards and reports people actually use.", "tags": ["Python", "pandas", "SQL", "Dashboards"]},
    {"t": "Pipeline to production", "d": "Take a promising prototype or a pile of scripts and make it reliable: automated, monitored, documented, and running in the cloud.", "tags": ["Azure", "Automation", "MLOps"]},
    {"t": "Team workshops", "d": "Half-day and full-day hands-on training for engineers and analysts: Python for data, practical machine learning, and computer vision basics.", "tags": ["Python", "ML", "Computer vision"]},
    {"t": "R&D funding plans", "d": "Help shaping a technical project into something funders understand: work packages, milestones, and risks for programs like IRAP, NSERC Alliance, and Mitacs.", "tags": ["IRAP", "NSERC", "Mitacs"]},
]
consult = f"""<section class="hero"><div class="wrap">
<div>
<h1>Your data already knows the answer. I help you find it.</h1>
<p>Data analytics, computer vision, and machine learning consulting for small businesses and teams in Victoria, BC, and online. Sit down with me and your data, and we'll find the answers already hiding in it.</p>
<div class="cta"><a class="btn" href="#contact">Book a 30-minute intro call</a></div>
</div>
{DATA_SVG}
</div></section>
<section class="band"><div class="wrap">
<h2>What I do</h2>
<p class="lead">Start with a data audit, or jump straight to the piece you need.</p>
{cards(services)}
</div></section>
<section class="band tint"><div class="wrap">
<h2>Start by showing me your data</h2>
<p class="lead">The best ideas come from sitting down with your actual data, not a slide deck. In a first session, we open up what you have together, and I'll tell you what's in it, what's possible, and what's worth doing first.</p>
<p class="swipe-hint" aria-hidden="true">SWIPE &gt;&gt;</p><div class="grid">
<article class="card"><h3>Data analytics consultant</h3><p>Clean up scattered spreadsheets, databases, and logs, find the patterns and outliers, and turn them into dashboards and reports your team actually uses.</p></article>
<article class="card"><h3>Computer vision consultant</h3><p>Count, detect, track, and measure things in camera footage and images, from production lines and farms to job sites and field cameras.</p></article>
<article class="card"><h3>Machine learning for small business</h3><p>Practical, right-sized machine learning without a data science team: forecasting, classification, and automation that pays for itself.</p></article>
</div>
</div></section>
<section class="band dark"><div class="wrap">
<h2>How a project runs</h2>
<p class="lead">Every engagement starts small and earns the next step.</p>
{steps([("Show me your data", "Thirty minutes, free. Bring a sample of your data, and we look at it together: what it holds and what success looks like."), ("Scope", "A short written plan with options, effort, and cost, so you can decide with real numbers."), ("Prototype", "A working first version on your data, with weekly check-ins instead of a big reveal."), ("Hand-off", "Clean code, documentation, and a walkthrough, so your team owns the result.")])}
</div></section>
<section class="band"><div class="wrap split">
<div><h2>Who I work with</h2><p class="lead" style="margin-bottom:18px">Small and mid-sized businesses, manufacturers, agriculture and environmental groups, startups, and university research teams.</p>
<p>I'm a full-time developer, so I take on a few projects at a time and give each one proper attention. I don't take work in fisheries electronic monitoring.</p></div>
<ul class="creds"><li><strong>Shipped, not theoretical</strong><span>I build production computer vision and data pipelines on messy, real-world data</span></li><li><strong>Research fluent</strong><span>Comfortable working alongside university teams and papers</span></li><li><strong>Funding aware</strong><span>Experience on IRAP and NSERC Alliance projects</span></li></ul>
</div></section>"""

# [... for s in services] builds one Offer entry per service, reusing the
# same titles ("t") and descriptions ("d") the visitor sees.
page("consulting/", "Data Analytics and Computer Vision Consultant, Victoria BC | Jacob Lower",
     "Data analytics consultant, computer vision consultant, and machine learning for small business in Victoria, BC. Data audits, vision prototypes, production pipelines, and team workshops.",
     consult, [PERSON, {"@type": "ProfessionalService", "name": "Jacob Lower, Data Analytics, Computer Vision and Machine Learning Consulting",
                         "url": f"{SITE}/consulting/", "founder": {"@id": f"{SITE}/#jacob"},
                         "areaServed": [{"@type": "City", "name": "Victoria, BC"}, {"@type": "AdministrativeArea", "name": "British Columbia"}],
                         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Consulting services",
                                             "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["t"], "description": s["d"]}} for s in services]}}],
     "Consulting page for a computer vision and AI consultant in Victoria, BC. Visitors read about data audits, vision prototypes, data mining, production pipelines, workshops and funding help, see how an engagement runs and book an intro call. Shows raw data flowing into gold bars.")

# ---------------- Tutoring ----------------
# ---------------- Tutoring ----------------
# Same pattern as the consulting services: a list of dicts that cards() turns
# into HTML.
subjects = [
    {"t": "Computer science", "d": "Programming and the essentials: your first programs, data structures, algorithms, and how a computer actually runs your code, including assembly for UVic CSC 230.", "tags": ["Programming", "Python", "Data structures", "Algorithms", "Assembly"]},
    {"t": "Math", "d": "The first- and second-year math everything else is built on, explained until it makes sense, not just memorised.", "tags": ["Calculus", "Linear algebra", "Differential equations", "Discrete math"]},
    {"t": "Statistics and probability", "d": "Distributions, hypothesis tests, and regression, with real data so the formulas mean something.", "tags": ["Probability", "Statistics", "Regression", "Data in Python"]},
    {"t": "And more", "d": "Signals and systems, data analysis and machine learning, or engineering courses that lean on any of the above. Not sure if I can help? Just ask.", "tags": ["Signals and systems", "Data analysis", "Machine learning"]},
]
testimonials = [
    ("When I struggled with CSC 230 (Intro to Computer Architecture), it was pretty scary: low-level languages like Assembly require a lot of trial and error, and online resources weren't working for me. I spent hours in that lab... Our TA was great, but there was no time to slow down and explain the concepts I was missing. Jacob solved weeks of struggling with an enthusiastic conversation, and turned a scary course into an easy(ish) A.",
     "Ricky R.", "UVic student, CSC 230"),
]
# Each testimonial is a tuple (quote, name, context). `for q, who, ctx in
# testimonials` unpacks the three parts into three variables in one go.
quote_html = "".join(f'<figure class="quote"><blockquote><p>{q}</p></blockquote><figcaption><strong>{who}</strong><span>{ctx}</span></figcaption></figure>' for q, who, ctx in testimonials)
# Each rate is a tuple: (title, price, unit, description, highlighted?). The
# last value is a boolean. When it's True, rate_html adds the class "pick",
# and styles.css draws that card with a yellow border and a blue shadow.
rates = [("Single session", "$50", "/ hour", "Pay as you go. Good for a tough assignment or one confusing topic.", False),
         ("Exam prep pack", "$180", "/ 4 hours", "Diagnostic, a study plan, and four focused sessions before your midterm or final.", True),
         ("Term support", "$45", "/ hour", "A weekly session all term. Steady progress instead of crisis mode.", False),
         ("Small group", "$25", "/ person / hour", "Two or three friends in the same course, studying together.", False)]
# The questions become <details>/<summary> elements: a built-in HTML
# accordion. Click the question and the answer opens, with no JavaScript.
faqs = [("Do you tutor online or in person?", "Both. Online sessions run over Zoom or Google Meet with a shared whiteboard. In-person sessions are at UVic or a quiet spot in Victoria."),
        ("Which students do you work with?", "Mostly university engineering, computer science, and math students, plus senior high school students heading into those programs."),
        ("What should I bring to the first session?", "Your course outline, recent assignments or exams, and the topics that feel shakiest. I'll start with a short diagnostic."),
        ("How do I pay?", "By e-transfer after each session, or up front for a package."),
        ("What if it isn't working for me?", "Tell me. The first 15 minutes are always a free chat, and if our first session doesn't help, you don't pay for it.")]
rate_html = "".join(f'<div class="rate{" pick" if p else ""}"><h3>{t}</h3><div class="price">{pr} <small>{u}</small></div><p>{d}</p></div>' for t, pr, u, d, p in rates)
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
tutor = f"""<section class="hero"><div class="wrap">
<div>
<h1>Computer science, math, statistics, and engineering tutoring in Victoria.</h1>
<p>One-on-one help from a developer who uses this material every day to build machine learning. For UVic, Camosun, and online university students, plus senior high school.</p>
<div class="cta"><a class="btn" href="#contact">Book a session</a><a class="btn ghost" href="#rates">See rates</a></div>
</div>
{WAVE_SVG}
</div></section>
<section class="band"><div class="wrap">
<h2>What I teach</h2>
<p class="lead">Built around your course, your notes, and your next deadline.</p>
{cards(subjects)}
</div></section>
<section class="band dark"><div class="wrap">
<h2>How sessions work</h2>
<p class="lead">Intuition first, formula second, practice that sticks.</p>
{steps([("Quick diagnostic", "A few targeted questions to find exactly where things stop making sense."), ("A plan for your course", "A short lesson plan and practice set around your syllabus and deadlines."), ("Work it through together", "We solve problems live and talk through why each step works."), ("Practice that sticks", "You leave with worked solutions and a few problems to try before next time.")])}
</div></section>
<section class="band"><div class="wrap">
<h2>What students say</h2>
<div class="quotes">{quote_html}</div>
</div></section>
<section class="band tint" id="rates"><div class="wrap">
<h2>Rates</h2>
<p class="lead">Prices in Canadian dollars.</p>
<div class="rates">{rate_html}</div>
<p class="note">The first 15 minutes are a free chat to make sure we're a good fit. And if our first session doesn't help, you don't pay. Not sure which option fits? Send me your course and deadline, and I'll suggest one.</p>
<div class="mentor" id="mentorship">
<h3>Mentorship, pay what you can</h3>
<p>Each term, I take on one or two students who want to learn <em>how</em> to learn, not just pass the next exam. It's less about lessons and more about having someone in your corner: how to study, how to get unstuck, how to ask good questions. There's no set fee. At the end of term, you pay what you can.</p>
<p>Spots are limited and I choose them myself. If that sounds like you, <a href="#contact">send me a note</a>, pick "Mentorship" in the form, and tell me a bit about yourself and where you're headed.</p>
</div>
</div></section>
<section class="band tint faq"><div class="wrap">
<h2>Questions</h2>
<div style="margin-top:20px">{faq_html}</div>
</div></section>"""

# pr.strip("$") removes the dollar sign, because search engines want the
# price as a plain number ("50") with the currency given separately ("CAD").
# The FAQPage entry lets Google show the questions right in search results.
page("tutoring/", "Computer Science, Math, and Statistics Tutor in Victoria, BC | Jacob Lower",
     "One-on-one tutoring in Victoria, BC, and online: computer science and programming, math, statistics, and more, for UVic, Camosun, university, and senior high school students. From $50 an hour.",
     tutor, [PERSON,
             {"@type": "Service", "serviceType": "Tutoring", "name": "STEM tutoring in Victoria, BC",
              "provider": {"@id": f"{SITE}/#jacob"},
              "areaServed": {"@type": "City", "name": "Victoria, BC"},
              "offers": [{"@type": "Offer", "name": t, "price": pr.strip("$"), "priceCurrency": "CAD"} for t, pr, u, d, p in rates]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}],
     "Tutoring page for a computer science, math and statistics tutor in Victoria, BC. Visitors see subjects, how sessions work, rates and answers to common questions, then book a session.")

# ---------------- Writing ----------------
# ---------------- Writing ----------------
# The posts themselves live in posts.py as a list of dictionaries. Importing
# `date as _date` renames it; the underscore is a hint that it's only used
# inside this file.
from posts import POSTS
from datetime import date as _date

# KaTeX is a JavaScript library that turns LaTeX (math written like
# \omega^2) into nicely typeset equations in the browser. It's only added to
# posts that need it ("math": True), so other pages stay light. `defer` means
# "download now, but run after the page has finished loading". The onload
# code tells KaTeX which symbols mark the start and end of an equation.
KATEX = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" '
         'onload="renderMathInElement(document.querySelector(\'.prose\'),{delimiters:[{left:\'$$\',right:\'$$\',display:true},{left:\'\\\\(\',right:\'\\\\)\',display:false}]})"></script>')
BUILT = "2026-12-21"  # when these posts were written up

# Turns "2026-12-21" into "21 December 2026". fromisoformat reads the text as
# a date, and strftime("%B %Y") formats it as the month name and year.
def nice_date(iso):
    d = _date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"

# sorted(..., key=..., reverse=True) puts the posts newest first.
# key=lambda p: p["date"] means "sort by each post's date". A lambda is a tiny
# one-line function without a name. Dates written as YYYY-MM-DD sort
# correctly as plain text, which is one reason that format is so popular.
posts = sorted(POSTS, key=lambda p: p["date"], reverse=True)
# One page per post, saved at writing/<slug>/index.html. The "slug" is the
# short, URL-friendly name for the post, like "fourier-transform-lesson-plan".
for post in posts:
    is_talk = post["category"] == "Talk notes"
    when = f"Talk given {nice_date(post['date'])}" if is_talk else nice_date(post["date"])
    body = f"""<article class="post">
<section class="hero solo post-head"><div class="wrap"><div>
<p class="eyebrow"><a href="{{up}}writing/">Writing</a> / {post["category"]}</p>
<h1>{post["title"]}</h1>
<p class="meta">{when} · Jacob Lower</p>
</div></div></section>
<section class="band"><div class="wrap prose">
{post["body"]}
</div></section>
</article>"""
    # Search-engine data for the post. Dictionaries can grow after they're made:
    # the if statements below add extra keys only for talks and free resources.
    schema = {"@type": "BlogPosting", "headline": post["title"], "description": post["summary"],
              "author": {"@id": f"{SITE}/#jacob"}, "datePublished": BUILT if is_talk else post["date"],
              "mainEntityOfPage": f"{SITE}/writing/{post['slug']}/", "articleSection": post["category"]}
    if is_talk:
        schema["about"] = {"@type": "Event", "name": post["title"], "startDate": post["date"]}
    if post["category"] == "Free resource":
        schema["isAccessibleForFree"] = True
        schema["license"] = "https://creativecommons.org/licenses/by/4.0/"
    page(f"writing/{post['slug']}/", f"{post['title']} | Jacob Lower", post["summary"], body,
         [PERSON, schema], f"Blog post: {post['summary']}",
         extra_head=KATEX if post.get("math") else "", og_type="article")

# Posts I plan to write, shown as a "Coming soon" list on the Writing page.
planned = [("Consulting", "How to scope a computer vision proof of concept", "Questions to answer before anyone trains a model."),
           ("R&D funding", "What makes a technical project fundable", "Turning a good idea into work packages, milestones, and risks.")]
post_items = "".join(
    f'<li><small>{p["category"]} · {nice_date(p["date"])}</small><h3><a href="{p["slug"]}/">{p["title"]}</a></h3><p>{p["summary"]}</p></li>'
    for p in posts)
writing = f"""<section class="hero solo"><div class="wrap"><div>
<h1>Writing</h1>
<p>Notes from my talks, free teaching resources, and ideas on turning data into real projects.</p>
</div></div></section>
<section class="band"><div class="wrap">
<h2>Posts</h2>
<ul class="posts live">{post_items}</ul>
</div></section>
<section class="band tint"><div class="wrap">
<h2>Coming soon</h2>
<ul class="posts">{"".join(f"<li><small>{c}</small><h3>{t}</h3><p>{d}</p></li>" for c, t, d in planned)}</ul>
</div></section>"""
page("writing/", "Writing: Talks, Free Lessons, and Data Projects | Jacob Lower",
     "Talk notes, a free Fourier transform lesson plan, and writing by Jacob Lower on computer vision, data science, and teaching.",
     writing, [PERSON, {"@type": "Blog", "name": "Jacob Lower: Writing", "url": f"{SITE}/writing/", "author": {"@id": f"{SITE}/#jacob"},
                        "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/writing/{p['slug']}/"} for p in posts]}],
     "Writing index listing talk notes, a free Fourier transform lesson plan and upcoming articles.")

# ---------------- About ----------------
about = f"""<section class="hero solo"><div class="wrap"><div>
<h1>About Jacob</h1>
<p>Software developer, machine learning builder, and tutor in Victoria, BC.</p>
</div></div></section>
<section class="band"><div class="wrap split">
<div>
<img class="portrait" src="{{up}}img/jacob.jpg" alt="Jacob Lower" width="480" height="600" onerror="this.remove()">
<h2>What I do</h2>
<p class="lead" style="margin-bottom:18px">I'm a software developer building practical AI for real-world problems, out in the field and on messy data.</p>
<p>Lately that has meant computer vision for fisheries electronic monitoring, right where my interests meet: computer vision, signal processing, statistics, and the ocean. I work alongside UVic computer vision researchers and have co-authored three peer-reviewed papers with them, at CRV 2025, ICPR 2026, and an ECCV 2026 workshop. I also help manage work packages on IRAP and NSERC Alliance projects.</p>
<p>Outside the code, I coordinate co-op students, mentor junior developers, and tutor students in computer science, math, statistics, and engineering.</p>
<p>When I'm not at a keyboard, I'm usually hiking or hunting mushrooms somewhere on the island.</p>
</div>
<ul class="creds">
<li><strong>B.Sc. Computer Science, focus on machine learning</strong><span>Plus earlier cyber security certifications</span></li>
<li><strong>Machine learning in production</strong><span>Computer vision for electronic monitoring</span></li>
<li><strong>Research collaboration</strong><span>Industry co-author with UVic engineering researchers</span></li>
<li><strong>Funded R&amp;D</strong><span>IRAP and NSERC Alliance work packages</span></li>
<li><strong>Teaching and mentoring</strong><span>Tutoring, co-op coordination, junior developers</span></li>
</ul>
</div></section>
<section class="band tint"><div class="wrap">
<h2>Research and talks</h2>
<p class="lead">Peer-reviewed work and speaking, from my collaboration with the University of Victoria Computer Vision Lab. Full list on <a href="https://orcid.org/0009-0001-2280-5809">ORCID</a> and <a href="https://scholar.google.com/citations?user=PVTHdBIAAAAJ">Google Scholar</a>.</p>
<p class="swipe-hint" aria-hidden="true">SWIPE &gt;&gt;</p><div class="grid">
<article class="card"><h3>Error-Aware Reviewer Guidance for AI-Assisted Fisheries Electronic Monitoring</h3>
<p>Ali Soltaninezhad, Melissa Cote, Alejandro Rico Espinosa, Tunai Porto Marques, Alexandra Branzan Albu, <strong>Jacob W. Lower</strong>. 2nd Workshop on Marine Vision, ECCV 2026 (oral presentation). To appear in the ECCV 2026 Workshop Proceedings, Springer.</p>
<a class="more" href="https://vap.aau.dk/marinevision/papers/">Workshop paper list</a></article>
<article class="card"><h3>Quilting-Based Image Pre-processing for Commercial Ground Hook and Line Fishing Imagery Classification</h3>
<p>Alejandro Rico Espinosa, Melissa Cote, Ali Soltaninezhad, Tunai Porto Marques, Alexandra Branzan Albu, Vanesa Diaz Gimeno, <strong>Jacob W. Lower</strong>, Robin Prussin. 28th International Conference on Pattern Recognition (ICPR 2026), Lyon. Pattern Recognition, Lecture Notes in Computer Science, Springer, pp. 16 to 32.</p>
<a class="more" href="https://doi.org/10.1007/978-3-032-31666-0_2">Read the paper (DOI)</a></article>
<article class="card"><h3>TrapCounter: Integrating Detection, Tracking and Optical Flow for the Automatic Counting of Active Fishing Traps</h3>
<p>Ali Soltaninezhad, Melissa Cote, Alejandro Rico Espinosa, Tunai Porto Marques, Alexandra Branzan Albu, Justin Paetkau, Vanessa Diaz, <strong>Jacob Lower</strong>. Proceedings of the 22nd Conference on Robots and Vision (CRV 2025). Counts active traps in sablefish electronic monitoring video and released the public DTCFT dataset.</p>
<a class="more" href="https://doi.org/10.21428/d82e957c.1f26ea11">Read the paper (DOI)</a></article>
<article class="card"><h3>Guest talk: computer vision in fisheries electronic monitoring</h3>
<p>University of Victoria. How video review works in modern electronic monitoring, and examples from a UVic and industry research collaboration.</p></article>
</div>
</div></section>"""
# ---------------- About (page call) ----------------
# The papers appear twice: once as HTML for people (above) and once as
# ScholarlyArticle entries for search engines (below). The author lists use
# list concatenation: [ ...co-authors... ] + [ ...me... ] makes one list.
page("about/", "About Jacob Lower | ML Developer and Tutor in Victoria, BC",
     "Jacob Lower is a software developer in Victoria, BC, building practical AI and computer vision for real-world problems, co-author of CRV 2025, ICPR 2026, and ECCV 2026 workshop papers with UVic researchers, and a STEM tutor.",
     about, [PERSON, {"@type": "ProfilePage", "url": f"{SITE}/about/", "mainEntity": {"@id": f"{SITE}/#jacob"}},
             {"@type": "ScholarlyArticle", "headline": "Error-Aware Reviewer Guidance for AI-Assisted Fisheries Electronic Monitoring",
              "author": [{"@type": "Person", "name": n} for n in ["Ali Soltaninezhad", "Melissa Cote", "Alejandro Rico Espinosa", "Tunai Porto Marques", "Alexandra Branzan Albu"]] + [{"@id": f"{SITE}/#jacob"}],
              "datePublished": "2026", "isPartOf": {"@type": "PublicationEvent", "name": "2nd Workshop on Marine Vision, ECCV 2026"},
              "publisher": {"@type": "Organization", "name": "Springer"}, "url": "https://vap.aau.dk/marinevision/papers/"},
             {"@type": "ScholarlyArticle", "headline": "TrapCounter: Integrating Detection, Tracking and Optical Flow for the Automatic Counting of Active Fishing Traps",
              "author": [{"@type": "Person", "name": n} for n in ["Ali Soltaninezhad", "Melissa Cote", "Alejandro Rico Espinosa", "Tunai Porto Marques", "Alexandra Branzan Albu", "Justin Paetkau", "Vanessa Diaz"]] + [{"@id": f"{SITE}/#jacob"}],
              "datePublished": "2025-05-27", "isPartOf": {"@type": "PublicationEvent", "name": "22nd Conference on Robots and Vision (CRV 2025)"},
              "identifier": "doi:10.21428/d82e957c.1f26ea11", "url": "https://doi.org/10.21428/d82e957c.1f26ea11"},
             {"@type": "ScholarlyArticle", "headline": "Quilting-Based Image Pre-processing for Commercial Ground Hook and Line Fishing Imagery Classification",
              "author": [{"@type": "Person", "name": n} for n in ["Alejandro Rico Espinosa", "Melissa Cote", "Ali Soltaninezhad", "Tunai Porto Marques", "Alexandra Branzan Albu", "Vanesa Diaz Gimeno"]] + [{"@id": f"{SITE}/#jacob"}, {"@type": "Person", "name": "Robin Prussin"}],
              "datePublished": "2026-08-03", "isPartOf": {"@type": "PublicationEvent", "name": "28th International Conference on Pattern Recognition (ICPR 2026)"},
              "publisher": {"@type": "Organization", "name": "Springer"}, "pagination": "16-32",
              "identifier": "doi:10.1007/978-3-032-31666-0_2", "url": "https://doi.org/10.1007/978-3-032-31666-0_2"}],
     "About page for a machine learning developer and tutor in Victoria, BC, covering his work in computer vision, research collaboration and teaching.")

# ---------------- sitemap and robots ----------------
# site.js and styles.css are hand-written static files in the repo root; this script only writes the pages.

# sitemap.xml lists every page so search engines can find them all, and
# robots.txt tells crawlers they're welcome and where the sitemap lives.
# Both are plain text files built with ordinary string joining.
paths = ["", "consulting/", "tutoring/", "writing/", "about/"] + [f"writing/{p['slug']}/" for p in posts]
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{p}</loc></url>\n" for p in paths) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
# A tiny success message so you know the build finished without errors.
print("ok")
