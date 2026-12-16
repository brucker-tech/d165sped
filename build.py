#!/usr/bin/env python3
"""Builds the D165 Special Education pages from one shared template. Run: python3 build.py"""
import os
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))


def _v(rel):
    # Short content hash so browsers fetch the new file as soon as it changes.
    with open(os.path.join(HERE, rel), 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


V_CSS, V_CFG, V_JS = _v('assets/site.css'), _v('assets/config.js'), _v('assets/site.js')

NAV = [('overview', 'Overview', 'index.html'),
       ('child-find', 'Child Find', 'child-find.html'),
       ('share', 'Proportionate Share', 'proportionate-share.html'),
       ('resources', 'Resources &amp; Forms', 'resources.html')]


def icon(d, size=22, stroke='currentColor', width='1.8'):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>')


ARROW = '<path d="M5 12h14M13 6l6 6-6 6"/>'
PHONE = ('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 '
         '2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 '
         '1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>')
MAIL = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>'
BOOK = '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v16H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M8 7.5h7M8 11h5"/>'
HEART = '<path d="M19.4 12.6 12 20l-7.4-7.4a4.8 4.8 0 0 1 7.4-6 4.8 4.8 0 0 1 7.4 6z"/>'
GLOBE = ('<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/>'
         '<path d="M12 3c2.4 2.6 3.6 5.6 3.6 9S14.4 18.4 12 21c-2.4-2.6-3.6-5.6-3.6-9S9.6 5.6 12 3z"/>')


def page(key, title, desc, hero, body):
    cur = ' aria-current="page"'
    links = ''.join(
        (f'<span{cur}>{label}</span>' if k == key else f'<a href="{href}">{label}</a>')
        for k, label, href in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Special Education · Marengo Union Elementary CSD #165</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="assets/site.css?v={V_CSS}">
<script src="assets/config.js?v={V_CFG}"></script>
<script src="assets/site.js?v={V_JS}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="alert" data-alert hidden role="region" aria-label="Notice"><div class="wrap"></div></div>
{hero}
<nav class="secnav" aria-label="Special Education section"><div class="wrap">{links}</div></nav>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <p><span data-dist-name></span> &middot; <a data-dist-map href="#"></a><br>
     Phone <a data-dist-phone href="#"></a> &middot; Fax <span data-dist-fax></span></p>
  <a data-dist-staff href="#"></a>
</div></footer>
</body>
</html>
'''


def sub_hero(h1, lede):
    return f'''<header class="hero sub"><div class="wrap">
  <p class="crumb"><a href="index.html">Special Education</a><span aria-hidden="true">/</span>{h1}</p>
  <h1>{h1}</h1>
  <p>{lede}</p>
</div></header>'''


def director_card():
    return '''<div class="sidecard">
    <p class="k">Questions? Start here</p>
    <p class="n" data-dir-name></p>
    <p class="t" data-dir-title></p>
    <a class="btn btn-teal" data-dir-phone href="#"></a>
  </div>'''


def translate_card():
    return '''<div class="sandcard">
    <h3>Need a document translated?</h3>
    <p>Any paperwork about your child can be translated, and an interpreter can attend any meeting.
       Call <span data-int-name></span>, <span data-int-title></span>.</p>
    <a class="btn btn-sand" data-int-phone href="#"></a>
    <p class="es" style="margin:12px 0 0" lang="es" data-int-es></p>
  </div>'''


# =============================================================================
# Overview
# =============================================================================
INDEX_HERO = f'''<header class="hero"><div class="wrap">
  <p class="kicker">Marengo Union Elementary CSD&nbsp;#165</p>
  <h1>Special Education Services</h1>
  <p>Individualized instruction, therapy, and support for students from preschool through 8th grade who qualify
     under IDEA. If you have a concern about your child's learning, start here.</p>
  <div class="btns">
    <a class="btn btn-teal" href="child-find.html">Request an evaluation {icon(ARROW, 18, 'currentColor', '2.2')}</a>
    <a class="btn btn-ghost" href="resources.html">Resources &amp; forms</a>
  </div>
</div></header>'''

INDEX = f'''
<div class="page"><div class="wrap">

  <section class="sec split">
    <div class="main">
      <h2>Our mission</h2>
      <div class="rule"></div>
      <p class="lede" style="margin-bottom:18px">The Special Education Department provides high-quality,
         individualized educational services that support the unique learning needs of every student.</p>
      <p class="lede">We make sure students with disabilities receive the tools, support, and opportunities they
         need to thrive academically, socially, and emotionally.</p>
    </div>
    <aside class="side">
      <div class="card">
        <h3 style="text-transform:uppercase;letter-spacing:.04em;font-size:18px">Who we serve</h3>
        <ul class="facts">
          <li>Children with disabilities ages <strong>3 through 21</strong> who have not graduated from high school</li>
          <li>District students from <strong>preschool through 8th grade</strong></li>
          <li>Students who qualify under <strong>IDEA</strong>, following Illinois State Board of Education mandates</li>
        </ul>
        <p class="note">Every eligible child is entitled to a Free and Appropriate Public Education (FAPE) at no
           cost to families.</p>
      </div>
    </aside>
  </section>

  <section class="sec">
    <h2>Our services</h2>
    <div class="rule"></div>
    <p class="lede" style="margin-bottom:32px">We provide a continuum of services tailored to each student's needs,
       written into their IEP.</p>
    <div class="grid" style="--min:360px">
      <div class="card">
        <div class="svc">{icon(BOOK, 26, 'var(--teal)')}<h3>Instructional supports</h3></div>
        <ul>
          <li>Resource room programs for reading, writing, math, and behavior</li>
          <li>Co-teaching and inclusion support</li>
          <li>Self-contained classrooms</li>
          <li>Private placements</li>
          <li>Modified curriculum and accommodations</li>
        </ul>
      </div>
      <div class="card">
        <div class="svc">{icon(HEART, 26, 'var(--teal)')}<h3>Related services</h3></div>
        <ul>
          <li>Speech-language therapy</li>
          <li>Occupational therapy and physical therapy</li>
          <li>Social work</li>
          <li>Assistive technology</li>
          <li>Transportation, and others as needed</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="sec">
    <h2>Eligibility categories</h2>
    <div class="rule"></div>
    <p class="lede" style="margin-bottom:26px">A team decides eligibility after an evaluation. Categories may include:</p>
    <ul class="chips">
      <li>Autism spectrum disorder</li>
      <li>Specific learning disability</li>
      <li>Speech / language impairment</li>
      <li>Emotional / behavioral disability</li>
      <li>Intellectual disability</li>
      <li>Orthopedic impairment</li>
      <li>Other health impairment</li>
      <li>Hearing or visual impairment</li>
      <li>Traumatic brain injury</li>
      <li>Developmental delay</li>
      <li>Deafness</li>
      <li>Multiple disabilities</li>
    </ul>
  </section>

</div></div>

<section class="band"><div class="wrap">
  <div class="split">
    <div class="main">
      <div class="head">{icon(GLOBE, 28, 'var(--rust)')}<h2>Interpreting &amp; translation</h2></div>
      <p>Every parent and guardian has the right to take part fully in their child's evaluation and IEP process.
         Interpretation is available at any meeting about your child, and all paperwork can be translated.</p>
      <p data-int-sentence>To request this service, contact your child's case manager, or call our district
         interpreter, <span data-int-name></span>.</p>
    </div>
    <aside class="side">
      <div class="card">
        <p class="eyebrow" style="color:var(--rust);margin-bottom:6px" data-int-title></p>
        <p style="margin:0 0 14px;font-size:20px;font-weight:700" data-int-name></p>
        <a data-int-phone href="#" style="display:inline-flex;align-items:center;gap:10px;min-height:48px;font-size:19px;font-weight:700;text-decoration:none"></a>
        <p class="note es" lang="es" data-int-es></p>
      </div>
    </aside>
  </div>
</div></section>

<div class="page" style="padding-top:0"><div class="wrap">

  <section class="sec">
    <div class="contact">
      <div class="photo" data-dir-photo>Director photo</div>
      <div class="who">
        <p class="eyebrow" style="color:var(--navy-lt)">Questions? Start here</p>
        <h2 data-dir-name></h2>
        <p class="title" data-dir-title></p>
        <div class="btns">
          <a class="btn btn-teal" data-dir-phone href="#"></a>
          <a class="btn btn-ghost" data-dir-email href="#"></a>
        </div>
      </div>
    </div>
  </section>

  <section class="sec">
    <h2>More in this section</h2>
    <div class="rule"></div>
    <div class="grid" style="--min:300px">
      <a class="card" href="child-find.html"><h3>Child Find</h3>
        <p>How the district identifies students with suspected disabilities, and how to request an evaluation.</p>
        <span class="more">Read more {icon(ARROW, 16, 'currentColor', '2.2')}</span></a>
      <a class="card" href="proportionate-share.html"><h3>Proportionate Share Services</h3>
        <p>Services for parentally placed private school and homeschooled students who live within district boundaries.</p>
        <span class="more">Read more {icon(ARROW, 16, 'currentColor', '2.2')}</span></a>
      <a class="card" href="resources.html"><h3>Resources &amp; Forms</h3>
        <p>Procedural safeguards, parent guides, and the organizations families use most.</p>
        <span class="more">Read more {icon(ARROW, 16, 'currentColor', '2.2')}</span></a>
    </div>
  </section>

</div></div>
'''

# =============================================================================
# Child Find
# =============================================================================
CHILD_FIND = f'''
<div class="page"><div class="wrap split">
  <div class="main prose">

    <section>
      <h2>How we identify students</h2>
      <div class="rule"></div>
      <p>District 165 looks for students who may have a disability in several ways:</p>
      <ul>
        <li>Preschool screenings held through the district</li>
        <li>Outside testing arranged by a parent with a physician</li>
        <li>A referral from a parent or guardian</li>
        <li>A referral from school staff</li>
        <li>A referral from a state agency, such as DCFS</li>
      </ul>
    </section>

    <section style="padding-top:40px">
      <h2>Preschool screenings</h2>
      <div class="rule"></div>
      <p data-screening></p>
      <p>Screenings include vision and hearing checks. To schedule one, contact
         <span data-pre-building></span> at <a data-pre-phone href="#"></a>, or
         <span data-pre-name></span>, <span data-pre-title></span><span data-hide-with="data-pre-email">,
         at <a data-pre-email href="#"></a></span>.</p>
    </section>

    <section style="padding-top:40px">
      <h2>Requesting an evaluation</h2>
      <div class="rule"></div>
      <p>Any parent or guardian can ask the district to evaluate their child. Here is what happens:</p>
      <ol class="steps" style="margin-top:24px">
        <li>
          <h3>Put your request in writing</h3>
          <p>Send a written request to your child's building principal or to <span data-dir-name></span>,
             <span data-dir-title></span>. Describe your concerns and how they affect your child at school.</p>
        </li>
        <li>
          <h3>We contact you within <span data-contact-days></span> school days</h3>
          <p>The district reaches out to schedule a meeting to talk through your concerns and decide whether
             an evaluation is warranted.</p>
        </li>
        <li>
          <h3>You give consent, and the evaluation begins</h3>
          <p>Nothing starts without your written consent. Once you give it, the district has
             <span data-eval-days></span> school days to complete the evaluation.</p>
        </li>
        <li>
          <h3>The team decides eligibility</h3>
          <p>A team that includes you reviews the results. A student is eligible when they have a disability
             that significantly affects their performance in the classroom.</p>
        </li>
        <li>
          <h3>An IEP is written</h3>
          <p>For an eligible student, the team writes an Individualized Education Program.</p>
        </li>
      </ol>
    </section>

    <section style="padding-top:40px">
      <h2>What the evaluation covers</h2>
      <div class="rule"></div>
      <p>A team evaluates your child in all areas of the suspected disability:</p>
      <ul>
        <li>Academic performance</li>
        <li>General intelligence</li>
        <li>Communication</li>
        <li>Health, including hearing and vision</li>
        <li>Motor abilities</li>
        <li>Social and emotional status</li>
      </ul>
      <p>Students receiving services are reevaluated every <span data-reeval-years></span> years.</p>
    </section>

    <section style="padding-top:40px">
      <h2>The IEP</h2>
      <div class="rule"></div>
      <p>An Individualized Education Program sets out what your child needs and how the district will provide it.
         Every IEP includes:</p>
      <ul>
        <li>Present levels of performance</li>
        <li>Accommodations or modifications</li>
        <li>Annual goals, with progress monitored three times a year</li>
        <li>Special education and related services</li>
      </ul>
      <p>The IEP is reviewed at least once a year, and the team can amend it at any time.</p>
    </section>

  </div>
  <aside class="side">
    {director_card()}
    {translate_card()}
    <div class="card">
      <h3>Elsewhere in this section</h3>
      <ul class="linklist">
        <li><a href="index.html">Special Education overview</a></li>
        <li><a href="proportionate-share.html">Proportionate Share Services</a></li>
        <li><a href="resources.html">Resources &amp; Forms</a></li>
      </ul>
    </div>
  </aside>
</div></div>
'''

# =============================================================================
# Proportionate Share Services
# =============================================================================
SHARE = f'''
<div class="page"><div class="wrap split">
  <div class="main prose">

    <section>
      <h2>Who this is for</h2>
      <div class="rule"></div>
      <p>Under IDEA, districts set aside a share of their federal special education funding for eligible students
         with disabilities who live within district boundaries but do not attend a district school &mdash; students
         placed by their parents in a private school, and students who are homeschooled.</p>
    </section>

    <section style="padding-top:40px">
      <h2>An Individual Service Plan, not an IEP</h2>
      <div class="rule"></div>
      <p>A student served this way receives an Individual Service Plan rather than an Individualized Education
         Program. The plan describes the specific services the district will provide.</p>
      <p>Services are equitable, but they are not identical to what a student would receive in a district school.
         No individual student has a right to any particular service under proportionate share.</p>
    </section>

    <section style="padding-top:40px">
      <h2>How services are decided</h2>
      <div class="rule"></div>
      <p>Each May, the district holds a consultation with representatives of the private schools and with parents.
         Together they decide which services the proportionate share funding will provide for the coming year.</p>
      <p>Because the funding is a fixed share, the services available are limited by what that amount covers.</p>
    </section>

    <section style="padding-top:40px">
      <h2>Changing to district services</h2>
      <div class="rule"></div>
      <p>A student can move to full special education services in a district school at any time. Students receiving
         proportionate share services are reevaluated every <span data-reeval-years></span> years, the same as any
         student with an IEP.</p>
    </section>

    <section style="padding-top:40px">
      <div class="sandcard">
        <h3>Think your child may qualify?</h3>
        <p>If your child attends a private school within District 165 boundaries or is homeschooled, and you suspect
           a disability, start with Child Find &mdash; the evaluation process is the same.</p>
        <a class="btn btn-sand" href="child-find.html">How to request an evaluation {icon(ARROW, 18, 'currentColor', '2.2')}</a>
      </div>
    </section>

  </div>
  <aside class="side">
    {director_card()}
    {translate_card()}
    <div class="card">
      <h3>Elsewhere in this section</h3>
      <ul class="linklist">
        <li><a href="index.html">Special Education overview</a></li>
        <li><a href="child-find.html">Child Find</a></li>
        <li><a href="resources.html">Resources &amp; Forms</a></li>
      </ul>
    </div>
  </aside>
</div></div>
'''

# =============================================================================
# Resources & Forms
# =============================================================================
RESOURCES = f'''
<div class="page"><div class="wrap split">
  <div class="main">

    <section>
      <h2>Parent rights &amp; guides</h2>
      <div class="rule"></div>
      <ul class="docs" data-documents></ul>
    </section>

    <section style="padding-top:52px">
      <h2>State &amp; community resources</h2>
      <div class="rule"></div>
      <div class="grid" style="--min:280px" data-resources></div>
    </section>

  </div>
  <aside class="side">
    {director_card()}
    {translate_card()}
    <div class="card">
      <h3>Elsewhere in this section</h3>
      <ul class="linklist">
        <li><a href="index.html">Special Education overview</a></li>
        <li><a href="child-find.html">Child Find</a></li>
        <li><a href="proportionate-share.html">Proportionate Share Services</a></li>
      </ul>
    </div>
  </aside>
</div></div>
'''

PAGES = [
    ('index.html', 'overview', 'Special Education',
     'Special education services at Marengo Union Elementary CSD #165 — services, eligibility, and who to contact.',
     INDEX_HERO, INDEX),
    ('child-find.html', 'child-find', 'Child Find',
     'How District 165 identifies students with suspected disabilities, and how to request an evaluation.',
     sub_hero('Identifying Students with Suspected Disabilities',
              'How the district finds students who may need special education services, and how any parent can '
              'ask for an evaluation.'),
     CHILD_FIND),
    ('proportionate-share.html', 'share', 'Proportionate Share Services',
     'Special education services for private school and homeschooled students within District 165 boundaries.',
     sub_hero('Proportionate Share Services',
              'Services for eligible students with disabilities who are parentally placed in private schools or '
              'homeschooled within district boundaries.'),
     SHARE),
    ('resources.html', 'resources', 'Resources &amp; Forms',
     'Procedural safeguards, parent guides, and state and community resources for District 165 families.',
     sub_hero('Resources &amp; Forms',
              'Your rights as a parent, state and federal guides, and the local organizations families in McHenry '
              'County use most. English and Spanish versions are linked side by side.'),
     RESOURCES),
]

for fn, key, title, desc, hero, body in PAGES:
    with open(os.path.join(HERE, fn), 'w') as f:
        f.write(page(key, title, desc, hero, body))
print('built', len(PAGES), 'pages')
