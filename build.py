#!/usr/bin/env python3
"""Build the portfolio's static HTML pages.

No dependencies: run `python3 build.py` from this folder and every page is
rewritten from the content below. Edit text here, not in the generated HTML.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://shri0777.github.io/My-Portfolio/"   # change if you add a custom domain
BASE_404 = "/My-Portfolio/"                             # absolute base used only by 404.html

NAME = "Shri Menakshi Sundaram V"
SHORT = "Shri Sundaram"
EMAIL = "smmeenakshisundarm@gmail.com"
GITHUB = "https://github.com/Shri0777"
LINKEDIN = "https://www.linkedin.com/in/shri-menakshi-sundaram-v-747935314"
CV_PDF = "assets/Shri-Menakshi-Sundaram-V-Resume.pdf"
TOTAL_TESTS = 409 + 38 + 21   # AI Content Automater + FindIt + Heart Disease Prediction (committed on GitHub)

# ------------------------------------------------------------------ icons
I = {
    "arrow": '<svg class="ic i-arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "down": '<svg class="ic i-down" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 2.5v11M3.5 9 8 13.5 12.5 9" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "ne": '<svg class="ic i-ne" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4.5 11.5 11.5 4.5M5.5 4.5h6v6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "up": '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 13.5v-11M3.5 7 8 2.5 12.5 7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "plus": '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 2.5v11M2.5 8h11" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "check": '<svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="m2.5 6.3 2.3 2.2 4.7-5" stroke="#15233F" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

def e(s: str) -> str:
    return html.escape(s, quote=True)

# ------------------------------------------------------------------ projects
PROJECTS = [
    {
        "slug": "ai-content-automater",
        "name": "AI Content Automater",
        "h1": "AI Content <em>Automater</em>",
        "year": "2026",
        "kind": "Personal project",
        "repo": "https://github.com/Shri0777/ai-content-automater",
        "short": "Django content pipeline",
        "card": "Research, drafting, review and publishing in one Django workflow. Nothing goes live until a person approves it.",
        "lead": "A Django app that takes a post from research to publishing, with an automated review and a human approval step before anything goes live.",
        "num": 409, "dec": 0, "unit": "tests", "num_label": "automated tests in the repo",
        "metric": "409 automated tests",
        "tags": ["Django", "Celery", "PostgreSQL"],
        "stack": "Python · Django 5.1 · PostgreSQL · Celery · Redis · Docker · GitHub Actions",
        "img": "aca-dashboard", "img_alt": "AI Content Automater dashboard showing total content, items waiting for review, approved items and recent posts.",
        "img_cap": "The dashboard, running on my machine with sample posts.",
        "others": [("2", "max auto-corrections"), ("6", "Django apps"), ("4", "publish targets")],
        "toc": [("problem", "The problem"), ("how", "How it works"), ("built", "How it's built"), ("check", "Check it yourself")],
        "body": f"""
<p>Writing a good post takes research, a draft, a careful read and a final yes. I built this to automate the slow parts while a person keeps the final yes.</p>
<h2 id="problem">The problem</h2>
<p>Fully automatic AI posting is fast but risky: a model can invent a claim and nobody reads it before it goes out. Doing everything by hand is safe but slow. The app sits in between.</p>
<h2 id="how">How it works</h2>
<ul>
<li><b>Research:</b> collects sources from RSS and Atom feeds and Google News.</li>
<li><b>Draft:</b> an AI model writes a first version from the brief and the sources.</li>
<li><b>Review:</b> an automated review rates relevance, evidence, factual consistency and clarity, and lists claims without a source.</li>
<li><b>Correct:</b> the draft is corrected at most twice, then reviewed again.</li>
<li><b>Approve:</b> a person approves one specific version. Nothing publishes without it.</li>
<li><b>Publish:</b> to LinkedIn, Facebook, X or Buffer. Each platform succeeds or fails on its own, so one failure doesn't block the rest.</li>
</ul>
<figure><div class="frame"><img src="{{R}}assets/img/aca-review.webp" alt="A post's workspace with the brief, the post copy and a passed AI quality review." loading="lazy" width="1800" height="1138"></div><figcaption>A post's workspace: the brief, the copy, the AI review and the approval step.</figcaption></figure>
<h2 id="built">How it's built</h2>
<ul>
<li>Every edit creates a new version that can't be changed, so the full history stays.</li>
<li>Text and image providers are swapped through settings (OpenAI-compatible APIs, NVIDIA NIM, FLUX).</li>
<li>Platform credentials are encrypted at rest with Fernet.</li>
<li>Campaigns run in the background on a schedule with Celery and Redis.</li>
<li>Each workflow step is written to an audit log.</li>
<li>GitHub Actions runs the tests against PostgreSQL and Redis on every push.</li>
</ul>
<figure><div class="frame"><img src="{{R}}assets/img/aca-versions.webp" alt="Version history page listing version 2 as the approved correction and version 1 as the first AI draft." loading="lazy" width="1800" height="1138"></div><figcaption>Version history: the first draft and the approved correction are both kept.</figcaption></figure>
<h2 id="check">Check it yourself</h2>
<p>The README covers setup: Python 3.12, PostgreSQL and a <code>.env</code> file. Then:</p>
<pre>git clone https://github.com/Shri0777/ai-content-automater
cd ai-content-automater
python manage.py migrate
python manage.py test        <span class="c"># 409 tests</span></pre>
""",
        "gallery": [],
    },
    {
        "slug": "heart-disease-prediction",
        "name": "Heart Disease Prediction",
        "h1": "Heart Disease <em>Prediction</em>",
        "year": "2026",
        "kind": "Personal project · Machine learning",
        "repo": "https://github.com/Shri0777/Heart-Disease-Prediction",
        "short": "ML model comparison",
        "card": "Three models compared on 303 patient records, with leakage-free pipelines and a Streamlit dashboard.",
        "lead": "Three models compared on the UCI Cleveland dataset, with preprocessing that can't leak test data and a Streamlit dashboard for predictions.",
        "num": 0.967, "dec": 3, "unit": "ROC-AUC", "num_label": "best ROC-AUC (Logistic Regression)",
        "metric": "0.967 ROC-AUC",
        "tags": ["scikit-learn", "XGBoost", "Streamlit"],
        "stack": "Python · scikit-learn · XGBoost · pandas · Streamlit · pytest",
        "img": "hd-roc", "img_alt": "ROC curves for Logistic Regression, Decision Tree and XGBoost on the held-out test set.",
        "img_cap": "ROC curves on the held-out test set, from the repo's report.",
        "others": [("91.8%", "XGBoost accuracy"), ("303", "patient records"), ("21", "tests")],
        "toc": [("problem", "The problem"), ("how", "How it works"), ("results", "The results"), ("check", "Check it yourself")],
        "body": f"""
