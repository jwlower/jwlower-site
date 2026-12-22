"""Blog posts and free resources for the Writing section.

Each post is a dict. `body` is plain HTML so the site needs no extra
libraries to build. Posts marked `math: True` load KaTeX so that
$$ ... $$ (display) and \\( ... \\) (inline) render as equations.
"""
from lesson_fourier import BODY as FOURIER_BODY

# ---------------------------------------------------------------------------
# Posts, newest first
# ---------------------------------------------------------------------------
POSTS = [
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
