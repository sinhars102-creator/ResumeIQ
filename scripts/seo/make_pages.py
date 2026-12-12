"""Generate ResumeIQ's static landing pages into public/. Run: python3 scripts/seo/make_pages.py public"""
import json
import re
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1])
SITE = "https://www.myresumeiq.io"

STYLE = """
    :root { --bg: #F7F6F2; --surface: #FFFFFF; --text: #1F2A2E; --text2: #5F6B6E; --accent: #356B5E; --border: #E6E3DC; }
    @media (prefers-color-scheme: dark) { :root { --bg: #151B1D; --surface: #1D2528; --text: #E8ECEB; --text2: #A7B2B0; --accent: #7FB8A8; --border: #2E383B; } }
    * { box-sizing: border-box; }
    body { margin: 0; background: var(--bg); color: var(--text); font: 16px/1.65 system-ui, -apple-system, "Segoe UI", sans-serif; }
    main { max-width: 760px; margin: 0 auto; padding: 40px 16px 64px; }
    header { display: flex; align-items: center; gap: 10px; margin-bottom: 24px; font-weight: 700; }
    header a { color: var(--accent); text-decoration: none; }
    h1 { font-size: 32px; line-height: 1.2; margin: 0 0 12px; }
    h2 { font-size: 21px; margin: 36px 0 8px; }
    h3 { font-size: 17px; margin: 20px 0 6px; }
    p, li { color: var(--text); }
    .lead { font-size: 18px; color: var(--text2); margin: 0 0 22px; }
    .muted { color: var(--text2); font-size: 14px; }
    ul, ol { padding-left: 22px; }
    li { margin: 6px 0; }
    a { color: var(--accent); }
    .cta { display: inline-block; background: var(--accent); color: #fff; text-decoration: none; font-weight: 600; padding: 12px 22px; border-radius: 999px; margin: 6px 0 4px; }
    .card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 16px 20px; margin-top: 16px; }
    .ex { margin: 12px 0 0; }
    .ex dt { font-size: 13px; text-transform: uppercase; letter-spacing: .04em; color: var(--text2); margin-top: 10px; }
    .ex dd { margin: 2px 0 0; }
    nav.more { margin-top: 40px; font-size: 15px; }
"""

PRICE = ("Editing and previewing are free. Downloading your PDF costs ₹79 for one, ₹399 for 10 (30 days) "
         "or ₹799 unlimited (30 days). One-time payments, no subscription.")