<p>A machine learning project done carefully rather than quickly: clean data loading, no leakage, a fair comparison and an honest limit on what the result means.</p>
<h2 id="problem">The problem</h2>
<p>The UCI Cleveland dataset has 303 patient records with 13 clinical features. The question: how well do a simple model and two stronger ones separate patients with and without heart disease, measured on data they never saw?</p>
<h2 id="how">How it works</h2>
<ul>
<li>Loads the raw data, turns <code>?</code> into missing values, removes duplicates and makes the target binary.</li>
<li>Splits 80/20 with stratification and a fixed seed: 242 patients to train, 61 to test.</li>
<li>Imputation, one-hot encoding and scaling live inside scikit-learn pipelines fitted on the training split only, so nothing leaks from the test set.</li>
<li>Trains Logistic Regression, a Decision Tree and XGBoost, then keeps the one with the best ROC-AUC (F1 as the fallback).</li>
<li>A Streamlit dashboard serves single-patient predictions, batch CSV scoring and the evaluation charts.</li>
</ul>
<h2 id="results">The results</h2>
<table>
<thead><tr><th>Model</th><th>Accuracy</th><th>Recall</th><th>ROC-AUC</th></tr></thead>
<tbody>
<tr class="best"><td>Logistic Regression (kept)</td><td class="n">88.5%</td><td class="n">92.9%</td><td class="n">0.967</td></tr>
<tr><td>XGBoost</td><td class="n">91.8%</td><td class="n">96.4%</td><td class="n">0.949</td></tr>
<tr><td>Decision Tree</td><td class="n">78.7%</td><td class="n">78.6%</td><td class="n">0.874</td></tr>
</tbody>
</table>
<p>XGBoost has the best accuracy, but the selection rule is ROC-AUC, so Logistic Regression is the saved model. With 61 test patients, the gap between the top two is small.</p>
<figure><div class="frame"><img src="{{R}}assets/img/hd-metrics.webp" alt="Bar chart comparing accuracy, precision, recall, F1 and ROC-AUC for the three models." loading="lazy" width="1600" height="951"></div><figcaption>All five metrics side by side, from the repo's report.</figcaption></figure>
<p class="note">An educational project, not a medical diagnostic tool.</p>
<h2 id="check">Check it yourself</h2>
<pre>git clone https://github.com/Shri0777/Heart-Disease-Prediction
cd Heart-Disease-Prediction
pip install -r requirements.txt
python -m src.train_model
python -m pytest -q          <span class="c"># 21 tests</span>
streamlit run app.py</pre>
""",
        "gallery": [],
    },
    {
        "slug": "findit",
        "name": "FindIt",
        "h1": "Find<em>It</em>",
        "year": "2026",
        "kind": "Personal project",
        "repo": "https://github.com/Shri0777/FindIt",
        "short": "Lost-and-found portal",
        "card": "A campus lost-and-found portal: report an item, search and filter listings, then mark it returned.",
        "lead": "A campus lost-and-found portal built with Django: report an item, search and filter listings, and mark it returned.",
        "num": 38, "dec": 0, "unit": "tests", "num_label": "automated tests, all passing",
        "metric": "38 tests, all passing",
        "tags": ["Django", "SQLite", "Pillow"],
        "stack": "Python · Django 5.2 · SQLite · Pillow · HTML and CSS",
        "img": "findit-browse", "img_alt": "FindIt browse page with report counts, a search bar with filters and item cards.",
        "img_cap": "The browse page, running on my machine with sample reports.",
        "others": [("5 MB", "upload limit"), ("7", "categories"), ("0", "JS frameworks")],
        "toc": [("problem", "The problem"), ("how", "How it works"), ("built", "How it's built"), ("check", "Check it yourself")],
        "body": f"""
<p>On a campus, lost-and-found is spread across offices, security desks and group chats. FindIt puts it on one simple page anyone can use.</p>
<h2 id="problem">The problem</h2>
<p>Someone who loses an item has no single place to check, and someone who finds one has no easy way to tell everyone. Both end up asking around.</p>
<h2 id="how">How it works</h2>
<ul>
<li>Anyone can report a lost or found item with a title, category, location, date, optional contact and an optional photo.</li>
<li>Search matches titles and descriptions, combined with type and category filters that stay in the URL.</li>
<li>Each item has a "Mark as returned" button: a CSRF-protected POST that's safe to click twice.</li>
<li>A stats bar shows total, open and returned reports straight from the database.</li>
</ul>
<figure><div class="frame"><img src="{{R}}assets/img/findit-report.webp" alt="Report form with fields for title, type, category, location, date, contact and photo." loading="lazy" width="1800" height="1159"></div><figcaption>The report form, with hints under each field.</figcaption></figure>
<h2 id="built">How it's built</h2>
<ul>
<li>Server-side validation, including rejecting dates in the future.</li>
<li>Uploads are opened with Pillow to check they're real images (JPEG, PNG, WebP or GIF), with a 5 MB limit.</li>
<li>Status and timestamps can't be set from the form.</li>
<li>No frontend framework and no external services: Django templates, SQLite and plain CSS.</li>
<li>Visible keyboard focus and support for reduced motion.</li>
</ul>
<figure><div class="frame"><img src="{{R}}assets/img/findit-item.webp" alt="Item detail page with the description, report details and the Mark as Returned action." loading="lazy" width="1800" height="1159"></div><figcaption>An item page, with the "Mark as returned" action.</figcaption></figure>
<h2 id="check">Check it yourself</h2>
<pre>git clone https://github.com/Shri0777/FindIt
cd FindIt
pip install -r requirements.txt
python manage.py migrate
python manage.py test        <span class="c"># 38 tests</span>
python manage.py runserver</pre>
""",
        "gallery": [],
    },
]
P = {p["slug"]: p for p in PROJECTS}

# ------------------------------------------------------------------ shared chrome
NAV = [("journey/", "Journey"), ("projects/", "Projects"), ("writing/", "Writing"), ("about/", "About"), ("#contact", "Contact")]

def head(r, title, desc, path, extra=""):
    url = SITE_URL + path
    og = SITE_URL + "assets/img/og-image.jpg"
    return f"""<!doctype html>
