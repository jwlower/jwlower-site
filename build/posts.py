"""Blog posts and free resources for the Writing section.

Each post is a dict. `body` is plain HTML so the site needs no extra
libraries to build. Posts marked `math: True` load KaTeX so that
$$ ... $$ (display) and \\( ... \\) (inline) render as equations.
"""
# How this file fits in: build.py imports POSTS from here and makes one page
# per post, plus the list on the Writing page.
#
# The Fourier lesson plan is long, so it lives in its own file,
# lesson_fourier.py. "import BODY as FOURIER_BODY" brings in the variable BODY
# from that file and gives it a clearer name here.
from lesson_fourier import BODY as FOURIER_BODY
# Same idea for the lie factor post, whose figures are drawn in lesson_lie_factor.py.
from lesson_lie_factor import BODY as LIE_FACTOR_BODY

# ---------------------------------------------------------------------------
# Posts, newest first
# ---------------------------------------------------------------------------
# POSTS is a list of dictionaries, one per post. Every post has the same keys:
#   slug      the post's folder name in the address: jwlower.ca/writing/<slug>/
#   title     the headline
#   date      YYYY-MM-DD; for talk notes, the day the talk was given
#   category  "Talk notes" or "Free resource" (build.py treats them differently)
#   summary   one or two sentences for the Writing page and search results
#   math      True loads the KaTeX library so LaTeX equations render
#   body      the post itself, as HTML in a triple-quoted string
#
# To add a post, copy one of these dictionaries, change the values and run
# build.py. The newest post shows first automatically, because build.py sorts
# by date.
POSTS = [
    {
        "slug": "what-is-the-lie-factor",
        "title": "What is the lie factor? A visual guide to charts that exaggerate",
        "date": "2026-12-23",
        "category": "Free resource",
        "summary": "Tufte's lie factor in pictures: how to calculate it, the classic 14.8 example, a chart you can distort yourself, and the misleading tricks it can't catch.",
        "math": False,
        "body": LIE_FACTOR_BODY,
    },
    {
        "slug": "build-your-own-website-from-scratch",
        "title": "Build your own website from scratch, one level at a time",
        "date": "2026-12-22",
        "category": "Free resource",
        "summary": "An ADHD-friendly guide to making a fast, free personal website like this one: six short levels, a save point after each, and a tour of the code.",
        "math": False,
        "body": """
<p class="lede">This is the whole recipe for the site you're reading: a fast personal website, free hosting, and your own domain if you want one. No frameworks, no monthly bill. It's written for brains that like small steps, clear finish lines, and permission to stop halfway.</p>

<div class="tldr">
<p class="tag">TL;DR</p>
<ul>
<li><strong>What you get:</strong> your own website, online, that you fully understand.</li>
<li><strong>Cost:</strong> $0. A custom domain is optional and is the only thing you pay for.</li>
<li><strong>Time:</strong> about 2 to 3 hours in total, split into six short levels.</li>
<li><strong>Skills needed:</strong> copy, paste, and typing a few commands. You'll pick up the rest on the way.</li>
</ul>
</div>

<h2>How to use this guide</h2>
<ul class="check">
<li><strong>One level per sitting.</strong> Each level ends at a <em>save point</em> where everything works. Stop there, and nothing is left half-broken.</li>
<li><strong>Set a timer.</strong> Every level has a time estimate. They're generous on purpose.</li>
<li><strong>Ship it ugly.</strong> Get it online first (level 4), then make it pretty. Online and imperfect beats perfect and on your laptop.</li>
<li><strong>Keep a parking lot.</strong> When a shiny idea pops up mid-level, write it in a note and keep going. It'll still be there later.</li>
<li><strong>Stuck?</strong> Every level has a "stuck" box you can open. The fixes for the most common problems are in there.</li>
</ul>

<h2 class="session">Level 1: Get the tools</h2>
<p class="level-meta">About 20 minutes · You need: a computer and an email address</p>
<p>Four free things. Install them, then forget about them.</p>
<ol>
<li><strong>A GitHub account</strong> at <a href="https://github.com">github.com</a>. GitHub stores your code and hosts your site for free.</li>
<li><strong>Git</strong> from <a href="https://git-scm.com">git-scm.com</a>. It tracks every change you make, like unlimited undo.</li>
<li><strong>Python 3</strong> from <a href="https://www.python.org/downloads/">python.org</a>. On Windows, tick <strong>"Add python.exe to PATH"</strong> on the first install screen.</li>
<li><strong>A code editor.</strong> I use <a href="https://code.visualstudio.com">VS Code</a>. It has a built-in terminal, so everything happens in one window.</li>
</ol>
<p>Then open a terminal (in VS Code: <strong>Terminal › New Terminal</strong>) and check they work:</p>
<pre><code>git --version
python --version</code></pre>
<p>On a Mac, type <code>python3</code> instead of <code>python</code>, here and everywhere below.</p>
<p class="save"><strong>Save point:</strong> both commands print a version number. That's it, level 1 done.</p>
<details class="answers"><summary>Stuck?</summary>
<p><strong>"python is not recognized" on Windows:</strong> run the Python installer again, choose "Modify", and make sure "Add Python to environment variables" is ticked. Or use <code>py</code> instead of <code>python</code>.</p>
<p><strong>"git is not recognized":</strong> close the terminal and open a new one after installing. Terminals only notice new programs when they start.</p>
</details>

<h2 class="session">Level 2: Copy the code and build it</h2>
<p class="level-meta">About 10 minutes · You need: level 1</p>
<p>You'll start from my code, so you never face a blank page. The code is MIT-licensed, which means you're allowed to copy it.</p>
<ol>
<li>On GitHub, click <strong>New repository</strong>. Name it <code>my-site</code>, make it <strong>Public</strong>, and leave every box unticked. Click <strong>Create</strong>.</li>
<li>In your terminal, copy my code onto your computer:
<pre><code>git clone https://github.com/jwlower/jwlower-site.git my-site
cd my-site</code></pre></li>
<li>Point it at <em>your</em> repository instead of mine (swap in your GitHub username):
<pre><code>git remote set-url origin https://github.com/YOUR-USERNAME/my-site.git</code></pre></li>
<li>Build the site:
<pre><code>python build/build.py</code></pre>
It prints <code>ok</code>. That one command just wrote every page.</li>
<li>Open the <code>my-site</code> folder and double-click <code>index.html</code>.</li>
</ol>
<p class="save"><strong>Save point:</strong> my site opens in your browser, running from your own computer. Don't push anything yet: level 3 swaps my words for yours first.</p>
<details class="answers"><summary>Stuck?</summary>
<p><strong>"No such file or directory":</strong> you're in the wrong folder. Type <code>cd my-site</code> first, then build again.</p>
<p><strong>The page looks like plain text with no colours:</strong> make sure you opened <code>index.html</code> from inside the <code>my-site</code> folder, next to <code>styles.css</code>.</p>
</details>

<h2 class="session interlude">Interlude: A tour of the code</h2>
<p class="level-meta">About 20 minutes · Optional, but this is where the learning happens</p>
<p>Before you change things, take a short walk through the repo. Every file has comments written for a first-year programming student, so you can read them like a book. Start at the top of each one.</p>
<ol>
<li><strong><a href="https://github.com/jwlower/jwlower-site/blob/main/README.md">README.md</a>:</strong> the map. What each file does, in one screen.</li>
<li><strong><a href="https://github.com/jwlower/jwlower-site/blob/main/build/build.py">build/build.py</a>:</strong> the whole site generator. Read the "HOW THIS FILE WORKS" box, then the <code>page()</code> function. Every page goes through it. After that, the rest of the file is the same pattern, repeated once per page.</li>
<li><strong><a href="https://github.com/jwlower/jwlower-site/blob/main/styles.css">styles.css</a>:</strong> every colour, font, and layout. Open your site, right click anything, choose <strong>Inspect</strong>, and you'll see which rules apply to it.</li>
<li><strong><a href="https://github.com/jwlower/jwlower-site/blob/main/site.js">site.js</a>:</strong> the only JavaScript on the site, about 40 lines for the contact form. Nearly every line has a note.</li>
<li><strong><a href="https://github.com/jwlower/jwlower-site/blob/main/build/hero_art.py">build/hero_art.py</a>:</strong> the pixel pictures, drawn with maths instead of image files.</li>
<li><strong><a href="https://github.com/jwlower/jwlower-site/blob/main/build/posts.py">build/posts.py</a>:</strong> the blog posts, stored as a list of Python dictionaries.</li>
</ol>
<p><strong>Three tiny experiments.</strong> Each takes a minute. Change one thing, run <code>python build/build.py</code>, and refresh your browser:</p>
<ul class="check">
<li>In <code>build.py</code>, change the word <code>"Home"</code> in the <code>NAV</code> list. Every page's menu changes.</li>
<li>In <code>styles.css</code>, change <code>--yellow:#FFD600</code> to <code>--yellow:#ff6b6b</code>. Buttons, highlights, and the little squares by each heading turn coral. The pixel art stays yellow, because <code>hero_art.py</code> sets its own colours. That's a nice clue about which file controls what.</li>
<li>In <code>hero_art.py</code>, find <code>comps</code> in <code>wave_svg()</code> and change <code>(3, 22)</code> to <code>(3, 40)</code>. Look at the tutoring page: the wave and its middle bar both grow.</li>
</ul>
<p class="save"><strong>Save point:</strong> you've seen that editing a file plus one build command changes the site. That loop is the whole job.</p>

<h2 class="session">Level 3: Make it yours</h2>
<p class="level-meta">About 1 hour · Split it up: one page per sitting is fine</p>
<p>This level swaps my content for yours. My code is free to reuse, but my words, photos, and name aren't, so they all need to go. Tick these off as you go:</p>
<ul class="check">
<li><strong>Delete the file called <code>CNAME</code>.</strong> It contains my domain. If you leave it in, GitHub will try to serve your site at my address.</li>
<li><strong>In <code>build/build.py</code>, set <code>FORM_ENDPOINT = ""</code>.</strong> Otherwise your visitors' messages get sent to me. You'll set up your own in level 5.</li>
<li>Still in the settings at the top: change <code>SITE</code> to <code>"https://YOUR-USERNAME.github.io/my-site"</code>, and <code>EMAIL</code> to your email address.</li>
<li>Edit <code>PERSON</code>: your name, your job title, your links.</li>
<li>Rewrite each page's text in <code>build.py</code>: Home, then About, then the rest. Rename or delete pages you don't need (remove them from <code>NAV</code> too).</li>
<li>In <code>build/posts.py</code>, delete my posts. Keep one as a template and rewrite it as your first post. If you delete the Fourier lesson, also delete the <code>from lesson_fourier import</code> line at the top.</li>
<li>Put your own photo in <code>img/</code>, or delete the <code>&lt;img&gt;</code> lines.</li>
<li>Pick your colours: change the variables at the top of <code>styles.css</code>.</li>
<li>Keep the <code>LICENSE</code> file. The MIT licence asks you to keep that notice with code you copied. Change its second half so your content is yours.</li>
</ul>
<p><strong>The leftovers trick:</strong> in VS Code, press <strong>Ctrl+Shift+F</strong> (<strong>Cmd+Shift+F</strong> on a Mac) and search the whole folder for <code>Jacob</code>, then <code>jwlower</code>. Fix whatever turns up, apart from the licence.</p>
<p class="save"><strong>Save point:</strong> you build, open <code>index.html</code>, and see your name, your words, and your colours. The search finds nothing of mine except the licence.</p>
<details class="answers"><summary>Stuck?</summary>
<p><strong>The build crashes with a "SyntaxError":</strong> Python tells you the file and line number. It's almost always a missing quote mark or bracket near that line, or the line just above it.</p>
<p><strong>A page went blank:</strong> check that every triple-quoted HTML string still starts and ends with three double quote marks: <code>&quot;&quot;&quot;</code>.</p>
<p><strong>It's taking forever:</strong> that's normal. Writing about yourself is the hardest part of this whole guide. Do one page, hit the save point, and come back tomorrow.</p>
</details>

<h2 class="session">Level 4: Put it online</h2>
<p class="level-meta">About 10 minutes, plus a couple of minutes of waiting</p>
<ol>
<li>Save a snapshot of your work and send it to GitHub:
<pre><code>git add -A
git commit -m "My website"
git push -u origin main</code></pre></li>
<li>On GitHub, open your <code>my-site</code> repository and go to <strong>Settings › Pages</strong>.</li>
<li>Under "Build and deployment", set <strong>Source</strong> to <strong>Deploy from a branch</strong>. Pick <strong>main</strong> and <strong>/ (root)</strong>, then click <strong>Save</strong>.</li>
<li>Wait a minute or two, then refresh. The page shows a link: <code>https://YOUR-USERNAME.github.io/my-site/</code></li>
</ol>
<p class="save"><strong>Save point:</strong> open that link on your phone. You have a website! Everything after this is a bonus.</p>
<details class="answers"><summary>Stuck?</summary>
<p><strong>The push asks for a password and rejects it:</strong> GitHub stopped accepting passwords for Git. Install <a href="https://cli.github.com">GitHub CLI</a>, run <code>gh auth login</code>, follow the steps in your browser, then push again.</p>
<p><strong>The link shows a 404 page:</strong> wait a few more minutes. If it's still there, check that <code>index.html</code> is in the top folder of the repository, not inside another folder.</p>
<p><strong>"Updates were rejected":</strong> your GitHub repository isn't empty. Run <code>git pull origin main --allow-unrelated-histories</code>, then push again.</p>
</details>

<h2 class="session">Level 5: Add the contact form</h2>
<p class="level-meta">About 10 minutes · You need: level 4</p>
<p>GitHub Pages can only hand out files. It can't receive messages. So the form sends them to <a href="https://formspree.io">Formspree</a>, which emails them to you. The free plan covers 50 messages a month, which is plenty for a personal site.</p>
<ol>
<li>Sign up at Formspree and create a new form. Copy its address. It looks like <code>https://formspree.io/f/abcd1234</code>.</li>
<li>In <code>build/build.py</code>, paste it in: <code>FORM_ENDPOINT = "https://formspree.io/f/abcd1234"</code>.</li>
<li>Build, then <code>add</code>, <code>commit</code>, and <code>push</code> like in level 4.</li>
<li>Fill in the form on your live site and send yourself a test. The first time, Formspree may ask you to confirm your email address.</li>
</ol>
<p class="save"><strong>Save point:</strong> your test message lands in your inbox.</p>
<p>Curious how it works? <code>site.js</code> walks through it line by line, including the hidden "honeypot" field that catches spam bots.</p>
<h3>What if you run out?</h3>
<p>Formspree emails you when you've used 50%, 75%, and 90% of your monthly messages, so it won't sneak up on you. Past the limit, new messages stop reaching your inbox until the count resets next month. If Formspree turns a message away, <code>site.js</code> shows the visitor your email address instead, so nobody hits a dead end.</p>
<p>Honestly, 50 real messages a month would be a great problem to have. If you ever get there, pick one:</p>
<ol>
<li><strong>Upgrade Formspree.</strong> Nothing else changes. Same form, same code, a bigger monthly allowance.</li>
<li><strong>Switch to another form service.</strong> There are several, and some have bigger free plans (check their current limits before you sign up). Most work the same way: paste their address into <code>FORM_ENDPOINT</code>. Some also ask you to add one hidden field with a key.</li>
<li><strong>Use email instead.</strong> Set <code>FORM_ENDPOINT = ""</code>. The button then opens the visitor's email app with their message already written. No limits and no sign-ups, but it's clunky for people who only use email in a browser.</li>
<li><strong>Do nothing.</strong> Your email address is already listed right next to the form, so people can always write to you directly.</li>
</ol>

<h2 class="session">Level 6: Your own domain (optional)</h2>
<p class="level-meta">About 20 minutes of clicking, then up to a day of waiting · Costs: a yearly domain fee</p>
<p>This turns <code>your-username.github.io/my-site</code> into <code>yourname.com</code>. It's the only part that costs money.</p>
<ol>
<li><strong>Buy a domain</strong> from any domain registrar.</li>
<li><strong>Tell your repository about it.</strong> Make a file called <code>CNAME</code> (capital letters, no extension) with just your domain inside, like <code>yourname.com</code>. Commit and push it.</li>
<li><strong>Point the domain at GitHub.</strong> In your registrar's DNS settings, add four <strong>A</strong> records for <code>@</code>, one for each of these addresses:
<pre><code>185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153</code></pre>
Then add a <strong>CNAME</strong> record for <code>www</code> that points to <code>YOUR-USERNAME.github.io</code>.</li>
<li><strong>Wait.</strong> This bit can take anywhere from a few minutes to a few hours. Go do something else.</li>
<li>In <strong>Settings › Pages</strong>, tick <strong>Enforce HTTPS</strong> once it's available. GitHub says that can take up to 24 hours.</li>
<li>Change <code>SITE</code> in <code>build.py</code> to <code>"https://yourname.com"</code>, then build and push one more time.</li>
</ol>
<p class="save"><strong>Save point:</strong> <code>https://yourname.com</code> shows your site, with the padlock in the address bar.</p>
<details class="answers"><summary>Stuck?</summary>
<p><strong>"Enforce HTTPS" is greyed out:</strong> GitHub is still getting your security certificate. Give it more time. If it's still greyed out after a day, delete any other A or AAAA records for <code>@</code> that your registrar added on its own.</p>
<p><strong>The domain shows the registrar's parking page:</strong> the DNS change hasn't spread yet. Wait, and try in a private browser window.</p>
</details>

<h2>The everyday loop</h2>
<p>Once it's set up, every change you ever make is the same five steps:</p>
<ol>
<li><strong>Edit</strong> a file.</li>
<li><strong>Build:</strong> <code>python build/build.py</code></li>
<li><strong>Look:</strong> refresh <code>index.html</code> in your browser.</li>
<li><strong>Save:</strong> <code>git add -A</code> then <code>git commit -m "what you changed"</code></li>
<li><strong>Ship:</strong> <code>git push</code>, and it's live in about a minute.</li>
</ol>
<p>That's the whole job. If you build a site with this, <a href="#contact">send me the link</a>. I'd love to see it.</p>
""",
    },
    {
        "slug": "fourier-transform-lesson-plan",
        "title": "Free lesson plan: the Fourier transform in two sessions",
        "date": "2026-12-21",
        "category": "Free resource",
        "summary": "Two one-hour tutoring sessions on the Fourier transform, built from real sessions: timings, tutor questions, worked examples, figures, a glossary, and practice problems with answers.",
        "math": True,
        "body": FOURIER_BODY,
    },
    {
        "slug": "counting-what-matters-messy-video",
        "title": "Counting what matters: computer vision on messy, real-world video",
        "date": "2026-03-03",
        "category": "Talk notes",
        "summary": "Notes from my guest lecture in a UVic computer vision course: why detecting objects frame by frame isn't enough, and what changes when the footage is real.",
        "math": False,
        "body": """
<p class="lede">In March, I gave a guest lecture in an upper-level computer vision course at the University of Victoria. The course covers the algorithms; I was there to talk about what happens when you point them at real footage. Two of the graduate researchers I've co-authored with joined to answer questions about their own work. These are the ideas I most wanted students to leave with.</p>

<h2>Real video is not a benchmark</h2>
<p>Course datasets are tidy: good lighting, centred objects, clean labels. Field video is the opposite. Cameras get wet, light changes by the minute, things are half out of frame, and the event you care about can be rare. A model that scores well on a benchmark can still struggle here, and the gap is usually in the data, not the architecture.</p>
<p>The practical lesson: before tuning a model, look at a lot of the actual footage. Ten minutes of watching usually tells you more than ten hours of hyperparameter search.</p>

<h2>Detection is not the same as counting</h2>
<p>Students often assume that once you can detect an object in one frame, counting is easy: detect, then add up. In video, it isn't. The same object shows up in hundreds of frames, disappears behind something and comes back, or passes through without being the thing you need to count.</p>
<p>That was the core of the <a href="https://doi.org/10.21428/d82e957c.1f26ea11">TrapCounter paper</a> (CRV 2025), which I co-authored with the UVic team. It counts fishing traps in video by combining three pieces:</p>
<ol>
<li><strong>Detection</strong> finds candidate objects in each frame.</li>
<li><strong>Tracking</strong> links detections across frames, so one object counts once instead of hundreds of times.</li>
<li><strong>Optical flow</strong> captures how things move, which helps tell an object that is actively in use from one that is just sitting in view.</li>
</ol>
<p>None of those pieces is new on its own. The value is in combining them to answer the question people actually ask, which is a count, not a box around an object.</p>

<h2>Measure what the user cares about</h2>
<p>A detector's accuracy and a count's accuracy are different numbers. If the end user needs a count per video, evaluate the count. It's easy to improve a model's score while the number people rely on stays the same, or gets worse.</p>

<h2>Release your data when you can</h2>
<p>The TrapCounter work came with a public dataset so others can test their methods on the same problem. If your course project or thesis builds a dataset, think about whether it can be shared. It makes the work more useful and much easier for others to build on.</p>

<h2>Questions students asked</h2>
<p>Most questions were about the gap between research and production: how much time goes into data versus models (most of it into data), and how you know when a model is "good enough" to put in front of people (when it saves them time without hiding errors they would otherwise catch).</p>

<p class="note">If you're working on a computer vision problem with real-world video and want a second opinion, <a href="../../consulting/">I'm happy to take a look</a>.</p>
""",
    },
    {
        "slug": "classroom-to-production-advice",
        "title": "From the classroom to production: notes for data science students",
        "date": "2026-01-21",
        "category": "Talk notes",
        "summary": "What I told a UVic graduate class about applying data science at work, working with researchers, and making a co-op application stand out.",
        "math": False,
        "body": """
<p class="lede">In January, I spoke to a professional development class for UVic's Master of Engineering students in Applied Data Science and in Telecommunications and Information Security. The brief was to talk about what applied data science looks like in industry, and to give advice on landing a co-op. One of the graduate researchers I've published with came along to talk about his papers. Here's the gist.</p>

<h2>Most of the work is not the model</h2>
<p>In class, the dataset arrives clean, and the interesting part is the model. At work, it's closer to the reverse. A lot of the time goes into finding the right data, understanding how it was collected, cleaning it, and building the tooling to label more of it. The model is often the shortest part of the project.</p>
<p>That's not a complaint. Understanding the data is where you find out what the problem really is, and it's often where the biggest improvements come from.</p>

<h2>Prototypes are not products</h2>
<p>A notebook that works on your laptop is a great start. A tool that someone else uses every day needs much more: it has to handle bad input, run without you, explain itself when something looks wrong, and be easy to update. Learning to close that gap is one of the most valuable skills you can bring to a team.</p>

<h2>Working with researchers is a superpower</h2>
<p>Some of the best work I've been part of came from collaborating with university researchers. Industry brings real problems and real data. Researchers bring methods and the time to explore them properly. The trick is translating between the two: turning a business question into a research question, and turning a paper back into something a team can ship.</p>

<h2>How to stand out in a co-op application</h2>
<p>I help review co-op applications, so I was asked what makes one stand out. My answers:</p>
<ul>
<li><strong>Show one project end to end.</strong> One project where you found the data, cleaned it, built something, and explained the result beats five tutorials.</li>
<li><strong>Explain your choices.</strong> "I tried X, it failed because Y, so I did Z" tells me far more than a list of libraries.</li>
<li><strong>Make it easy to see.</strong> A short README, a few plots, and a link that works go a long way.</li>
<li><strong>Tailor it.</strong> Two sentences showing you understand what the team does are worth more than a generic cover letter.</li>
<li><strong>Be curious in the interview.</strong> Good questions about the work are one of the strongest signals there is.</li>
</ul>

<h2>The question I liked most</h2>
<p>Someone asked how you keep learning once school ends. My answer: pick problems slightly beyond what you know, and teach what you learn. Explaining something to someone else is the fastest way to find out whether you actually understand it. It's a big part of why I tutor.</p>

<p class="note">If you're a student working through data science, programming, or math courses, <a href="../../tutoring/">I tutor those too</a>.</p>
""",
    },
    {
        "slug": "explaining-computer-vision-at-a-tech-showcase",
        "title": "Explaining computer vision to everyone at a tech showcase",
        "date": "2025-11-21",
        "category": "Talk notes",
        "summary": "A day explaining computer vision to the public at Discover Techtoria, and what I learned about making technical work make sense to anyone.",
        "math": False,
        "body": """
<p class="lede">In November, I helped run a booth at Discover Techtoria, the annual public showcase of Victoria's tech sector. Over one day, we explained computer vision to students, engineers, and people from all kinds of other fields. It turned into one of the most useful days I've had for learning how to explain my own work.</p>

<h2>Start with what people can see</h2>
<p>Nobody walks up to a booth wanting to hear about neural networks. They want to know what the thing does. So we led with video: here's the footage, here's what the computer picks out, here's what a person would otherwise have to do by hand. Once people see it working, they ask the "how" questions themselves.</p>

<h2>Have three versions of every explanation</h2>
<p>The same question needed different answers depending on who asked:</p>
<ul>
<li><strong>For a student:</strong> "We teach the computer what things look like by showing it lots of examples, like flashcards."</li>
<li><strong>For a curious visitor:</strong> "It learns patterns from thousands of labelled images, then finds those patterns in new video."</li>
<li><strong>For an engineer:</strong> detection models, tracking across frames, and why evaluation on real footage matters more than benchmark scores.</li>
</ul>
<p>Having all three ready meant nobody got lost and nobody got bored.</p>

<h2>Honesty about limits builds trust</h2>
<p>The most engaged conversations came from being upfront about what the technology can't do yet: bad lighting, unusual angles, rare events. People trust a tool more when they know where its edges are. It's the same with clients and students: saying "here's where this breaks" earns more credibility than overselling.</p>

<h2>Showcases lead to things</h2>
<p>I also ran into one of my former professors at the event. That conversation led to two guest lectures at UVic in early 2026, which I've written about separately. If you're on the fence about showing your work in public, do it. You never know who'll stop by.</p>

<p class="note">Want help explaining what your data or your model is doing? <a href="../../consulting/">That's a big part of what I do</a>.</p>
""",
    },
]