PAGES = [
    {
        "slug": "tailor-resume-to-job-description",
        "nav": "Tailor your resume to a job description",
        "title": "Tailor Resume to Job Description Online | ResumeIQ",
        "desc": "Paste a job description and your resume. Get line-by-line edits that match the JD, keep only what is true, and download an ATS-friendly PDF. Free to edit.",
        "h1": "Tailor your resume to a job description, one edit at a time",
        "lead": "Paste your resume and the job description. ResumeIQ suggests changes one at a time, and you accept, edit or skip each one. Nothing goes in that your resume doesn't already support.",
        "body": """
  <h2>Why tailor your resume for every job</h2>
  <p>Recruiters and applicant tracking systems (ATS) both read your resume against the job description. If the role asks for "experimentation", "stakeholder management" or "Kubernetes" and your resume says the same thing in different words, or buries it, you look like a weaker match than you are. Tailoring means moving your most relevant work up, using the employer's words where they are true for you, and cutting what doesn't help for this role.</p>
  <p>Doing that by hand for every application takes an hour or more. Most AI tools do it in seconds but invent skills, titles or numbers you never had, which falls apart in the first interview.</p>

  <h2>How ResumeIQ tailors your resume</h2>
  <ol>
    <li><b>Add your resume.</b> Upload a PDF or paste the text.</li>
    <li><b>Paste the job description.</b> The full JD works best, including the requirements and responsibilities.</li>
    <li><b>Review each suggested edit.</b> You see what changes and why. Accept it, rewrite it in your own words, or skip it.</li>
    <li><b>Download your PDF.</b> Pick a template and download a text-based PDF that applicant tracking systems can read.</li>
  </ol>

  <h2>What a tailored bullet looks like</h2>
  <p>An illustrative example for a product role whose JD stresses experimentation and conversion:</p>
  <dl class="ex card">
    <dt>Before</dt><dd>Worked on the checkout page and improved it with the design team.</dd>
    <dt>After</dt><dd>Led checkout redesign with design and engineering, running A/B tests that lifted conversion.</dd>
  </dl>
  <p class="muted">ResumeIQ only suggests the second version if your resume already shows that you ran those tests. If it doesn't, the edit isn't suggested.</p>

  <h2>Tailor without making things up</h2>
  <ul>
    <li>Edits are built only from what your resume already says.</li>
    <li>You approve every change, so the final resume is yours.</li>
    <li>You can edit any line yourself at any point.</li>
  </ul>

  <h2>Questions</h2>
  <h3>Is it free?</h3>
  <p>{price}</p>
  <h3>Will it make my resume ATS-friendly?</h3>
  <p>It brings the job's key terms into your resume where they are true for you, and every template produces real text, not images. The single-column template is the safest for applicant tracking systems.</p>
""",
    },
    {
        "slug": "product-manager-resume",
        "nav": "Product manager resume",
        "title": "Product Manager Resume India: Tailor to Any JD | ResumeIQ",
        "desc": "Tailor your product manager resume to each JD. Edits for PMs with 4+ years: metrics, product sense, stakeholder impact. Free to edit, PDF from ₹79.",
        "h1": "Product manager resume, tailored to the job you want",
        "lead": "Every PM job description weighs things differently: growth, platform, B2B, zero-to-one. ResumeIQ reads the JD and suggests edits to your resume for that role, and you approve each one.",
        "body": """
  <h2>What hiring managers look for in a PM resume</h2>
  <ul>
    <li><b>Outcomes, not activities.</b> "Launched X" is weaker than "Launched X, which moved Y by Z".</li>
    <li><b>Scope.</b> Users, revenue, team size and the surfaces you owned.</li>
    <li><b>How you work.</b> Discovery, experimentation, prioritisation and working with engineering and design.</li>
    <li><b>Fit with this role.</b> A growth PM role and a platform PM role want different stories from the same career.</li>
  </ul>

  <h2>Tailoring for product roles in India</h2>
  <p>Product roles at Indian startups and large tech companies often list the same skills but mean different things: a quick-commerce growth role cares about funnel and retention metrics, a SaaS role about customer discovery and B2B workflows, a fintech role about compliance and risk. ResumeIQ looks at the job you paste and moves your most relevant work and terms to the front, using only what your resume already says.</p>

  <h2>Example: one bullet, two job descriptions</h2>
  <p>An illustrative bullet from a PM with five years of experience:</p>
  <dl class="ex card">
    <dt>Original</dt><dd>Owned the onboarding flow for the consumer app and worked with engineering on improvements.</dd>
    <dt>For a growth PM role</dt><dd>Owned consumer app onboarding; ran experiments with engineering that improved day-7 activation.</dd>
    <dt>For a platform PM role</dt><dd>Owned onboarding as a shared flow used across app surfaces, defining requirements with engineering.</dd>
  </dl>
  <p class="muted">Each version is only suggested if your resume supports it.</p>

  <h2>Who this is for</h2>
  <p>Product managers with roughly four or more years of experience who apply to several roles and want each resume to speak to the job in front of them, without rewriting it from scratch every time.</p>

  <h2>Questions</h2>
  <h3>Does it work for senior and lead PM roles?</h3>
  <p>Yes. Paste the job description for the level you're applying to, and the edits follow what that JD asks for.</p>
  <h3>What does it cost?</h3>
  <p>{price}</p>
""",
    },
    {
        "slug": "software-engineer-resume",
        "nav": "Software engineer resume",
        "title": "Software Engineer Resume India: Tailor to Any JD | ResumeIQ",
        "desc": "Match your software engineer resume to each job description: stack, scale and impact, with edits you approve. Built for 4+ years experience. Free to edit.",
        "h1": "Software engineer resume, matched to each job description",
        "lead": "Backend, frontend, data or platform: each JD wants a different slice of your experience up front. ResumeIQ suggests edits for the job you paste, and you accept, edit or skip each one.",
        "body": """
  <h2>What makes an engineering resume land</h2>
  <ul>
    <li><b>The stack the job uses</b>, named the way the JD names it, where you've actually used it.</li>
    <li><b>Scale.</b> Requests per second, data volume, users or services owned.</li>
    <li><b>Impact.</b> Latency cut, cost saved, incidents reduced, features shipped.</li>
    <li><b>Ownership.</b> Design decisions, reviews, mentoring and on-call.</li>
  </ul>

  <h2>Moving from a services company to a product company</h2>
  <p>Many engineers in India move from IT services into product companies. Service-company resumes often list client names and technologies; product-company JDs look for ownership and measurable impact. ResumeIQ rewrites bullets toward what the job asks for, using only the work your resume describes.</p>

  <h2>Example</h2>
  <p>An illustrative bullet for a backend role that stresses performance:</p>
  <dl class="ex card">
    <dt>Before</dt><dd>Worked on Java microservices for a banking client and fixed performance issues.</dd>
    <dt>After</dt><dd>Improved response times of Java microservices for a banking platform by profiling and fixing slow queries.</dd>
  </dl>
  <p class="muted">ResumeIQ only suggests details your resume already supports.</p>

  <h2>Questions</h2>
  <h3>Will my resume pass ATS?</h3>
  <p>No tool can promise that, but ResumeIQ brings the JD's real requirements into your resume where they apply, and every template produces real text. The single-column template is the safest choice.</p>
  <h3>What does it cost?</h3>
  <p>{price}</p>
""",
    },
    {
        "slug": "ats-friendly-resume",
        "nav": "Make your resume ATS-friendly",
        "title": "Make Your Resume ATS-Friendly for a Specific Job | ResumeIQ",
        "desc": "ATS software looks for the words in the job description. ResumeIQ finds the gaps and suggests honest edits you approve. Free to edit, PDF from ₹79.",
        "h1": "Make your resume ATS-friendly for the job you're applying to",
        "lead": "An applicant tracking system (ATS) compares your resume with the job description. ResumeIQ helps you close the gaps with edits you approve, then gives you a clean, text-based PDF.",
        "body": """
  <h2>What "ATS-friendly" really means</h2>
  <ul>
    <li><b>Readable text.</b> No images of text, no text boxes. Every ResumeIQ template is real text.</li>
    <li><b>Simple layout.</b> A single column is the safest. ResumeIQ offers single-column and two-column templates.</li>
    <li><b>Standard section headings</b> such as Experience, Education and Skills.</li>
    <li><b>The job's own words.</b> If the JD says "SQL" and "stakeholder management", say those things, where they are true for you.</li>
  </ul>

  <h2>Why a generic ATS check isn't enough</h2>
  <p>A general ATS score tells you whether a resume is readable. It can't tell you whether your resume matches a particular job. Recruiters search and filter by the terms in their own job description, so the same resume can look strong for one role and weak for another. ResumeIQ works from the job you paste.</p>

  <h2>How it works</h2>
  <ol>
    <li>Add your resume and paste the job description.</li>
    <li>Review each suggested change: accept, edit or skip.</li>
    <li>Choose a template and download your PDF.</li>
  </ol>

  <h2>Questions</h2>
  <h3>Does ResumeIQ add keywords I don't have?</h3>
  <p>No. Edits are built from what your resume already says, and you approve every change.</p>
  <h3>What does it cost?</h3>
  <p>{price}</p>
""",
    },
]