<html lang="en-IN" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.replace("no-js","js")</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#F4F6F9">
<meta name="author" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}, Java backend engineering student">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og}">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
{extra}</head>
"""

def header(r, current, home=False, contact=True):
    def link(href, label):
        h = (href if contact else r + href) if href.startswith("#") else r + href
        cur = ' aria-current="page"' if label == current else ""
        return f'<a href="{h}"{cur} data-cursor="Open">{label}</a>'
    nav = "".join(link(h, l) for h, l in NAV)
    mnav = "".join(f'<a href="{(h if contact else r + h) if h.startswith("#") else (r + h or "./")}">{l}</a>' for h, l in [("", "Home")] + NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="pt is-loading" aria-hidden="true"><span class="pt__name">{NAME}</span><span class="pt__bar"></span></div>
<div class="cursor is-hidden" aria-hidden="true"><div class="cursor__dot"></div><span class="cursor__label"></span></div>
<header class="site-header">
  <div class="container site-header__in">
    <a class="logo" href="{r or './'}" data-cursor="Home">{NAME}</a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="hdr-actions">
      <a class="hdr-mail" href="mailto:{EMAIL}" data-cursor="Write">{EMAIL}</a>
      <a class="btn btn--sm" href="{r}{CV_PDF}" download data-cursor="Download">Download CV</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mmenu">Menu</button>
    </div>
  </div>
</header>
<div class="mmenu" id="mmenu" role="dialog" aria-modal="true" aria-label="Menu">
  <button class="mmenu__close" type="button">Close</button>
  <nav aria-label="Mobile">{mnav}</nav>
  <div class="mmenu__foot">
    <a class="btn btn--solid" href="{r}{CV_PDF}" download>Download CV {I['down']}</a>
    <a class="link-arrow" href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</div>
"""

def contact_section(r):
    return f"""<section class="section contact-sec" id="contact" aria-labelledby="contact-title">
  <div class="container">
    <div class="contact" data-dark>
      <div class="contact__media"><img src="{r}assets/img/contact.webp" alt="" loading="lazy" width="928" height="1152"></div>
      <div class="contact__panel">
        <span class="label"><i class="dot"></i>Let's talk</span>
        <h2 class="h-lg" id="contact-title">Send the role.<br>I'll <em>read</em> it.</h2>
        <p class="copy">A short email is enough: the team, the role and the dates. I'm looking for software engineering internships and entry-level backend roles, with a focus on Java and cloud systems.</p>
        <span class="badge">OPEN TO INTERNSHIPS</span>
        <div class="crow-list">
          <a class="crow" href="mailto:{EMAIL}" data-cursor="Write"><span class="n">01</span><span class="t">Email me</span><span class="v">{EMAIL}</span>{I['arrow']}</a>
          <a class="crow" href="{r}{CV_PDF}" download data-cursor="Download"><span class="n">02</span><span class="t">Download CV</span><span class="v">PDF · 1 page</span>{I['ne']}</a>
        </div>
        <div class="contact__foot"><span class="mono"><i></i>Coimbatore, India · IST (UTC+5:30)</span></div>
      </div>
    </div>
  </div>
</section>
"""

def footer(r, contact=True):
    return f"""<footer class="site-footer" data-dark>
  <div class="container">
    <a href="{r or './'}" class="fname" data-cursor="Go home">{NAME}</a>
    <div class="frule"></div>
    <div class="fgrid">
      <div class="fid">
        <p class="frole">Java backend engineering · B.Tech CSBS student</p>
        <div class="fdl">
          <div><span class="mono">Based in</span><span>Coimbatore, India</span></div>
          <div><span class="mono">Email</span><a href="mailto:{EMAIL}" data-cursor="Write">{EMAIL}</a></div>
        </div>
      </div>
      <div><h4>Site</h4><ul><li><a href="{r}journey/" data-cursor="Open">Journey</a></li><li><a href="{r}projects/" data-cursor="Open">Projects</a></li><li><a href="{r}writing/" data-cursor="Open">Writing</a></li><li><a href="{r}about/" data-cursor="Open">About</a></li><li><a href="{"" if contact else r}#contact">Contact</a></li></ul></div>
      <div><h4>More</h4><ul><li><a href="{r}resume/" data-cursor="Open">Resume</a></li><li><a href="{r}{CV_PDF}" download data-cursor="Download">CV (PDF)</a></li></ul></div>
      <div><h4>Elsewhere</h4><ul><li><a href="{LINKEDIN}" target="_blank" rel="noopener" data-cursor="LinkedIn">LinkedIn</a></li><li><a href="{GITHUB}" target="_blank" rel="noopener" data-cursor="GitHub">GitHub</a></li></ul></div>
      <div class="fnow"><h4>Right now</h4><p class="serif">Open to internships and placement roles.</p><span class="clock"><i></i>Coimbatore <b data-clock></b><span class="m">local time</span></span></div>
    </div>
    <div class="fbottom">
      <span>© <span data-year>2026</span> {NAME}. Coimbatore, India.</span>
      <div class="right"><span class="muted">Hand-built, hosted on GitHub Pages</span><a class="totop" href="#main" data-top data-cursor="To top">Back to top <i>{I['up']}</i></a></div>
    </div>
  </div>
</footer>
"""

def page(r, title, desc, path, current, main, home=False, extra_head="", contact=True, body_class=""):
    cls = " ".join(c for c in ["is-home at-top" if home else "", body_class] if c)
    return (head(r, title, desc, path, extra_head)
            + f'<body class="{cls}">\n' + header(r, current, home, contact)
            + f'<main id="main">\n{main}\n</main>\n'
            + (contact_section(r) if contact else "")
            + footer(r, contact)
            + f'<script src="{r}assets/js/site.js" defer></script>\n</body>\n</html>\n')

def count(n, dec=0):
    shown = f"{n:.{dec}f}" if dec else f"{n:,}"
    return f'<span data-count="{n}" data-dec="{dec}">{shown}</span>'

def pills(tags, cls="pill"):
    return '<div class="pills">' + "".join(f'<span class="{cls}">{e(t)}</span>' for t in tags) + "</div>"

# ------------------------------------------------------------------ home
def home():
    r = ""
    rows = [
        ("journey/", "2024 to now", "KGiSL", "B.Tech CSBS", "Coimbatore"),
        ("projects/ai-content-automater/", "2026", "AI Content Automater", "Django pipeline", "Personal"),
        ("projects/heart-disease-prediction/", "2026", "Heart Disease Prediction", "ML comparison", "Personal"),
        ("projects/findit/", "2026", "FindIt", "Lost-and-found portal", "Personal"),
        ("journey/", "2025", "NPTEL", "Digital Marketing in the AI Era", "Online"),
    ]
    jrows = "".join(
        f'<a class="jrow" href="{r}{h}" data-cursor="Highlight"><span class="when">{w}</span><span class="what"><b class="hl hl--hover">{e(n)}</b> · {e(role)}</span><span class="where">{where}</span>{I["arrow"]}</a>'
        for h, w, n, role, where in rows)

    strip_items = [
        ("AI Content Automater", "aca-dashboard-thumb", "409 automated tests", "projects/ai-content-automater/"),
        ("FindIt", "findit-browse-thumb", "38 tests, all passing", "projects/findit/"),
        ("Heart Disease Prediction", "hd-roc-thumb", "0.967 ROC-AUC", "projects/heart-disease-prediction/"),
        ("NPTEL", None, "85% final score", "journey/"),
        ("KGiSL", None, "B.Tech CSBS · 2028", "journey/"),
    ]
    def sset(hidden):
        out = []
        for n, img, m, h in strip_items:
            im = f'<img src="{r}assets/img/{img}.webp" alt="" width="76" height="56" loading="lazy">' if img else ""
            tab = ' tabindex="-1"' if hidden else ""
            out.append(f'<a class="strip__item" href="{r}{h}" data-cursor="View"{tab}><span class="serif">{e(n)}</span>{im}<span class="metric">{e(m)}</span></a><span class="strip__sep"></span>')
        return f'<div class="strip__set"{" aria-hidden=\"true\"" if hidden else ""}>' + "".join(out) + "</div>"

    cards = []
    for i, p in enumerate(PROJECTS):
        cards.append(f"""<div class="stack__item"><article class="pcard">
  <div class="pcard__text">
    <span class="pcard__meta">0{i+1} • {p['year']}</span>
    <h3>{e(p['name'])}</h3>
    <p class="desc">{e(p['card'])}</p>
    <div class="pcard__result"><span class="mono">The number</span><div class="num">{count(p['num'], p['dec'])} {e(p['unit'])}</div></div>
    <div class="pcard__foot">{pills(p['tags'])}<a class="btn btn--sm" href="{r}projects/{p['slug']}/" data-cursor="Open">See the project {I['arrow']}</a></div>
  </div>
  <a class="pcard__media{' pcard__media--contain' if p['slug']=='heart-disease-prediction' else ''}" href="{r}projects/{p['slug']}/" data-cursor="Open" tabindex="-1" aria-hidden="true"><img src="{r}assets/img/{p['img']}.webp" alt="" loading="lazy" width="1600" height="1100"></a>
</article></div>""")

    work = [
        ("Data modelling", "Backend", "Used in AI Content Automater and FindIt", "Django models shaped around the workflow, like content versions that can never be edited in place.", "Django", "work-data"),
        ("Testing", "Quality", f"{TOTAL_TESTS} automated tests · 3 repos", "I test before I trust it: models, views, permissions and the awkward edge cases.", "unittest · pytest", "work-tests"),
        ("Background jobs", "Automation", "Used in AI Content Automater", "Celery and Redis run scheduled campaigns in the background, with a person approving before anything is published.", "Celery · Redis", "work-automation"),
        ("Machine learning", "Data", "Used in Heart Disease Prediction", "scikit-learn pipelines fitted on training data only, so the test set stays honest.", "scikit-learn", "work-ml"),
        ("Docker and CI", "DevOps", "Used in AI Content Automater", "Docker Compose for the app, PostgreSQL and Redis, and GitHub Actions running the tests on every push.", "Docker · GitHub Actions", "work-devops"),
        ("Always learning", "Learning", "In progress", "Java DSA, SQL and aptitude for placements; exploring AWS, Linux and DevOps.", "Java · DSA · SQL · AWS", "work-learning"),
    ]
    wrows = []
    for i, (t, cat, meta, desc, tag, img) in enumerate(work):
        op = " is-open" if i == 0 else ""
        wrows.append(f"""<div class="wrow{op}">
  <button class="wrow__head" type="button" aria-expanded="{'true' if i == 0 else 'false'}" aria-controls="w{i}" data-cursor="Open">
    <span class="wrow__num">0{i+1}</span><span class="wrow__title">{t}</span><span class="wrow__cat">{cat}</span><span class="wrow__btn">{I['plus']}</span>
  </button>
  <div class="wrow__panel" id="w{i}"><div class="wrow__inner"><div class="wrow__media">
    <img src="{r}assets/img/{img}.webp" alt="" loading="lazy" width="1584" height="672">
    <div class="wrow__card"><span class="meta"><i></i>{e(meta)}</span><p>{e(desc)}</p><span class="pill">{e(tag)}</span></div>
  </div></div></div>
</div>""")

    main = f"""<section class="hero" aria-label="Introduction">
  <div class="hero__media">
    <img src="{r}assets/img/portrait-1200.webp" srcset="{r}assets/img/portrait-720.webp 720w, {r}assets/img/portrait-1200.webp 1194w" sizes="(max-width: 980px) 100vw, 39vw" alt="Portrait of {NAME} in a navy blazer." width="1194" height="1600" fetchpriority="high">
    <div class="hero__cap"><span class="mono">Coimbatore • <span data-clock></span> IST</span><span class="serif">{NAME}</span></div>
  </div>
  <div class="hero__body">
    <span class="label" data-reveal><i class="dot ok"></i>Open to internships · Coimbatore, India</span>
    <h1 class="h-xl hero__name split" style="--d:.05s"><span class="line">Shri Menakshi</span> <span class="line">Sundaram V</span> <span class="line accent">Java backend</span> <span class="line accent">engineering.</span></h1>
    <p class="lead hero__intro" data-reveal style="--d:.35s">Third-year B.Tech CSBS student at KGiSL Institute of Technology, Coimbatore. My projects demonstrate Python/Django backend experience; I'm now focusing on Java, SQL, DSA and cloud engineering for placements.</p>
    <div class="hero__ctas" data-reveal style="--d:.45s">
      <a class="btn btn--solid" href="{r}{CV_PDF}" download data-cursor="Download">Download CV {I['down']}</a>
      <a class="btn" href="mailto:{EMAIL}" data-cursor="Write">Email me</a>
    </div>
    <div class="hero__list" data-reveal style="--d:.55s">
      <div class="jlist__head"><span class="mono">Journey</span><a class="link-arrow" href="{r}journey/" data-cursor="Open">Full journey {I['arrow']}</a></div>
      <div>{jrows}</div>
    </div>
  </div>
</section>

<div class="strip" aria-label="Headline numbers"><div class="strip__track">{sset(False)}{sset(True)}</div></div>

<section class="section" aria-labelledby="sel-title">
  <div class="container">
    <div class="sec-head">
      <div><span class="label" data-reveal><i class="dot"></i>Selected projects</span>
        <h2 class="h-lg split" id="sel-title">Projects I <em class="accent">built</em>, with the number to check.</h2></div>
      <div class="sec-head__side" data-reveal><p>Three builds, one card each. The number on each card comes from the repo itself, so you can check it.</p><a class="link-arrow" href="{r}projects/" data-cursor="Open">All projects {I['arrow']}</a></div>
    </div>
    <div class="stack">{''.join(cards)}</div>
  </div>
</section>

<section class="section" aria-labelledby="short-title">
  <div class="container intro">
    <div class="intro__media" data-reveal>
      <div class="intro__frame"><img src="{r}assets/img/portrait-720.webp" alt="{NAME}" loading="lazy" width="720" height="965"></div>
      <div class="intro__cap"><span class="serif">{NAME}</span><span class="mono">Backend · Student</span></div>
    </div>
    <div class="intro__body">
      <span class="label" data-reveal><i class="dot"></i>In short</span>
      <h2 class="h-lg split" id="short-title">Curious about AI, careful with <em class="accent">backends.</em></h2>
      <p data-reveal>I got into software through curiosity about AI and language models. Backend development is how I build those ideas properly: <span class="hl">designing the data, automating the workflow and shipping something real.</span></p>
      <p data-reveal>Outside code, I'm learning Carnatic vocals and Carnatic violin. I also take on small freelance builds under the name Zettaco.</p>
      <div class="stats" data-reveal>
        <div class="stat"><div class="num">{count(3)}</div><span class="mono">Public projects</span></div>
        <div class="stat"><div class="num">{count(TOTAL_TESTS)}</div><span class="mono">Automated tests</span></div>
        <div class="stat"><div class="num">2028</div><span class="mono">Graduating</span></div>
      </div>
      <div class="facts" data-reveal>
        <div class="facts__row"><span class="mono">Based in</span><span class="serif">Coimbatore, India</span></div>
        <div class="facts__row"><span class="mono">Languages</span><span class="serif">Tamil, English</span></div>
        <div class="facts__row"><span class="mono">Availability</span><span class="serif"><span class="hl">Open to internships</span></span></div>
        <div class="facts__row"><span class="mono">Studying</span><span class="serif">B.Tech CSBS, KGiSL Institute of Technology, 2024 to 2028</span></div>
      </div>
      <a class="link-arrow intro__more" href="{r}about/" data-cursor="Open">More about me {I['arrow']}</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="work-title" style="padding-top:0">
  <div class="container">
    <div class="sec-head">
      <div><span class="label" data-reveal><i class="dot"></i>How I work</span>
        <h2 class="h-lg split" id="work-title">Backend first, tests always, then <em class="accent">ship it.</em></h2></div>
      <div class="sec-head__side" data-reveal><p>Six things I bring to a team from day one. Point at one.</p><a class="link-arrow" href="{r}resume/" data-cursor="Open">Full skill set {I['arrow']}</a></div>
    </div>
    <div class="work">{''.join(wrows)}</div>
  </div>
</section>
"""
    ld = {
        "@context": "https://schema.org", "@type": "Person", "name": NAME, "url": SITE_URL,
        "image": SITE_URL + "assets/img/portrait-720.webp", "jobTitle": "Java backend engineering student",
        "email": "mailto:" + EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "Coimbatore", "addressCountry": "IN"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "KGiSL Institute of Technology"},
        "knowsAbout": ["Java", "SQL", "Data structures", "Python", "Django", "PostgreSQL", "Docker", "Cloud computing"],
        "sameAs": [GITHUB, LINKEDIN],
    }
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    return page(r, f"{NAME} · Java backend engineering student", "Third-year B.Tech CSBS student with Python/Django project experience, now focused on Java, SQL, cloud and DevOps. Open to internships.", "", "", main, home=True, extra_head=extra)