from pages_more import MORE, ROLE_SLUGS
from pages_third import THIRD
PAGES.extend(MORE)
PAGES.extend(THIRD)
TODAY = "2026-12-12"
HUB = "resume-guides"


def faqs(body):
    sec = body.split("<h2>Questions</h2>", 1)
    if len(sec) < 2:
        return []
    pairs = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", sec[1], re.S)
    return [(q, re.sub(r"<[^>]+>", "", a).strip()) for q, a in pairs]


def related(p):
    if p["slug"] in ROLE_SLUGS:
        pool = [s for s in ROLE_SLUGS if s != p["slug"]] + ["tailor-resume-to-job-description", "job-description-keywords"]
    else:
        pool = ["tailor-resume-to-job-description", "job-description-keywords", "ats-friendly-resume",
                "resume-format-for-experienced", "resume-summary-examples", "product-manager-resume"]
        pool = [s for s in pool if s != p["slug"]]
    by = {o["slug"]: o for o in PAGES}
    return [by[s] for s in pool[:4]]


def head(title, desc, url, ld):
    return f"""<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="ResumeIQ">
  <meta property="og:locale" content="en_IN">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <style>{STYLE}    .crumbs {{ font-size: 14px; color: var(--text2); margin: -12px 0 18px; }}
    .rel {{ margin-top: 40px; }} .rel ul {{ padding-left: 20px; }}
  </style>
</head>"""