# ------------------------------------------------------------------ journey
def journey():
    r = "../"
    entries = [
        ("2024 to now", "KGiSL Institute of Technology", "B.Tech, Computer Science and Business Systems", "Coimbatore",
         "Third year of a four-year degree, graduating in 2028.",
         ["Computer science taught alongside business systems", "Preparing for placements with Java DSA, SQL and aptitude", "Built three tested projects alongside coursework"],
         ["CSBS", "Java", "DSA", "SQL"], ["ai-content-automater", "heart-disease-prediction", "findit"], "Built during these years"),
        ("2026", "AI Content Automater", "Django content pipeline", "Personal project",
         "Research, drafting, review and publishing in one Django workflow, with a human approval step before anything goes live.",
         ["409 automated tests, run by GitHub Actions", "Automatic corrections stop after two; a person decides the rest", "Platform credentials encrypted at rest with Fernet"],
         ["Django", "Celery", "PostgreSQL", "Docker"], ["ai-content-automater"], "Project"),
        ("2026", "Heart Disease Prediction", "Machine learning comparison", "Personal project",
         "Three models compared on 303 patient records, with leakage-free pipelines and a Streamlit dashboard.",
         ["Best ROC-AUC 0.967 (Logistic Regression), best accuracy 91.8% (XGBoost)", "Preprocessing fitted on the training split only", "21 automated tests"],
         ["scikit-learn", "XGBoost", "Streamlit"], ["heart-disease-prediction"], "Project"),
        ("2026", "FindIt", "Campus lost-and-found portal", "Personal project",
         "Report, search, filter and mark items returned, built with Django and SQLite.",
         ["38 automated tests, all passing", "Uploads checked with Pillow, 5 MB limit", "CSRF-protected, idempotent \"mark as returned\""],
         ["Django", "SQLite", "Pillow"], ["findit"], "Project"),
        ("2025", "NPTEL", "Digital Marketing in the AI Era", "Online course",
         "Completed the NPTEL course with a final score of 85%.", [], ["Course"], [], ""),
        ("1 month", "Internship", "Python and data science", "Virtual",
         "A one-month virtual internship in Python and data science.", [], ["Python", "Data science"], [], ""),
    ]
    out = []
    for i, (when, org, role, loc, summ, highs, tags, projs, plabel) in enumerate(entries):
        op = i == 0
        hl = "".join(f'<li><i>{I["check"]}</i>{e(h)}</li>' for h in highs)
        minis = "".join(f'<a class="mini" href="{r}projects/{s}/" data-cursor="Open"><img src="{r}assets/img/{P[s]["img"]}-thumb.webp" alt="" width="96" height="72" loading="lazy"><span><span class="serif">{e(P[s]["name"])}</span><br><span class="mono">{e(P[s]["metric"])}</span></span>{I["arrow"]}</a>' for s in projs)
        right = f'<div><h5>{plabel}</h5>{minis}</div>' if projs else "<div></div>"
        out.append(f"""<div class="entry{' is-open' if op else ''}" data-reveal>
  <button class="entry__head" type="button" aria-expanded="{'true' if op else 'false'}" aria-controls="e{i}" data-cursor="Open">
    <span class="when">{when}</span><span class="org">{e(org)}</span><span class="role">{e(role)}</span><span class="loc">{e(loc)}</span><span class="wrow__btn">{I['plus']}</span>
  </button>
  <div class="entry__panel" id="e{i}"><div class="entry__body"><div class="entry__grid">
    <div><p class="sum">{e(summ)}</p>{('<h5>Highlights</h5><ul class="checks">' + hl + '</ul>') if highs else ''}{pills(tags)}</div>
    {right}
  </div></div></div>
</div>""")
    main = f"""<section class="page"><div class="container">
  <div class="page-head">
    <div><span class="label" data-reveal>Journey</span>
      <h1 class="h-lg split">Two years, three builds, one <em class="accent">habit.</em></h1>
      <p class="lead" data-reveal>College first, then projects. Everything here is in a public repo or on a certificate, and every number is one I can walk you through on a call.</p></div>
    <div class="statcard" data-reveal>
      <div><div class="num"><span>{count(TOTAL_TESTS)}</span></div><div class="lbl">automated tests written</div></div>
      <div><div class="num">{count(3)}</div><div class="lbl">public projects</div></div>
      <div><div class="num">{count(85)}%</div><div class="lbl">NPTEL final score</div></div>
    </div>
  </div>
  <div class="entries">{''.join(out)}</div>
</div></section>"""
    return page(r, f"Journey · {NAME}", "Education, projects and courses: KGiSL B.Tech CSBS, three tested projects, NPTEL and a Python internship.", "journey/", "Journey", main)

# ------------------------------------------------------------------ projects index
def projects_index():
    r = "../"
    cards = []
    for i, p in enumerate(PROJECTS):
        cards.append(f"""<a class="gcard" href="{r}projects/{p['slug']}/" data-cursor="Open" data-reveal style="--d:{i*0.08:.2f}s">
  <div class="gcard__frame"><img src="{r}assets/img/{p['img']}.webp" alt="{e(p['img_alt'])}" loading="lazy" width="1600" height="1050"></div>
  <div class="gcard__meta"><span class="serif">{e(p['name'])}</span><span class="num">{e(p['metric'].split(',')[0])}</span></div>
  <p>{e(p['card'])}</p>{pills(p['tags'], 'pill pill--line')}
</a>""")
    main = f"""<section class="page"><div class="container">
  <div class="page-head">
    <div><span class="label" data-reveal>Projects</span>
      <h1 class="h-lg split">Projects I <em class="accent">built</em>, with the numbers to check.</h1>
      <p class="lead" data-reveal>Three projects, each with a public repo. Every number on a card comes from the code, the tests or the report in that repo.</p></div>
    <div class="statcard" data-reveal>
      <div><div class="num"><span>{count(3)}</span></div><div class="lbl">projects</div></div>
      <div><div class="num">{count(TOTAL_TESTS)}</div><div class="lbl">automated tests</div></div>
      <div><div class="num">{count(0.967, 3)}</div><div class="lbl">best ROC-AUC</div></div>
    </div>
  </div>
  <div class="pgrid">{''.join(cards)}</div>
</div></section>"""
    return page(r, f"Projects · {NAME}", "AI Content Automater, Heart Disease Prediction and FindIt: three tested Python projects with public repos.", "projects/", "Projects", main)

# ------------------------------------------------------------------ project detail
def project(p, nxt):
    r = "../../"
    body = p["body"].replace("{R}", r)
    others = "".join(f'<div><span class="serif">{e(a)}</span><span class="mono">{e(b)}</span></div>' for a, b in p["others"])
    toc = "".join(f'<li><a href="#{a}"><span>0{i+1}</span>{e(b)}</a></li>' for i, (a, b) in enumerate(p["toc"]))
    main = f"""<section class="page"><div class="container">
  <nav class="crumbs" aria-label="Breadcrumb" data-reveal><a href="{r}" data-cursor="Home">Home</a><span>/</span><a href="{r}projects/" data-cursor="Open">Projects</a><span>/</span><span aria-current="page">{e(p['name'])}</span></nav>
  <div class="pd-head" style="margin-top:28px">
    <div><span class="label" data-reveal><i class="dot"></i>{e(p['kind'])}</span>
      <h1 class="h-lg split">{p['h1']}</h1>
      <p class="lead" data-reveal>{e(p['lead'])}</p></div>
    <aside class="pd-side" data-reveal>
      <a class="rolecard" href="{p['repo']}" target="_blank" rel="noopener" data-cursor="GitHub"><span><small>Solo build</small><span class="serif">View the code</span></span>{I['ne']}</a>
      <dl>
        <div><dt>Year</dt><dd>{p['year']}</dd></div>
        <div><dt>Stack</dt><dd>{e(p['stack'])}</dd></div>
        <div><dt>Tags</dt><dd>{pills(p['tags'])}</dd></div>
      </dl>
    </aside>
  </div>
  <figure class="pd-hero" data-reveal style="margin-bottom:0"><img src="{r}assets/img/{p['img']}.webp" alt="{e(p['img_alt'])}" width="1800" height="1138"></figure>
  <p class="muted" style="font-size:13.5px;margin-top:10px">{e(p['img_cap'])}</p>
  <div class="pd-result" data-reveal>
    <div><small>The number to check</small><div class="num">{count(p['num'], p['dec'])} {e(p['unit'])}</div><small>{e(p['num_label'])}</small></div>
    <div class="others">{others}</div>
  </div>
  <div class="pd-body">
    <article class="prose" data-reveal>{body}</article>
    <aside class="toc"><span>On this page</span><ol>{toc}</ol><a class="btn" href="{p['repo']}" target="_blank" rel="noopener" data-cursor="GitHub">View on GitHub {I['ne']}</a></aside>
  </div>
  <a class="nextp" href="{r}projects/{nxt['slug']}/" data-cursor="Next" data-reveal>
    <div><span class="label"><i class="dot"></i>Next project</span><div class="serif">{e(nxt['name'])}</div><p>{e(nxt['card'])}</p></div>
    <span class="go">{I['arrow']}</span>
  </a>
</div></section>"""
    return page(r, f"{p['name']} · {NAME}", p["lead"], f"projects/{p['slug']}/", "Projects", main)