FOOT = """  <p class="muted" style="margin-top:40px">ResumeIQ is operated by Rahul Sinha, India · <a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a> · <a href="/refund.html">Refunds</a> · <a href="/contact.html">Contact</a> · <a href="/">Home</a></p>
</main>
</body>
</html>
"""


def page(p):
    url = f"{SITE}/{p['slug']}"
    body = p["body"].replace("{price}", PRICE)
    graph = [
        {"@type": "WebPage", "@id": url, "name": p["title"], "url": url, "description": p["desc"],
         "inLanguage": "en-IN", "dateModified": TODAY,
         "isPartOf": {"@type": "WebSite", "name": "ResumeIQ", "url": f"{SITE}/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ResumeIQ", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Resume guides", "item": f"{SITE}/{HUB}"},
            {"@type": "ListItem", "position": 3, "name": p["nav"], "item": url}]},
    ]
    qa = faqs(body)
    if qa:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})
    ld = {"@context": "https://schema.org", "@graph": graph}
    rel = "\n".join(f'      <li><a href="/{o["slug"]}">{escape(o["nav"])}</a></li>' for o in related(p))
    return head(p["title"], p["desc"], url, ld) + f"""
<body>
<main>
  <header><a href="/"><span aria-hidden="true">◈</span> ResumeIQ</a></header>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/{HUB}">Resume guides</a></nav>
  <h1>{escape(p['h1'])}</h1>
  <p class="lead">{escape(p['lead'])}</p>
  <p><a class="cta" href="/">Tailor my resume, free</a></p>
{body}
  <p><a class="cta" href="/">Start with your resume</a></p>
  <section class="rel" aria-label="Related guides">
    <h2>Related guides</h2>
    <ul>
{rel}
    </ul>
    <p><a href="/{HUB}">All resume guides</a></p>
  </section>
""" + FOOT


def hub():
    url = f"{SITE}/{HUB}"
    title = "Resume Guides for Experienced Professionals | ResumeIQ"
    desc = "Guides to tailoring your resume to each job: resumes by role, ATS, job description keywords, format and summaries, for experienced professionals in India."
    groups = [
        ("Tailor your resume to a job", ["tailor-resume-to-job-description", "job-description-keywords", "ats-friendly-resume"]),
        ("Resumes by role", ROLE_SLUGS),
        ("Format and writing", ["resume-format-for-experienced", "resume-summary-examples", "resume-headline-examples",
                                "key-skills-for-resume", "career-gap-resume", "service-to-product-company-resume"]),
    ]
    by = {o["slug"]: o for o in PAGES}
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/{s}", "name": by[s]["nav"]}
             for i, s in enumerate(s for _, ss in groups for s in ss)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "name": title, "url": url, "description": desc, "inLanguage": "en-IN",
         "isPartOf": {"@type": "WebSite", "name": "ResumeIQ", "url": f"{SITE}/"}},
        {"@type": "ItemList", "itemListElement": items},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ResumeIQ", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Resume guides", "item": url}]}]}
    secs = ""
    for h, ss in groups:
        lis = "\n".join(f'    <li><a href="/{s}">{escape(by[s]["nav"])}</a>: {escape(by[s]["desc"])}</li>' for s in ss)
        secs += f"  <h2>{escape(h)}</h2>\n  <ul>\n{lis}\n  </ul>\n"
    return head(title, desc, url, ld) + f"""
<body>
<main>
  <header><a href="/"><span aria-hidden="true">◈</span> ResumeIQ</a></header>
  <h1>Resume guides</h1>
  <p class="lead">Practical guides for tailoring your resume to each job, written for professionals in India with several years of experience.</p>
  <p><a class="cta" href="/">Tailor my resume, free</a></p>
{secs}""" + FOOT


for p in PAGES:
    (OUT / f"{p['slug']}.html").write_text(page(p), encoding="utf-8")
    print("wrote", p["slug"])
(OUT / f"{HUB}.html").write_text(hub(), encoding="utf-8")
print("wrote", HUB)