# ------------------------------------------------------------------ writing
def writing():
    r = "../"
    topics = [
        ("DSA", "work-learning-thumb", "Java DSA, one pattern at a time", "Notes from placement prep: Java implementations, problem-solving patterns and complexity analysis."),
        ("Backend", "work-ml-thumb", "Backend engineering notes", "Explaining SQL, API design, testing and Java backend concepts as I study them."),
        ("AWS", "work-devops-thumb", "Studying for AWS Cloud Practitioner", "Notes on the way to the exam, written for other students starting out."),
    ]
    cards = "".join(f"""<article class="wcard" data-cursor="Soon" data-reveal style="--d:{i*0.08:.2f}s">
  <div class="wcard__img"><img src="{r}assets/img/{img}.webp" alt="" loading="lazy" width="820" height="348"><span class="soon">FIRST NOTE SOON</span></div>
  <div class="wcard__meta"><span class="pill pill--line">{tag}</span><span class="mono">Learning in public</span></div>
  <h3>{e(t)}</h3><p>{e(d)}</p>
</article>""" for i, (tag, img, t, d) in enumerate(topics))
    main = f"""<section class="page"><div class="container">
  <div class="page-head">
    <div><span class="label" data-reveal>Writing</span>
      <h1 class="h-lg split">Notes from <em class="accent">learning</em> in public.</h1>
      <p class="lead" data-reveal>Short notes on what I'm studying right now: data structures and algorithms in Java, SQL, and AWS fundamentals. The first ones are being written.</p></div>
    <div class="statcard" data-reveal>
      <div><div class="num"><span>{count(3)}</span></div><div class="lbl">topics</div></div>
      <div><div class="num">DSA</div><div class="lbl">first up</div></div>
      <div><div class="num">2026</div><div class="lbl">started</div></div>
    </div>
  </div>
  <div class="wgrid">{cards}</div>
</div></section>"""
    return page(r, f"Writing · {NAME}", "Learning-in-public notes on Java DSA, backend fundamentals and AWS preparation.", "writing/", "Writing", main)

# ------------------------------------------------------------------ about
def about():
    r = "../"
    rules = [
        ("Test before I trust it", f"If it isn't covered by a test, I don't call it done. My three projects have {TOTAL_TESTS} automated tests between them."),
        ("Be honest about limits", "The heart disease model says it's an educational project, not a diagnostic tool. I'd rather state a limit than hide it."),
        ("A person stays in control", "In AI Content Automater nothing is published until a person approves it, and automatic corrections stop after two."),
    ]
    rules_html = "".join(f'<div class="rule" data-reveal style="--d:{i*0.08:.2f}s"><i>{I["check"]}</i><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for i, (t, d) in enumerate(rules))
    main = f"""<section class="page"><div class="container">
  <div class="ab-head">
    <div>
      <span class="label" data-reveal>About</span>
      <h1 class="h-lg split">Backend, data, <em class="accent">automation.</em></h1>
      <p class="lead" data-reveal>I came to software through curiosity about AI. I stayed for backend work: data models, workflows and the tests that keep them honest. This is the longer version.</p>

      <div style="margin-top:72px"><span class="label" data-reveal><i class="dot"></i>The story</span>
      <h2 class="h-md split" style="margin-top:20px">Since <em class="accent">2024,</em> one build at a time.</h2>
      <ol class="timeline">
        <li data-reveal><span class="mono">2024</span><h3>Started at KGiSL</h3><p>Joined the B.Tech in Computer Science and Business Systems at KGiSL Institute of Technology, Coimbatore.</p></li>
        <li data-reveal><span class="mono">2025</span><h3>Learning past the syllabus</h3><p>Completed NPTEL's Digital Marketing in the AI Era with a final score of 85%.</p></li>
        <li data-reveal><span class="mono">2026</span><h3>Three public projects</h3><p>FindIt, Heart Disease Prediction and AI Content Automater, each with its own tests and a README that explains how to run it.</p></li>
        <li data-reveal><span class="mono">Now</span><h3>Java placements and cloud fundamentals</h3><p>Preparing through college training, Java DSA, SQL, aptitude and coding practice, alongside AWS and DevOps foundations.</p></li>
      </ol></div>
    </div>
    <div class="ab-pics">
      <figure class="ab-pic p1" data-reveal style="margin:0"><img src="{r}assets/img/portrait-720.webp" alt="{NAME}" width="720" height="965"></figure>
      <figure class="ab-pic p2" data-reveal style="margin:0"><img src="{r}assets/img/aca-dashboard.webp" alt="AI Content Automater dashboard" loading="lazy" width="1800" height="1138"><figcaption>AI Content Automater, running on my machine.</figcaption></figure>
    </div>
  </div>

  <div style="margin-top:clamp(80px,9vw,130px)"><span class="mono" data-reveal>In numbers</span>
  <div class="numcards">
    <div class="numcard" data-reveal><div class="num">{count(3)}</div><span class="mono">Public projects</span></div>
    <div class="numcard" data-reveal style="--d:.06s"><div class="num">{count(TOTAL_TESTS)}</div><span class="mono">Automated tests</span></div>
    <div class="numcard" data-reveal style="--d:.12s"><div class="num">{count(85)}%</div><span class="mono">NPTEL final score</span></div>
    <div class="numcard" data-reveal style="--d:.18s"><div class="num">2028</div><span class="mono">Graduating</span></div>
  </div></div>

  <div style="margin-top:clamp(80px,9vw,130px)"><span class="mono" data-reveal>How I work</span>
  <h2 class="h-md split" style="margin-top:20px">Three things I do not <em class="accent">bend.</em></h2>
  <div class="rules">{rules_html}</div></div>

  <div class="beyond" style="margin-top:clamp(80px,9vw,130px)">
    <div><span class="label" data-reveal><i class="dot"></i>Beyond code</span>
      <h2 class="h-md split" style="margin-top:20px">Carnatic music, and a little <em class="accent">freelancing.</em></h2></div>
    <div data-reveal style="padding-top:8px">
      <p>I'm learning Carnatic vocals and Carnatic violin.</p>
      <p>I also take on small freelance builds under the name Zettaco.</p>
      <p>In two or three years I want to be working as a backend engineer, with Zettaco running on the side.</p>
    </div>
  </div>

  <div style="margin-top:clamp(80px,9vw,130px)"><span class="mono" data-reveal>Education and courses</span>
  <div class="edu" data-reveal>
    <div><span class="mono">2024 to 2028</span><span class="serif">KGiSL Institute of Technology<small>B.Tech, Computer Science and Business Systems · Coimbatore</small></span><span class="tag">3rd year</span></div>
    <div><span class="mono">2025</span><span class="serif">NPTEL · Digital Marketing in the AI Era<small>Online course</small></span><span class="tag">85%</span></div>
    <div><span class="mono">1 month</span><span class="serif">Internship · Python and data science<small>Virtual</small></span><span class="tag">Completed</span></div>
    <div><span class="mono">Next</span><span class="serif">AWS Cloud Practitioner<small>Preparing; exam not taken yet</small></span><span class="tag">Preparing</span></div>
  </div>
  <a class="link-arrow" href="{r}resume/" style="margin-top:26px" data-cursor="Open">See the resume {I['arrow']}</a></div>
</div></section>"""
    return page(r, f"About · {NAME}", "Backend project experience in Python/Django, with current learning in Java, SQL, cloud and DevOps.", "about/", "About", main)

# ------------------------------------------------------------------ resume
def resume_html(r):
    def item(when, title, sub, bullets):
        b = "".join(f"<li>{x}</li>" for x in bullets)
        return f'<div class="item"><span class="when">{when}</span><div><span class="serif">{title}</span> <span class="sub">{sub}</span>{"<ul>" + b + "</ul>" if b else ""}</div></div>'
    return f"""<article class="cv" aria-label="Resume">
  <div class="cv__top">
    <div><h1>{NAME}</h1><div class="role">Java backend engineering · B.Tech CSBS student</div></div>
    <div class="contactb"><span class="mono">Contact</span><br>{EMAIL}<br>Coimbatore, India<br>github.com/Shri0777<br>linkedin.com/in/shri-menakshi-sundaram-v-747935314</div>
  </div>
  <p class="obj">Third-year B.Tech CSBS student seeking a software engineering or Java backend internship. Building skills in Java, DSA and SQL, supported by hands-on Python/Django project experience, testing, PostgreSQL and Docker. Ready to learn, contribute and write reliable code.</p>
  <h2>Projects</h2>
  {item("2026", "AI Content Automater", "· Django 5.1, PostgreSQL, Celery, Redis, Docker", ["Built a research, draft, review, approve and publish workflow with a human approval gate and at most two automatic corrections.", "Stored every edit as an immutable version; encrypted platform credentials at rest with Fernet.", "Wrote 409 automated tests, run by GitHub Actions on every push."])}
  {item("2026", "Heart Disease Prediction", "· scikit-learn, XGBoost, Streamlit", ["Compared Logistic Regression, Decision Tree and XGBoost on 303 records using leakage-free pipelines.", "Best ROC-AUC 0.967 (Logistic Regression); best accuracy 91.8% (XGBoost).", "Streamlit dashboard for single and batch predictions; 21 automated tests."])}
  {item("2026", "FindIt", "· Django 5.2, SQLite, Pillow", ["Campus lost-and-found portal with search, filters and a CSRF-protected mark-as-returned action.", "Validated uploads with Pillow and a 5 MB limit; rejected future dates on the server.", "38 automated tests, all passing."])}
  <h2>Experience</h2>
  {item("1 month", "Python and data science intern", "· Virtual internship", [])}
  <div class="two">
    <div>
      <h2>Education</h2>
      {item("2024 to 2028", "KGiSL Institute of Technology", "<br>B.Tech, Computer Science and Business Systems", [])}
      <h2>Certifications</h2>
      {item("2025", "Digital Marketing in the AI Era", "<br>NPTEL · final score 85%", [])}
      {item("Preparing", "AWS Cloud Practitioner", "<br>Exam not taken yet", [])}
    </div>
    <div>
      <h2>Skills</h2>
      <div class="skills">
        <div><span class="mono">Languages</span><span>Java (learning), Python, SQL</span></div>
        <div><span class="mono">Backend</span><span>Django, PostgreSQL, SQLite, Celery, Redis; Spring Boot (learning)</span></div>
        <div><span class="mono">Core</span><span>OOP, DSA in Java (learning), SQL queries, REST fundamentals</span></div>
        <div><span class="mono">Tools</span><span>Git, GitHub Actions, Docker, Linux; AWS (learning)</span></div>
      </div>
      <h2>Languages</h2>
      <div class="skills"><div><span class="mono">Spoken</span><span>Tamil, English</span></div></div>
    </div>
  </div>
  <div class="foot"><span>shri0777.github.io/My-Portfolio</span><span>Coimbatore, India</span></div>
</article>"""

def resume():
    r = "../"
    main = f"""<section class="page"><div class="container">
  <div class="cvbar" data-reveal><button class="btn btn--solid btn--sm" type="button" data-print data-cursor="Print">Print / Save as PDF {I['down']}</button><a class="btn btn--sm" href="{r}" data-cursor="Back">Back</a></div>
  {resume_html(r)}
</div></section>"""
    return page(r, f"Resume · {NAME}", f"One-page resume of {NAME}: Java backend engineering student with Python/Django project experience.", "resume/", "", main, contact=False)

# ------------------------------------------------------------------ 404
def not_found():
    r = BASE_404
    main = f"""<section class="nf"><div>
  <div class="big split">4<em>0</em>4</div>
  <p data-reveal>This page doesn't exist, or it moved. The rest of the site is still here.</p>
  <div class="hero__ctas" data-reveal style="margin-top:28px"><a class="btn btn--solid" href="{r}" data-cursor="Go home">Back to home {I['arrow']}</a><a class="btn" href="{r}projects/" data-cursor="Open">See projects</a></div>
</div></section>"""
    out = page(r, f"Page not found · {NAME}", "This page doesn't exist.", "404.html", "", main, contact=False)
    return out.replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"')

# ------------------------------------------------------------------ write everything
def write(rel, text):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("wrote", rel)

def main():
    write("index.html", home())
    write("journey/index.html", journey())
    write("projects/index.html", projects_index())
    for i, p in enumerate(PROJECTS):
        write(f"projects/{p['slug']}/index.html", project(p, PROJECTS[(i + 1) % len(PROJECTS)]))
    write("writing/index.html", writing())
    write("about/index.html", about())
    write("resume/index.html", resume())
    write("404.html", not_found())
    urls = ["", "journey/", "projects/"] + [f"projects/{p['slug']}/" for p in PROJECTS] + ["writing/", "about/", "resume/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")

if __name__ == "__main__":
    main()
