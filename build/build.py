import os, re
B=os.path.dirname(os.path.abspath(__file__)); R=os.environ.get('OUT_DIR') or os.path.dirname(B)
rd=lambda n: open(os.path.join(B,n)).read()
CSS=open(os.path.join(B,'site.css')).read()
GA=rd('ga.html'); LOGO=rd('logo.svg').strip(); MODAL=rd('modal.html'); PRIVACY=rd('privacy.html'); SCRIPTS=rd('scripts.js'); LEGACY=rd('legacy.css'); ROOT=rd('root.css')
import hashlib
PHONE_FIX='''
/* ── Phone fixes for the legacy privacy page and modal (must come after the legacy rules) ── */
@media (max-width: 860px) {
  .privacy-layout { grid-template-columns: minmax(0, 1fr); padding: 0 1rem; }
  .privacy-sidebar { display: none; }
  .privacy-content-area { padding: 2rem 0 4rem; min-width: 0; }
  .privacy-section { overflow-wrap: anywhere; }
  .privacy-table { display: block; overflow-x: auto; max-width: 100%; }
  .privacy-hero .container { padding: 0 1rem; }
  .modal-box { width: calc(100% - 32px); max-width: 100%; }
}

'''
CSS_OUT=CSS+'\n/* ── Legacy: demo modal + privacy policy page (unchanged from the previous site) ── */\n'+ROOT+LEGACY+PHONE_FIX
open(os.path.join(R,'assets','site.css'),'w').write(CSS_OUT)

I={
 'search':'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>',
 'research':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path><path d="M8 11h6M11 8v6"></path></svg>',
 'verify':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6l7-3z"></path><path d="M9 12l2 2 4-4"></path></svg>',
 'monitor':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0v5l2 3H4l2-3V8z"></path><path d="M10 19a2 2 0 0 0 4 0"></path></svg>',
 'arrow':'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"></path></svg>',
 'check':'<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l4 4 10-10"></path></svg>',
}
def li(items): return ''.join('<li><span class="tick">%s</span>%s</li>'%(I['check'],t) for t in items)

def head(title, desc, canonical, extra=''):
    ver=hashlib.sha1(CSS_OUT.encode('utf-8')).hexdigest()[:8]
    html=HEAD_TPL % dict(t=title, d=desc, c=canonical, ga=GA.rstrip('\n'), x=extra)
    return html.replace('/assets/site.css"', '/assets/site.css?v='+ver+'"')

HEAD_TPL='''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>%(t)s</title>
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <meta name="description" content="%(d)s" />
  <meta name="theme-color" content="#0C1830" />
  <link rel="canonical" href="%(c)s" />

  <!-- Open Graph / social sharing -->
  <meta property="og:site_name" content="Givalgo" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="%(c)s" />
  <meta property="og:title" content="%(t)s" />
  <meta property="og:description" content="%(d)s" />
  <meta property="og:image" content="https://givalgo.ai/givalgo-og.png" />
  <meta property="og:image:width" content="2203" />
  <meta property="og:image:height" content="847" />
  <meta property="og:image:alt" content="Givalgo — Research, verify, and monitor the nonprofits you fund" />

  <!-- Twitter / X card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="%(t)s" />
  <meta name="twitter:description" content="%(d)s" />
  <meta name="twitter:image" content="https://givalgo.ai/givalgo-og.png" />

%(ga)s
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/assets/site.css" />
  <script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"Organization","@id":"https://givalgo.ai/#org","name":"Givalgo","url":"https://givalgo.ai/","logo":"https://givalgo.ai/apple-touch-icon.png","sameAs":["https://www.linkedin.com/company/givalgo"]},{"@type":"WebSite","@id":"https://givalgo.ai/#site","url":"https://givalgo.ai/","name":"Givalgo","description":"Research, verify, and monitor grantees.","publisher":{"@id":"https://givalgo.ai/#org"}}]}</script>
%(x)s</head>
'''

CHEV='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg>'
USECASE_LINKS=[('/for/daf-sponsors/','DAF sponsors &amp; community foundations','Verify every recommendation before it moves'),
               ('/for/platforms/','Grant management &amp; giving platforms','Embed verification and data in your product'),
               ('/for/foundations/','Private &amp; corporate foundations','Prospect, vet, and brief in one workspace'),
               ('/for/cpas/','CPA and Tax Consultants','Researched lists of nonprofit prospects'),
               ('/for/nonprofits/','Nonprofits &amp; grantseekers','The foundations most likely to fund you')]
ABOUT_LINKS=[('/team/','Team','The founders behind Givalgo'),
             ('/insights/','Insights','Data and analysis on US giving')]
def nav(on_pricing=False, current=None):
    p='/' if (on_pricing or current) else ''
    products=('<div class="menu" id="productsMenu">'
              '<button type="button" class="menu-btn" aria-haspopup="true" aria-expanded="false" aria-controls="productsPanel" onclick="toggleMenu(event, this)">Products '+CHEV+'</button>'
              '<div class="menu-panel" id="productsPanel" role="menu">'
              '<a role="menuitem" href="'+p+'#discover"><b>Discover</b><span>The workspace for grantmaking teams</span></a>'
              '<a role="menuitem" href="'+p+'#apis"><b>APIs</b><span>Verify, Data, Research, and FaithVerify</span></a>'
              '</div></div>')
    usecases=('<div class="menu" id="usecasesMenu">'
              '<button type="button" class="menu-btn" aria-haspopup="true" aria-expanded="false" aria-controls="usecasesPanel" onclick="toggleMenu(event, this)">Use Cases '+CHEV+'</button>'
              '<div class="menu-panel" id="usecasesPanel" role="menu">'
              + ''.join('<a role="menuitem" href="%s"%s><b>%s</b><span>%s</span></a>'%(h, ' aria-current="page"' if h==current else '', t, d) for h,t,d in USECASE_LINKS) +
              '</div></div>')
    about=('<div class="menu" id="aboutMenu">'
           '<button type="button" class="menu-btn" aria-haspopup="true" aria-expanded="false" aria-controls="aboutPanel" onclick="toggleMenu(event, this)">About '+CHEV+'</button>'
           '<div class="menu-panel" id="aboutPanel" role="menu">'
           + ''.join('<a role="menuitem" href="%s"%s><b>%s</b><span>%s</span></a>'%(h, ' aria-current="page"' if h==current else '', t, d) for h,t,d in ABOUT_LINKS) +
           '</div></div>')
    links=[('Docs','https://docs.givalgo.ai/'),('Pricing','/pricing/')]
    a=''.join('<a href="%s"%s>%s</a>'%(h,' aria-current="page"' if ((t=='Pricing' and on_pricing) or (current or '').startswith(h)) else '',t) for t,h in links)
    def m_link(t,h): return '<a onclick="closeMobileNav()" href="%s">%s</a>'%(h,t)
    def m_group(label, links): return '<details class="m-group"><summary>%s %s</summary><div class="m-sub">%s</div></details>'%(label, CHEV, ''.join(m_link(t,h) for t,h in links))
    mobile=(m_group('Products',[('Discover',p+'#discover'),('APIs',p+'#apis')])
            +m_group('Use Cases',[(t,h) for h,t,d in USECASE_LINKS])
            +m_link('Docs','https://docs.givalgo.ai/')+m_link('Pricing','/pricing/')
            +m_group('About',[(t,h) for h,t,d in ABOUT_LINKS]))
    return '''<a class="skip" href="#main">Skip to content</a>
<header class="nav" id="siteNav">
  <div class="container nav-inner">
    <a class="logo" href="/" aria-label="Givalgo home">@@LOGO@@</a>
    <nav class="nav-links" aria-label="Primary">%s%s%s%s</nav>
    <div class="nav-actions">
      <a class="nav-signin" href="https://discover.givalgo.ai/?signin=1">Sign in</a>
      <button type="button" class="btn btn-primary btn-sm" onclick="openModal()">Book a demo</button>
      <button type="button" class="hamburger" id="hamburger" aria-label="Open menu" aria-controls="mobileNav" aria-expanded="false" onclick="toggleMobileNav()"><span></span><span></span><span></span></button>
    </div>
  </div>
  <nav class="mobile-nav" id="mobileNav" aria-label="Mobile">%s<a href="https://discover.givalgo.ai/?signin=1">Sign in</a><button type="button" class="btn btn-primary" onclick="closeMobileNav(); openModal()">Book a demo</button></nav>
</header>
''' % (products, usecases, a, about, mobile)

FOOTER='''<footer class="footer" id="footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <a class="logo" href="/" aria-label="Givalgo home">@@LOGO@@</a>
      <p>Nonprofit intelligence for grantmakers. Available as the Discover app or as APIs.</p>
    </div>
    <div><h4>Products</h4><a href="https://discover.givalgo.ai">Discover</a><a href="/#apis">APIs</a><a href="/pricing/">Pricing</a></div>
    <div><h4>Developers</h4><a href="https://docs.givalgo.ai/">API documentation</a><a href="https://docs.givalgo.ai/">Getting started</a><a href="#" onclick="openModal(); return false;">Book a demo</a></div>
    <div><h4>Company</h4><a href="/team/">Team</a><a href="/insights/">Insights</a><a href="#" onclick="openModal(); return false;">Contact us</a>%s<a href="https://www.linkedin.com/company/givalgo" target="_blank" rel="noopener">LinkedIn</a></div>
  </div>
  <div class="container footer-bottom">© 2026 Givalgo, Inc. All rights reserved. Data sourced from IRS public records.</div>
</footer>
'''
def footer(on_pricing=False):
    priv='<a href="/?page=privacy">Privacy policy</a>' if on_pricing else '<a href="/?page=privacy" onclick="showPrivacy(); return false;">Privacy policy</a>'
    return FOOTER % priv


# ---------------- Chapter demos (pure CSS loops; keyframes in site.css) ----------------
def _frame(label, inner):
    return ('<div class="demo" aria-hidden="true"><div class="demo-head"><span>%s</span></div><div class="demo-body">%s</div></div>' % (label, inner))
def research_demo():
    rows=[("Northside Community Kitchen","Chicago, IL · $10M–$50M · 3 grants over $1M","Strong fit","r1"),
          ("Harborlight Food Collective","Chicago, IL · $5M–$10M · growing 3 yrs","Strong fit","r2"),
          ("Prairie Table Pantry","Chicago, IL · $1M–$5M · 2 grants over $1M","Good fit","r3")]
    rr=''.join('<div class="demo-row %s"><div class="min0"><div class="demo-name">%s</div><div class="demo-meta">%s</div></div><span class="demo-fit">%s</span></div>'%(c,a,b,f) for a,b,f,c in rows)
    inner=('<div class="demo-search">%s<span class="demo-q"><span class="q-type">food banks in Chicago that got over $1M in grants</span><span class="q-caret"></span></span><span class="demo-tag">ASK</span></div>'
           '<div class="demo-thinking mono">Reading 1.9M profiles and 3.6M grants…</div>'
           '<div class="demo-rows">%s</div>'
           '<div class="demo-foot mono"><span>3 of 27 shown · judged for fit</span><span>Export CSV →</span></div>') % (I['search'], rr)
    return _frame("ASK · PLAIN-ENGLISH SEARCH", inner)
def verify_demo():
    checks=[("IRS status","Active"),("Pub 78","Listed"),("Revocation","Not revoked"),("State registries","Clear"),("OFAC · organization","Clear"),("OFAC · leadership","Clear · 3 officers")]
    rows=''.join('<div class="demo-chk"><b>%s</b><span class="v%d">%s%s</span></div>'%(k,i+1,I['check'],v) for i,(k,v) in enumerate(checks))
    inner=('<div class="demo-org"><div><div class="demo-name lg">Riverbend Family Pantry</div><div class="demo-meta">EIN 12-3456789 · Brooklyn, NY</div></div><span class="demo-tag">VERIFY NOW</span></div>'
           '<div class="demo-chks"><div class="scan"></div>%s</div>'
           '<div class="demo-foot mono"><span>6 checks · under 100 ms · report saved to the grant file</span><span class="stamp">%sELIGIBLE</span></div>') % (rows, I['verify'])
    return _frame("VERIFY · SIX-STEP CHECK", inner)
def monitor_demo():
    orgs=[("Riverbend Family Pantry","Brooklyn, NY",("a1","Adverse media · 2 articles","red")),
          ("Harborlight Food Collective","Chicago, IL",("a2","New Form 990 filed · FY2025","teal")),
          ("Maple Street Youth Alliance","Austin, TX",("a3","Leadership change on latest 990","teal")),
          ("Open Door Housing Trust","Denver, CO",None)]
    rows=''
    for n,c,al in orgs:
        badge=('<span class="demo-alert %s %s">%s</span>'%(al[0],al[2],al[1])) if al else '<span class="demo-meta">No change</span>'
        rows+='<div class="demo-watch"><div class="min0 flex"><span class="pulse"></span><span class="demo-name sm">%s</span><span class="demo-meta city">%s</span></div>%s</div>'%(n,c,badge)
    inner=('<div class="demo-org"><div class="flex teal">%s<span class="demo-name lg">Watch · 4 organizations</span></div><span class="demo-tag hide-sm">IRS · SANCTIONS · ADVERSE MEDIA</span></div>'
           '<div class="demo-chks">%s</div>'
           '<div class="demo-foot mono"><span>Checked nightly · alerts by email the moment something changes</span></div>') % (I['monitor'].replace('width="22" height="22"','width="20" height="20" class="bell"'), rows)
    return _frame("WATCH · PORTFOLIO MONITORING", inner)
CHAPTERS=[
 ("01","RESEARCH","Find the right organizations, fast.",["Search 1.9M nonprofits and 151K funders by cause, place, size, and financials, or ask in plain English for a judged shortlist.","See who funds whom across 3.6M mapped grants, then export the shortlist.","AI Diligence Briefs: a cited memo on any organization, shaped around the questions that matter most to you."],research_demo),
 ("02","VERIFY","Every check, before money moves.",["IRS status, Pub 78, revocation, state registries, and OFAC screening for the organization and its leadership, in one click.","A shareable verification report, saved to the grant file.","Bulk verification: check up to 1,000 organizations in one go."],verify_demo),
 ("03","MONITOR","Know the moment something changes.",["Watch tracks your grantees across IRS filings, sanctions lists, and adverse media.","Alerts by email when status, sanctions exposure, or news coverage changes.","Human-in-the-loop review on every alert, so you get the signal and none of the noise."],monitor_demo),
]
def chapter(n, name, title, points, demo, flip, alt):
    li=''.join('<li><span class="mono num">%s.%d</span><span>%s</span></li>'%(n.lstrip('0'),i+1,p) for i,p in enumerate(points))
    text=('<div class="ch-text"><div class="ch-stamp"><span class="mono ch-name">%s</span></div><h3>%s</h3><ul class="ch-points">%s</ul></div>'%(name,title,li))
    return ('<section class="sec chapter%s%s" id="%s"><div class="container ch-grid%s">%s<div class="ch-demo">%s</div></div></section>'
            % (' sec-alt' if alt else '', '', name.lower(), ' flip' if flip else '', text, demo()))
API_TILES='''<section class="sec" id="api-products">
  <div class="container">
    <div class="tiles">
      <div class="tile"><h3>Verify API</h3><p class="tile-sub">Real-time eligibility and sanctions verification</p><ul>%(t0_li)s</ul></div>
      <div class="tile"><h3>Data API</h3><p class="tile-sub">Search, prospect, and profile any nonprofit</p><ul>%(t1_li)s</ul></div>
      <div class="tile"><h3>Research API</h3><p class="tile-sub">Autonomous due diligence, delivered as a brief</p><ul>%(t2_li)s</ul></div>
      <div class="tile"><h3>FaithVerify API</h3><p class="tile-sub">Denomination and religious-organization verification</p><ul>%(t3_li)s</ul></div>
    </div>
  </div>
</section>
'''
def chapters_html():
    intro=('<section class="sec ch-intro" id="discover"><div class="container"><div class="eyebrow">GIVALGO DISCOVER</div>'
           '<h2>One place to find, check, and follow <em>every</em> grantee.</h2>'
           '<p class="lead lead-wide">Every claim on Discover is grounded in IRS, state registry, sanctions, and web data. We structure it, let you check it in real time, and keep watching after the money moves.</p>'
           '<div class="cta-row"><a class="btn btn-primary" href="https://discover.givalgo.ai">Open Discover %s</a><span class="hint">Free to start · Pro $20/mo · 14-day trial, no card</span></div></div></section>' % I['arrow'])
    return intro + ''.join(chapter(n,name,t,pts,d, flip=(i%2==1), alt=(i%2==1)) for i,(n,name,t,pts,d) in enumerate(CHAPTERS))

# ---------------- API chapters (dark terminal demos) ----------------
def _dframe(label, inner):
    return '<div class="demo demo-dark" aria-hidden="true"><div class="demo-head"><span>%s</span></div><div class="demo-body term">%s</div></div>' % (label, inner)
def verify_api_demo():
    lines=[('"status"','"ELIGIBLE"'),('"pub78_listed"','true'),('"revoked"','false'),('"state_registries"','"CLEAR"'),('"ofac_organization"','"CLEAR"'),('"ofac_leadership"','"CLEAR · 3 officers screened"'),('"report_url"','"…/reports/12-3456789.pdf"')]
    resp=''.join('<div class="tl j%d"><span class="k">%s</span>: <span class="val">%s</span>%s</div>'%(i+1,k,v,',' if i<len(lines)-1 else '') for i,(k,v) in enumerate(lines))
    inner=('<div class="tl"><span class="m">POST</span> /v1/verify <span class="dim">·</span> <span class="q-type2">{"ein": "12-3456789"}</span><span class="q-caret light"></span></div>'
           '<div class="tl ok-line"><span class="ok">→ 200 OK</span> <span class="dim">· 87 ms</span></div>'
           '<div class="tl dim resp-open">{</div>%s<div class="tl dim resp-close">}</div>'
           '<div class="term-foot"><span class="dim">Bulk Verify: up to 20K EINs per request</span><span class="badge-ok badge-in">ELIGIBLE</span></div>') % resp
    return _dframe("VERIFY API · ONE CALL", inner)
def data_api_demo():
    hits=[("Northside Community Kitchen","12-3456789"),("Harborlight Food Collective","98-7654321"),("Prairie Table Pantry","11-2233445")]
    hl=''.join('<div class="tl h%d">  {"name": <span class="val">"%s"</span>, "ein": <span class="val">"%s"</span>, "revenue_band": <span class="val">"$1M–$50M"</span>},</div>'%(i+1,n,e) for i,(n,e) in enumerate(hits))
    fields=['revenue_total','expenses_total','net_assets','program_ratio','officers[3].compensation','grants_received[]','grants_made[]','board_independent_pct','fundraising_efficiency','filing_years[5]']
    fl=''.join('<span class="fld f%d">%s</span>'%(i+1,f) for i,f in enumerate(fields))
    inner=('<div class="tl"><span class="m">GET</span> /v1/orgs/search?q=<span class="val">food+bank</span>&amp;state=<span class="val">IL</span></div>'
           '<div class="tl dim">→ 3 of 128 results</div>%s'
           '<div class="tl sep"><span class="m">GET</span> /v1/orgs/12-3456789?fields=<span class="val">pro</span> <span class="dim">· Data Pro API</span></div>'
           '<div class="fields">%s<span class="fld more">… 450+ fields</span></div>'
           '<div class="term-foot"><span class="dim">Every 990, 990-EZ, and 990-PF · nightly refresh</span><span class="counter">450+</span></div>') % (hl, fl)
    return _dframe("DATA API · SEARCH, PROFILE, DATA PRO", inner)
def research_api_demo():
    steps=[("Reading 990s · FY2021–2024","s1"),("Screening IRS, OFAC and California registries","s2"),("Checking the website against the 990","s3"),("Writing the brief","s4")]
    sl=''.join('<div class="tl step %s"><span class="tick">%s</span>%s</div>'%(c,I['check'],t) for t,c in steps)
    brief=[("Summary","Small, volunteer-run pantry; consistent filings; no governance flags."),("Financial health","8.7 months of cash; 97.8% of spending on programs. <span class=\"cite\">IRS 990</span>"),("Questions to ask","How is the new warehouse lease funded? <span class=\"cite\">AI-written</span>")]
    bl=''.join('<div class="brief-row b%d"><b>%s</b><span>%s</span></div>'%(i+1,h,t) for i,(h,t) in enumerate(brief))
    inner=('<div class="tl"><span class="m">POST</span> /v1/research <span class="dim">·</span> {"ein": <span class="val">"12-3456789"</span>}</div>'
           '<div class="steps">%s</div>'
           '<div class="brief">%s</div>'
           '<div class="term-foot"><span class="dim">Every section sourced · written with AI</span><span class="badge-ok badge-in2">BRIEF READY</span></div>') % (sl, bl)
    return _dframe("RESEARCH API · DUE-DILIGENCE BRIEF", inner)
def faith_api_demo():
    checks=[("Listed in the denominational directory","c1"),("Active congregation confirmed","c2"),("IRS group ruling matched","c3"),("501(c)(3) equivalent · gifts deductible","c4")]
    cl=''.join('<div class="tl step %s"><span class="tick">%s</span>%s</div>'%(c,I['check'],t) for t,c in checks)
    inner=('<div class="tl"><span class="m">GET</span> /v1/faithverify?ein=<span class="val">33-4455667</span></div>'
           '<div class="tl"><span class="val">"Grace Chapel of Maple Street"</span> <span class="dim">· Austin, TX · no 990 on file</span></div>'
           '<div class="tl dim">denomination: <span class="val">"Methodist"</span> · directory: <span class="val">"listed"</span></div>'
           '<div class="steps">%s</div>'
           '<div class="term-foot"><span class="dim">Covers 90%%+ of American churches</span><span class="badge-ok badge-in3">VERIFIED</span></div>') % cl
    return _dframe("FAITHVERIFY API · RELIGIOUS ORGANIZATIONS", inner)
API_CHAPTERS=[
 ("VERIFY API","Eligibility and sanctions, in one call.",["Active 501(c)(3) status, Pub 78, group exemption","IRS auto-revocation, California FTB and AG registries","OFAC screening of the org and every officer and director","Bulk Verify up to 20K EINs, plus a shareable Report API"],verify_api_demo),
 ("DATA API","Search, prospect, and profile any nonprofit.",["Filter searches by cause, geography, or financials","Plain-English searches matched to the right nonprofits","More than six years of rich data on every nonprofit","450+ extracted and computed attributes"],data_api_demo),
 ("RESEARCH API","A complete diligence brief, on demand.",["A complete diligence brief for any EIN, in one call","Financials, governance, risk flags, and peer benchmarks","AI reads the organization's website and checks it against its 990s","Every section labeled: IRS and state records, the website, or AI"],research_api_demo),
 ("FAITHVERIFY API","Verify organizations that never file a 990.",["Status verification for over 90% of American churches","IRS group exemption mapping and hierarchy","Affiliation confirmed against denominational registers","Built for DAFs, community foundations, workplace giving"],faith_api_demo),
]
def api_chapters_html():
    out=''
    for i,(name,title,pts,demo) in enumerate(API_CHAPTERS):
        flip=(i%2==1); alt=(i%2==0)   # the API intro is off-white, so the first chapter is white
        li=''.join('<li><span class="mono num">%d.%d</span><span>%s</span></li>'%(i+1,j+1,p) for j,p in enumerate(pts))
        text='<div class="ch-text"><div class="ch-stamp"><span class="mono ch-name">%s</span></div><h3>%s</h3><ul class="ch-points">%s</ul></div>'%(name,title,li)
        out+='<section class="sec chapter%s" id="%s"><div class="container ch-grid%s">%s<div class="ch-demo">%s</div></div></section>'%(' sec-alt' if not alt else '', name.lower().replace(' ','-'), ' flip' if flip else '', text, demo())
    return out

LANDING='''<main id="main">
<section class="hero" id="top">
  <div class="container hero-inner">
    <h1>Research, verify, and monitor<br><span>the nonprofits you fund.</span></h1>
    <p class="lead">Search 1.9M organizations, run compliance checks, and get alerted when something changes. Built on IRS and state data, sanctions lists, and the open web. Free to start.</p>
    <form class="search" id="heroSearch" action="https://discover.givalgo.ai/search" method="get" target="_blank" rel="noopener">
      <div class="tabs" role="tablist" aria-label="Search mode">
        <button type="button" class="tab on" role="tab" aria-selected="true" data-mode="search">%(search)s Search</button>
        <button type="button" class="tab" role="tab" aria-selected="false" data-mode="ask">Ask</button>
      </div>
      <label class="sr-only" for="q">Search nonprofits</label>
      <div class="bar">
        <span class="bar-icon">%(search)s</span>
        <input id="q" name="q" type="text" autocomplete="off" placeholder="EIN, org name, keywords, or cause and location" />
        <button type="submit" class="btn btn-primary">Search %(arrow)s</button>
      </div>
      <div class="chips"><span>Try:</span>
        <a href="https://discover.givalgo.ai/search?q=American%%20Red%%20Cross" target="_blank" rel="noopener">American Red Cross</a>
        <a href="https://discover.givalgo.ai/search?q=53-0196605" target="_blank" rel="noopener">53-0196605</a>
        <a href="https://discover.givalgo.ai/search?q=food%%20pantry%%20Brooklyn" target="_blank" rel="noopener">food pantry Brooklyn</a>
        <a href="https://discover.givalgo.ai/search?q=after%%20school%%20Texas" target="_blank" rel="noopener">after school Texas</a>
      </div>
      <p class="hint" id="searchHint">No account needed. 2 free searches, then sign up free. Opens in Discover.</p>
    </form>
  </div>
</section>

<section class="backed">
  <div class="container"><span class="eyebrow-xs">BACKED BY</span><a href="https://www.blackbaud.com/social-good-startup-program" target="_blank" rel="noopener">Blackbaud Social Good Startup Program</a></div>
</section>

%(chapters)s

<section class="sec sec-alt" id="apis">
  <div class="container api-intro">
    <div class="eyebrow">GIVALGO API</div>
    <h2>Build nonprofit verification and data into your platform.</h2>
    <p class="lead lead-wide">The same data behind Discover, delivered as APIs. Verify, enrich, and prospect inside your own product, refreshed daily from multiple sources.</p>
    <div class="stats stats-center">
      <div><b>1.9M+</b><span>NONPROFITS VERIFIED</span></div>
      <div><b>3.6M+</b><span>GRANTS MAPPED</span></div>
      <div><b>1.3B+</b><span>STRUCTURED DATA POINTS</span></div>
      <div><b>&lt;100ms</b><span>AVG. API RESPONSE</span></div>
    </div>
    <div class="cta-row api-cta"><button type="button" class="btn btn-primary" onclick="openModal()">Talk to Sales %(arrow)s</button><span class="hint">API provisioned in less than 24 hours</span></div>
  </div>
</section>
%(api_body)s

<section class="sec close" id="get-started">
  <div class="container">
    <h2>Start with Discover,<br>or build with the API.</h2>
    <div class="cta-row center"><a class="btn btn-primary" href="https://discover.givalgo.ai">Open Discover %(arrow)s</a><button type="button" class="btn btn-outline" onclick="openModal()">Talk to Sales</button></div>
    <p class="hint">Discover is free to start, no card required · API provisioned in less than 24 hours</p>
  </div>
</section>
</main>
''' % dict(I, chapters=chapters_html(), api_body=api_chapters_html(),
  t0_li=li(["Active 501(c)(3) status, Pub 78, group exemption", "IRS auto-revocation, California FTB and AG registries", "OFAC screening of the org and every officer and director", "Bulk Verify up to 20K EINs, plus a shareable Report API"]),
  t1_li=li(["Search by cause, place, size, financials, or funder, or Ask", "Profiles from every 990, 990-EZ, and 990-PF filing", "Grants made and received, funder-to-recipient mapping", "Data Pro API: 450+ fields on any single organization"]),
  t2_li=li(["A complete diligence brief for any EIN, in one call", "Financials, governance, risk flags, and peer benchmarks", "AI reads the organization's website and checks it against its 990s", "Every section labeled: IRS and state records, the website, or AI"]),
  t3_li=li(["Status verification for over 90% of American churches", "IRS group exemption mapping and hierarchy", "Affiliation confirmed against denominational registers", "Built for DAFs, community foundations, workplace giving"]),
)

def tier(name, price, per, who, feats, cta_label, cta_href, primary, note, popular=False, price_id=None, note_id=None):
    return '''<div class="tier%s">
  <div class="tier-top"><span class="tier-name">%s</span>%s</div>
  <div class="tier-price"><span class="amount"%s>%s</span><span class="per">%s</span></div>
  <p class="tier-who">%s</p>
  <div class="tier-cta"><a class="btn %s" href="%s"%s>%s</a><span class="hint"%s>%s</span></div>
  <ul>%s</ul>
</div>''' % (' popular' if popular else '', name, '<span class="badge">MOST POPULAR</span>' if popular else '',
             ' id="%s"'%price_id if price_id else '', price, per, who,
             'btn-primary' if primary else 'btn-outline', cta_href, '' if cta_href.startswith('#') else ' target="_blank" rel="noopener"', cta_label,
             ' id="%s"'%note_id if note_id else '', note, li(feats))

PRICING='''<main id="main">
<section class="hero hero-sm">
  <div class="container hero-inner">
    <div class="eyebrow">PRICING</div>
    <h1>Start free. Scale when you are ready.</h1>
    <p class="lead">Discover is self-serve and free to start. APIs are priced for your volume and use case.</p>
  </div>
</section>

<section class="sec" id="discover-pricing">
  <div class="container">
    <div class="pricing-head">
      <div><div class="eyebrow">GIVALGO DISCOVER</div><h2>The workspace for grantmaking teams.</h2></div>
      <div class="billing">
        <div class="tabs" role="tablist" aria-label="Billing period">
          <button type="button" class="tab" role="tab" aria-selected="false" data-billing="monthly">Monthly</button>
          <button type="button" class="tab on" role="tab" aria-selected="true" data-billing="annual">Annual <span class="save">Save 20%%</span></button>
        </div>
        <span class="hint">Cancel anytime · No long-term contracts</span>
      </div>
    </div>
    <div class="tiers">
%(free)s
%(pro)s
%(adv)s
    </div>
  </div>
</section>

<section class="sec sec-alt" id="api-pricing">
  <div class="container">
    <div class="eyebrow">GIVALGO API</div>
    <h2>Build nonprofit verification and data into your platform.</h2>
    <div class="api-card">
      <div>
        <div class="tier-price"><span class="amount">Custom</span><span class="per">usage-based, scoped to your needs</span></div>
        <p class="lead">Built for DAF sponsors, community foundations, and the grant management and giving platforms that serve them.</p>
        <div class="cta-row"><button type="button" class="btn btn-primary" onclick="openModal()">Talk to Sales %(arrow)s</button><a class="link" href="https://docs.givalgo.ai/">Read the API docs</a></div>
        <p class="hint">API provisioned in less than 24 hours</p>
      </div>
      <ul>%(api_li)s</ul>
    </div>
  </div>
</section>
</main>
''' % dict(arrow=I['arrow'],
  free=tier("FREE","$0","","For occasional lookups.",["10 searches a day","3 plain-English Asks a day","5 judged Ask answers a month","Organization profile snapshot","Current-year financials","IRS status indicator"],"Get started","https://discover.givalgo.ai/?signup=1",False,""),
  pro=tier("PRO","$20","/ mo","For grantmakers and researchers.",["Unlimited searches","Unlimited plain-English Asks","50 judged Ask answers a month (up to 10 a day)","5-year financial explorer and peer benchmarking","Full grants table","Unlimited Verify Now","Givalgo Radar: daily monitoring of 3 organizations","Radar Bulk Verify (lists up to 100 EINs)","AI due-diligence briefs (5 a month) and AI summaries"],"Start Pro","https://discover.givalgo.ai/?signup=1",True,"Billed annually · 14-day free trial, no card",popular=True,price_id="proPrice",note_id="proNote"),
  adv=tier("ADVANCED","Custom","","For compliance and diligence teams.",["Everything in Pro","200 judged Ask answers a month, no daily cap","Organization accounts: multi-seat, shared workspace","AI due-diligence briefs at the volume you need","Givalgo Radar: daily monitoring of 25 organizations (more on request)","Radar Bulk Verify (lists up to 1,000 EINs)","Unlimited data export","Downloadable Verify reports","Priority support"],"Book a demo","#",False,""),
  api_li=li(["Verify API: IRS status, Pub 78, auto-revocation, state registries, OFAC on the org and its leaders","Data API: search, prospecting, and organization profiles from every 990","Data Pro API: 450+ extracted and computed fields on any single organization","Research API: a complete, sourced due-diligence brief for any EIN in one call","FaithVerify API: denomination and religious-organization verification","Custom configurations and volume, with dedicated support and founder access"]))
PRICING=PRICING.replace('<a class="btn btn-outline" href="#">Book a demo</a>','<a class="btn btn-outline" href="#" onclick="openModal(); return false;">Book a demo</a>')

SITE_JS='''
  /* Hero search: Search vs Ask hands off to the matching Discover route. */
  (function () {
    var form = document.getElementById('heroSearch'); if (!form) return;
    var input = document.getElementById('q'), hint = document.getElementById('searchHint');
    var modes = {
      search: { action: 'https://discover.givalgo.ai/search', ph: 'EIN, org name, keywords, or cause and location', hint: 'No account needed. 2 free searches, then sign up free. Opens in Discover.' },
      ask:    { action: 'https://discover.givalgo.ai/ask',    ph: 'Ask in plain English: food banks in Chicago that got over $1M in grants', hint: 'Three free Asks a day, no account needed. Opens Discover, where a free account or Pro trial adds more.' }
    };
    form.querySelectorAll('.tab').forEach(function (tab) {
      tab.addEventListener('click', function () {
        var m = modes[tab.getAttribute('data-mode')];
        form.querySelectorAll('.tab').forEach(function (t) { t.classList.toggle('on', t === tab); t.setAttribute('aria-selected', t === tab ? 'true' : 'false'); });
        form.action = m.action; input.placeholder = m.ph; hint.textContent = m.hint; input.focus();
      });
    });
    form.addEventListener('submit', function () {
      if (window.GA_ENABLED && typeof gtag === 'function') {
        gtag('event', 'to_discover', { link_url: form.action, link_text: 'hero search: ' + (input.value || '').trim().slice(0, 80) });
      }
    });
  })();

  /* Pricing: Monthly / Annual toggle for Discover Pro. */
  (function () {
    var tabs = document.querySelectorAll('.billing .tab'); if (!tabs.length) return;
    var price = document.getElementById('proPrice'), note = document.getElementById('proNote');
    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        var annual = tab.getAttribute('data-billing') === 'annual';
        tabs.forEach(function (t) { t.classList.toggle('on', t === tab); t.setAttribute('aria-selected', t === tab ? 'true' : 'false'); });
        price.textContent = annual ? '$20' : '$25';
        note.textContent = annual ? 'Billed annually · 14-day free trial, no card' : 'Billed monthly · 14-day free trial, no card';
      });
    });
  })();

  /* Products menu: hover opens on desktop (CSS); click toggles for touch and keyboard. */
  function closeMenus(except) {
    document.querySelectorAll('.menu').forEach(function (m) { if (m !== except) { m.classList.remove('open'); m.querySelector('.menu-btn').setAttribute('aria-expanded', 'false'); } });
  }
  function toggleMenu(e, btn) {
    var m = (btn || e.target).closest('.menu'); closeMenus(m);
    var open = m.classList.toggle('open'); m.querySelector('.menu-btn').setAttribute('aria-expanded', open ? 'true' : 'false');
    if (e) e.stopPropagation();
  }
  (function () {
    if (!document.querySelector('.menu')) return;
    document.addEventListener('click', function (e) { if (!e.target.closest('.menu')) closeMenus(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenus(); });
    document.querySelectorAll('.menu-panel a').forEach(function (a) { a.addEventListener('click', function () { closeMenus(); }); });
  })();

  /* Nav: navy over the hero, light once the hero has scrolled out. */
  (function () {
    var nav = document.getElementById('siteNav'), hero = document.querySelector('.hero, .uc-hero, .ins-hero'); if (!nav || !hero) return;
    if (!('IntersectionObserver' in window)) return;
    new IntersectionObserver(function (entries) {
      nav.classList.toggle('light', !entries[0].isIntersecting);
    }, { rootMargin: '-72px 0px 0px 0px', threshold: 0 }).observe(hero);
  })();

  /* Insights article: copy the page link. */
  function copyLink(btn) {
    var done = function () { btn.textContent = 'Link copied'; setTimeout(function () { btn.textContent = 'Copy link'; }, 2000); };
    if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(done, function () {}); else done();
  }

  /* Close the demo modal on Escape or on a backdrop click. */
  (function () {
    var overlay = document.getElementById('demoModal'); if (!overlay) return;
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && overlay.classList.contains('open')) closeModal(); });
    overlay.addEventListener('click', function (e) { if (e.target === overlay) closeModal(); });
  })();
'''

def scripts(with_privacy):
    js=SCRIPTS
    if not with_privacy:
        # pricing page has no privacy block: keep modal + mobile nav only
        js=js[:js.index('  function showPrivacy')]
    return '<script>\n'+js.rstrip('\n')+'\n'+SITE_JS+'</script>\n'

import hashlib
index=(head('Givalgo | Research, Verify and Monitor Grantees',
            'Research 1.9M nonprofits, verify IRS eligibility and sanctions in one call, and monitor grantees after the grant is paid. Built for grantmakers. Free to start.',
            'https://givalgo.ai/')
       +'<body>\n\n'+MODAL+'\n<!-- ══ MAIN SITE ══ -->\n<div id="main-site">\n'+nav()+LANDING+footer()+'</div><!-- end #main-site -->\n\n<!-- ══ PRIVACY POLICY PAGE ══ -->\n'+PRIVACY+'\n'+scripts(True)+'</body>\n</html>\n')
index=index.replace('@@LOGO@@',LOGO)
open(os.path.join(R,'index.html'),'w').write(index)
os.makedirs(os.path.join(R,'pricing'),exist_ok=True)
pricing=(head('Pricing | Givalgo','Givalgo Discover is free to start, with Pro at $20 a month billed annually. Verify, Data, and FaithVerify APIs are priced for your volume.','https://givalgo.ai/pricing/')
         +'<body>\n\n'+MODAL+'\n<div id="main-site">\n'+nav(True)+PRICING+footer(True)+'</div>\n'+scripts(False)+'</body>\n</html>\n')
pricing=pricing.replace('@@LOGO@@',LOGO)
open(os.path.join(R,'pricing','index.html'),'w').write(pricing)
print('index.html',len(index),'pricing/index.html',len(pricing),'site.css',os.path.getsize(os.path.join(R,'assets','site.css')))

# ---------------- Use-case pages ----------------
def uc_verify_card():
    rows=[("IRS status","Active"),("Pub 78","Listed"),("Auto-revocation","Not revoked"),("CA AG registry","Clear"),("OFAC · organization","Clear"),("OFAC · leadership","Clear · officers screened")]
    chk=''.join('<div class="chk"><b>%s</b><span>%s%s</span></div>'%(k,I['check'],v) for k,v in rows)
    return ('<div class="verify-card dark"><div class="code-head"><span>VERIFY · EIN 12-3456789</span><span>&lt;100 MS</span></div>'
            '<div class="verify-body"><div class="org">Riverbend Family Pantry <span>· Brooklyn, NY</span></div>'+chk+
            '<div class="chk all">'+I['verify']+'Eligible · Report saved to the grant file</div></div></div>')
def uc_code_card():
    return ('<div class="code"><div class="code-head"><span>API.GIVALGO.AI · V1</span><span>&lt;100 MS</span></div><div class="code-body">'
            '<div class="c-muted">// Verify any nonprofit in one call</div><div><span class="c-teal">GET</span> /v1/verify?ein=12-3456789</div><div class="c-dim">x-api-key: gvlg_live_••••••••</div>'
            '<div class="code-resp"><div><span>name</span><b>"Riverbend Family Pantry"</b></div><div><span>status</span><b class="c-teal">ELIGIBLE</b></div><div><span>pub78_listed</span><b class="c-teal">true</b></div><div><span>revoked</span><b class="c-teal">false</b></div><div><span>ofac_org_screen</span><b class="c-teal">CLEAR</b></div><div><span>ofac_leadership</span><b class="c-teal">CLEAR</b></div></div></div></div>')
def uc_gif():
    return '<img class="product-gif" src="/assets/discover-flow.gif" srcset="/assets/discover-flow.gif 1x, /assets/discover-flow@2x.gif 2x" width="560" height="520" loading="lazy" alt="Givalgo Discover: search, profile, verification, report, and monitoring" />'
DEMO_CTA='<button type="button" class="btn btn-primary" onclick="openModal()">Book a demo %s</button>' % I['arrow']
SALES_CTA=DEMO_CTA
UC_TPL='''<main id="main">
<section class="uc-hero dark" id="top">
  <div class="container">
    <div class="col-text"><div class="eyebrow">%(eyebrow)s</div><h1>%(h1)s</h1><p class="lead">%(sub)s</p><div class="cta-row">%(cta)s</div></div>
    <div class="uc-visual">%(visual)s</div>
  </div>
</section>
<section class="sec" id="how">
  <div class="container">
    <div class="eyebrow">HOW IT WORKS</div>
    <h2>How Givalgo works for %(audience)s.</h2>
    <div class="how">%(steps)s</div>
    <div class="cta-row how-cta">%(cta)s</div>
  </div>
</section>
<section class="sec sec-alt" id="features">
  <div class="container">
    <div class="eyebrow">WHAT YOU USE</div>
    <h2>%(feat_title)s</h2>
    <p class="lead lead-narrow">%(feat_sub)s</p>
    <div class="uc-grid">%(tiles)s</div>
  </div>
</section>
<section class="sec close" id="get-started">
  <div class="container">
    <h2>%(close_h2)s</h2>
    <div class="cta-row center">%(close_cta)s</div>
    <p class="hint">%(close_note)s</p>
  </div>
</section>
</main>
'''
def uc_page(eyebrow, h1, sub, cta, visual, audience, trust, steps, feat_title, feat_sub, tiles, close_h2, close_cta, close_note):
    step_html=''.join('<div class="how-step"><span class="how-n">%d</span><div class="how-body"><h3>%s</h3><p>%s</p></div></div>'%(i,t,d) for i,(t,d) in enumerate(steps,1))
    tile_html=''.join('<div class="uc-tile"><span class="feature-icon">%s</span><h3>%s</h3><p>%s</p></div>'%(I[ic],n,d) for ic,n,d in tiles)
    return UC_TPL % dict(eyebrow=eyebrow,h1=h1,sub=sub,cta=cta,visual=visual,trust=trust,audience=audience,steps=step_html,feat_title=feat_title,feat_sub=feat_sub,tiles=tile_html,close_h2=close_h2,close_cta=close_cta,close_note=close_note)
def two_btn(a,b): return '<button type="button" class="btn btn-primary" onclick="openModal()">Book a demo</button>'
USECASES={
 'for/daf-sponsors': dict(title='For DAF Sponsors and Community Foundations | Givalgo',
   desc='Verify every grant recommendation before it moves: IRS eligibility, sanctions, state registries, and church verification in one call, with monitoring after the grant is paid.',
   page=uc_page("FOR DAF SPONSORS &amp; COMMUNITY FOUNDATIONS","Every grant recommendation, verified before it moves.",
     "Run IRS eligibility, sanctions, state registry, and church checks the moment a donor recommends a grant, then keep watching after it is paid. Built for the compliance and grants teams behind donor-advised funds.",
     SALES_CTA, uc_verify_card(), "DAF sponsors and community foundations", "Designed for DAF sponsors, community foundations, and the platforms that serve them",
     [('Verify at recommendation','One call checks active status, Pub 78, auto-revocation, state registries, and OFAC on the organization and its officers. Flagged grants go to review.'),
      ('Route churches via FaithVerify','Churches rarely file a 990. FaithVerify confirms affiliation against denominational registers and IRS group exemptions, so church grants clear fast.'),
      ('Re-screen your portfolio','Bulk Verify checks up to 20K EINs in one request, and the Report API drops a shareable verification record into the grant file for auditors.'),
      ('Monitor after payment','Watch tracks every grantee across IRS filings, sanctions lists, and adverse media, and alerts your team the moment something changes.')],
     "Compliance that runs itself.","The pieces most DAF sponsors and community foundations turn on, in the order they usually turn them on.",
     [("verify","Verify API","Six-step eligibility and sanctions check on any EIN, under 100 ms."),("verify","FaithVerify API","Verification for religious organizations that never file a 990."),("research","Bulk Verify","Screen an entire grantee list, up to 20K EINs, in one request."),("research","Report API","A shareable verification record for every approved grant."),("monitor","Givalgo Watch","Ongoing monitoring across IRS, sanctions, and adverse media."),("research","Discover for advisors","Research and profiles for donor-relations and philanthropic advisors.")],
     "See it on your own grant queue.", two_btn("Book a demo","Talk to Sales"), "30-minute call with a co-founder · No commitment")),
 'for/platforms': dict(title='For Grant Management and Giving Platforms | Givalgo',
   desc='Nonprofit verification, organization data, and on-demand diligence briefs built into your product with one API integration.',
   page=uc_page("FOR GRANT MANAGEMENT &amp; GIVING PLATFORMS","Nonprofit verification and data, built into your product.",
     "One API integration for eligibility checks, organization profiles, and on-demand diligence briefs. Refreshed nightly from IRS and sanctions sources, provisioned in less than 24 hours.",
     SALES_CTA, uc_code_card(), "grant management and giving platforms", "Built for grant management software, workplace and payroll giving, and donation rails",
     [('Verify at onboarding and payout','Gate nonprofit sign-ups, matching, and disbursements on a live eligibility and sanctions check that covers every officer and director.'),
      ('Enrich your UI with org data','Search and profiles from the Data API power lookups, autocomplete, and grantee pages. Data Pro adds 450+ fields per organization when you need depth.'),
      ('Generate briefs on demand','The Research API returns a sourced diligence brief, as JSON and PDF, for any organization inside your workflow, so reviewers never have to leave your product.'),
      ('Stay current','Nightly refresh from IRS and sanctions sources, webhooks for status changes, and bulk endpoints for backfills.')],
     "Everything behind Discover, as APIs.","Pick the endpoints you need. Usage-based pricing, scoped to your volume.",
     [("verify","Verify API","Eligibility, revocation, state registries, and OFAC in one call."),("research","Data API","Search, prospecting, and profiles from every 990, 990-EZ, and 990-PF."),("research","Data Pro API","450+ extracted and computed fields on any single organization."),("monitor","Research API","A complete due-diligence brief on demand, every section sourced."),("verify","FaithVerify API","Verification for churches and religious organizations."),("monitor","Webhooks &amp; bulk","Status-change events and batch endpoints up to 20K EINs.")],
     "Get a trial API key today.", two_btn("Talk to Sales","Book a demo"), "30-minute call with a co-founder · API provisioned in less than 24 hours")),
 'for/foundations': dict(title='For Private and Corporate Foundations | Givalgo',
   desc='Research, verification, and monitoring for 1.9M nonprofits in one workspace, with AI diligence briefs that turn a shortlist into a board-ready memo.',
   page=uc_page("FOR PRIVATE &amp; CORPORATE FOUNDATIONS","From prospect list to board-ready diligence, in one workspace.",
     "Discover gives program staff research, verification, and monitoring for 1.9M nonprofits, and AI briefs that turn a shortlist into a consistent diligence memo.",
     DEMO_CTA, uc_gif(), "private and corporate foundations", "Used by program officers, grants managers, and corporate giving teams",
     [('Prospect with Search and Ask','Find organizations by cause, geography, size, financials, and who funds whom, or describe what you want in plain English. Export the shortlist.'),
      ('Vet in one view',"Five-year financials, peer benchmarks, governance flags, and Verify Now sit together on the organization's profile, so vetting takes one screen."),
      ('Board-ready briefs in minutes','Diligence Briefs write the memo with every claim sourced to filings and the open web, in the same format for every grantee you review.'),
      ('Keep the portfolio monitored',"Watch alerts you when a grantee's IRS status, sanctions exposure, or news coverage changes, so renewals always start from current facts.")],
     "Your workflow, your choice.","Run the whole process in Discover, or keep your own grants system and feed it the same checks, profiles, and briefs through the APIs.",
     [("research","Search &amp; Ask","1.9M nonprofits and 151K funders, filters or plain English."),("research","Organization profiles","Financials, leadership, programs, grants, and governance from every 990."),("monitor","Diligence Briefs","AI-written memos with every section sourced, 5 a month on Pro and more on Advanced."),("research","Peer benchmarking","Compare any organization against its sector and size peers."),("monitor","Givalgo Watch","Portfolio monitoring across IRS, sanctions, and adverse media."),("verify","Research &amp; Data Pro APIs","Feed briefs and 450+ fields straight into your grants system.")],
     "Start with a conversation.", two_btn("Book a demo","Talk to Sales"), "30-minute call with a co-founder · No commitment")),
}
for path, uc in USECASES.items():
    os.makedirs(os.path.join(R, path), exist_ok=True)
    html=(head(uc['title'], uc['desc'], 'https://givalgo.ai/'+path+'/')
          +'<body>\n\n'+MODAL+'\n<div id="main-site">\n'+nav(current='/'+path+'/')+uc['page']+footer(True)+'</div>\n'+scripts(False)+'</body>\n</html>\n')
    html=html.replace('@@LOGO@@',LOGO)
    open(os.path.join(R, path, 'index.html'),'w').write(html)
    print(path, len(html))

# ---------------- /for/cpas/ (linked from the tax-preparer outreach emails) ----------------
CPA_CSS="""  <style>
  .lh { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 14px 18px; font-size: 14px; background: var(--c-panel-2); }
  .lh span { font-size: 12px; color: var(--c-muted); }
  .lr { padding: 14px 18px; border-top: 1px solid var(--c-border); display: grid; gap: 5px; }
  .lr-t { display: flex; justify-content: space-between; gap: 4px 12px; flex-wrap: wrap; font-size: 15px; }
  .lr-t span, .lr-c { font-size: 13px; color: var(--c-muted); }
  .lr-w { font-size: 14px; font-weight: 600; color: var(--c-teal); }
  .sig-n { font-size: 34px; font-weight: 800; letter-spacing: -0.02em; line-height: 1.1; color: var(--c-teal); }
  .src { margin-top: 18px; }
  #sample .lead { max-width: 620px; }
  #sample .hint { font-size: 15px; color: var(--c-muted); }
  </style>
"""
CPA_ROWS=[('Community health center','Ohio · $6.2M revenue','No paid preparer on its latest 990','CFO'),
 ('Youth services nonprofit','Ohio · $2.8M revenue','Changed preparer firms last filing','Executive director'),
 ('Affordable housing group','Ohio · $4.1M revenue','First federal single audit','Finance director'),
 ('Family foundation','Ohio · new this year','Recently recognized by the IRS','Trustee')]
CPA_SIGNALS=[('6,200','No paid preparer','Charities with $1M+ revenue whose latest 990 lists no paid preparer.'),
 ('13,900','Changed preparers','Nonprofits with $1M+ revenue whose latest return was prepared by a different firm than the year before.'),
 ('13,500','Outgrew the 990-EZ','Organizations that moved from the 990-EZ to a full Form 990.'),
 ('2,800+','First single audit','Nonprofits that had their first federal single audit in 2024.'),
 ('6,200','New private foundations','Recognized by the IRS in the past 12 months, with a 990-PF due every year.'),
 ('Yours','Your own criteria','State, revenue, sector, or anything else that describes your best clients.')]
CPA_STEPS=[('Tell us who you want','Size, state, sector, or other parameters. "$1–5M social service nonprofits in Ohio" is enough to start.'),
 ('Talk for 15 minutes','A quick call with a co-founder to pin down the details and what makes a good client for your firm.'),
 ('Get your list in 48 hours','Nonprofits that fit, why each one is a good prospect, and a named decision-maker to contact.')]
CPA_MAIN=('<main id="main">\n<section class="uc-hero dark" id="top">\n  <div class="container">\n'
 '    <div class="col-text"><div class="eyebrow">FOR CPAS &amp; TAX PREPARERS</div><h1>Find your next nonprofit clients.</h1>'
 '<p class="lead">Tell us the kind of nonprofit you want to work with. We send you a researched list, with why each one is a good prospect and who to contact.</p>'
 '<div class="cta-row"><a class="btn btn-primary" href="#sample">Get 10 sample nonprofits</a><button type="button" class="btn btn-outline" onclick="openModal()">Book a call</button></div><p class="hint">No call needed for the sample</p></div>\n'
 '    <div class="uc-visual"><div class="verify-card"><div class="lh"><b>Your prospect list</b><span>Illustrative example</span></div>'
 + ''.join('<div class="lr"><div class="lr-t"><b>%s</b><span>%s</span></div><div class="lr-w">%s</div><div class="lr-c">Contact: %s, by name</div></div>'%r for r in CPA_ROWS)
 + '</div></div>\n  </div>\n</section>\n<section class="sec" id="features">\n  <div class="container">\n    <div class="eyebrow">WHO WE CAN FIND</div>\n    <h2>Nonprofits with a reason to talk to you.</h2>\n'
 '    <p class="lead lead-narrow">We track US nonprofits and foundations through IRS filings, federal audit records, and their own websites.</p>\n    <div class="uc-grid">'
 + ''.join('<div class="uc-tile"><div class="sig-n">%s</div><h3>%s</h3><p>%s</p></div>'%t for t in CPA_SIGNALS)
 + '</div>\n    <p class="hint src">National counts, December 2026. Return-based counts use tax year 2023 filings. Preparer changes include some firm mergers.</p>\n  </div>\n</section>\n'
 '<section class="sec sec-alt" id="how">\n  <div class="container">\n    <div class="eyebrow">HOW IT WORKS</div>\n    <h2>From a short call to a list in 48 hours.</h2>\n    <div class="how">'
 + ''.join('<div class="how-step"><span class="how-n">%d</span><div class="how-body"><h3>%s</h3><p>%s</p></div></div>'%(i,t,d) for i,(t,d) in enumerate(CPA_STEPS,1))
 + '</div>\n  </div>\n</section>\n<section class="sec close" id="sample">\n  <div class="container">\n    <h2>Get 10 sample nonprofits.</h2>\n'
 '    <p class="lead">Reply to our email with the kind of client you want, for example "$1–5M social service nonprofits in Ohio". We\'ll send you 10 matches.</p>\n'
 '    <div class="cta-row center"><button type="button" class="btn btn-primary" onclick="openModal()">Book a call</button></div>\n'
 '    <p class="hint">Don\'t have an email from us? Book a call and we\'ll bring a sample list.</p>\n  </div>\n</section>\n</main>\n')
def _swap(s, a, b):
    assert a in s, a
    return s.replace(a, b)
CPA_MODAL=_swap(MODAL,'Book a Demo','Book a call')
CPA_MODAL=_swap(CPA_MODAL,"Schedule a 30-minute call with one of our co-founders. We'll walk you through the platform and discuss your use case.","Tell one of our co-founders which nonprofits you want as clients. We'll send your list within 48 hours of the call.")
CPA_MODAL=_swap(CPA_MODAL,"30 minutes · No commitment · We'll send a calendar invite","Plan on 15 minutes. The calendar holds 30 in case you have questions.")
html=(head('For CPAs and Tax Preparers | Givalgo','Tell us the kind of nonprofit clients you want. Get a researched list within 48 hours of a short call, with why each one is a good prospect and who to contact.','https://givalgo.ai/for/cpas/',CPA_CSS)
      +'<body>\n\n'+CPA_MODAL+'\n<div id="main-site">\n'+_swap(nav(current='/for/cpas/')+CPA_MAIN+footer(True),'Book a demo','Book a call')+'</div>\n'+scripts(False)+'</body>\n</html>\n').replace('@@LOGO@@',LOGO)
os.makedirs(os.path.join(R,'for/cpas'), exist_ok=True)
open(os.path.join(R,'for/cpas','index.html'),'w').write(html)
print('for/cpas', len(html))

# ---------------- /for/nonprofits/ (linked from the nonprofit funder-report outreach emails) ----------------
NP_ENDPOINT='https://script.google.com/macros/s/AKfycbxujK32XVr0PKyQXhzp_yNTNLtsdsrpaQcyG9N0swhppK17w3oyouaUwNkcLilbGDa0-Q/exec'  # the Apps Script web app URL (ends in /exec); setup: build/nonprofits/README.md
NP_CSS=CPA_CSS.replace('  </style>','''  .rp-k { font-size: 11px; font-weight: 700; letter-spacing: 0.1em; color: var(--c-faint); margin-top: 4px; }
  .rp-n { color: var(--c-teal); font-weight: 800; margin-right: 8px; }
  .rp ul { margin: 0; padding-left: 18px; display: grid; gap: 4px; font-size: 13.5px; line-height: 1.5; }
  .rp ul span, .rp-w { color: var(--c-muted); }
  .rp-ok { justify-self: start; font-size: 13px; font-weight: 600; color: var(--c-teal); background: rgba(0,180,179,0.14); border-radius: 6px; padding: 4px 10px; }
  .rp-w { font-size: 13.5px; line-height: 1.5; }
  .rp-more { font-size: 13px; color: var(--c-muted); background: var(--c-panel-2); }
  #discover h2 + .lead { margin-top: 14px; }
  .cmp { margin-top: 28px; border: 1px solid var(--c-border); border-radius: 14px; overflow: hidden; background: var(--c-panel); box-shadow: 0 1px 2px rgba(12,24,48,0.04), 0 8px 24px rgba(12,24,48,0.06); }
  .cmp-r { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr) minmax(0, 1fr); border-top: 1px solid var(--c-border); }
  .cmp-r:first-child { border-top: 0; background: var(--c-panel-2); font-weight: 700; }
  .cmp-r > div { padding: 14px 18px; font-size: 15px; line-height: 1.45; }
  .cmp-r > div + div { border-left: 1px solid var(--c-border); color: var(--c-muted); }
  .cmp-r:first-child > div { color: var(--c-text); }
  .cmp-r:first-child span { display: block; font-size: 12.5px; font-weight: 500; color: var(--c-muted); }
  .cmp-y { color: var(--c-teal) !important; font-weight: 700; }
  .cmp-n { color: var(--c-faint) !important; }
  .cmp-r:last-child { background: var(--c-panel-2); }
  .cmp-r:last-child > div { color: var(--c-text); font-weight: 600; }
  #discover .cta-row { margin-top: 28px; }
  #sample { text-align: left; }
  #sample .container { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 0.95fr); gap: 56px; align-items: center; }
  .np-copy { display: grid; gap: 20px; }
  .np-card { border-radius: 14px; border: 1px solid var(--c-border); background: var(--c-panel); padding: 28px; box-shadow: 0 24px 60px rgba(0,0,0,0.4); }
  .np-form { display: grid; gap: 16px; }
  .np-form label { display: grid; gap: 6px; font-size: 14px; font-weight: 600; color: var(--c-text); }
  .np-form input { font: inherit; font-size: 16px; font-weight: 400; padding: 12px 14px; border-radius: 10px; border: 1px solid var(--c-border); background: var(--c-bg); color: var(--c-text); width: 100%; box-sizing: border-box; }
  .np-form input:focus { outline: 2px solid var(--c-accent); outline-offset: 1px; }
  .np-form input[aria-invalid="true"] { border-color: #FF8A80; }
  .np-form .btn { justify-content: center; margin-top: 4px; }
  .np-form .btn[disabled] { opacity: 0.6; cursor: default; }
  .np-hp { position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }
  .np-err { display: none; font-size: 14px; color: #FFB4AB; }
  .np-err.show { display: block; }
  .np-done h3 { font-size: 20px; margin-bottom: 6px; }
  .np-done p { color: var(--c-muted); }
  @media (max-width: 900px) { #sample .container { grid-template-columns: minmax(0, 1fr); gap: 28px; } .np-card { padding: 20px; } }
  #discover .hint { margin-top: 12px; }
  @media (max-width: 700px) { .cmp-r { grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr) minmax(0, 1fr); } .cmp-r > div { padding: 12px 10px; font-size: 13.5px; } }
  .dp { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 20px; margin-top: 32px; }
  .dp-c { border: 1px solid var(--c-border); border-radius: 14px; background: var(--c-panel); overflow: hidden; display: grid; grid-template-rows: auto 1fr; box-shadow: 0 1px 2px rgba(12,24,48,.04), 0 8px 24px rgba(12,24,48,.06); }
  .dp-t { padding: 22px 22px 18px; } .dp-t h3 { font-size: 19px; } .dp-t p { margin-top: 6px; font-size: 15px; color: var(--c-muted); }
  .dp-v { background: #F4F7FA; border-top: 1px solid var(--c-border); padding: 18px 22px 20px; display: grid; gap: 10px; align-content: start; }
  .f { background: #fff; border: 1px solid var(--c-border); border-radius: 10px; padding: 11px 13px; display: grid; gap: 7px; font-size: 13.5px; }
  .f-h { display: flex; justify-content: space-between; gap: 10px; font-weight: 700; } .f-h span { font-weight: 500; color: var(--c-muted); text-align: right; }
  .fb { height: 7px; border-radius: 4px; background: #E2E8EF; overflow: hidden; } .fb i { display: block; height: 100%; border-radius: 4px; background: #00848B; }
  .f small { font-size: 12.5px; color: var(--c-muted); }
  .call { display: grid; grid-template-columns: 54px minmax(0,1fr) auto; gap: 12px; align-items: center; }
  .cal { border-radius: 8px; border: 1px solid var(--c-border); text-align: center; overflow: hidden; line-height: 1.15; } .cal b { display: block; font-size: 19px; padding: 3px 0 5px; } .cal u { display: block; text-decoration: none; background: #00848B; color: #fff; font-size: 10.5px; font-weight: 700; letter-spacing: .08em; padding: 3px 0; }
  .call strong { display: block; font-size: 14px; } .chip { font-size: 12px; font-weight: 600; color: #006570; background: #E0F4F3; border-radius: 6px; padding: 4px 8px; white-space: nowrap; } .chip.g { color: #4A5A70; background: #E9EEF3; }
  .path { display: grid; grid-template-columns: minmax(0,1fr) 26px minmax(0,1fr) 26px minmax(0,1fr); align-items: start; text-align: center; padding: 8px 0 2px; }
  .pn { display: grid; justify-items: center; gap: 7px; font-size: 13px; line-height: 1.3; } .pn i { width: 46px; height: 46px; border-radius: 50%; display: grid; place-items: center; background: #DDF1F0; color: #00646A; } .pn.y i { background: #00848B; color: #fff; } .pn span { color: var(--c-muted); display: block; font-size: 12.5px; }
  .ln { height: 2px; background: #5FB3B3; margin: 22px -14px 0; }
  .gt { display: grid; grid-template-columns: 112px repeat(4, minmax(0,1fr)); font-size: 12.5px; row-gap: 9px; align-items: center; } .gt b { font-weight: 600; font-size: 13px; } .gt .m { color: var(--c-muted); text-align: center; }
  .gb { height: 26px; border-radius: 6px; background: #CFE9E8; color: #00484F; font-weight: 600; font-size: 12px; display: flex; align-items: center; padding: 0 9px; white-space: nowrap; overflow: hidden; } .gb.d { background: #00848B; color: #fff; } .gb.w { background: #1D6B3F; color: #fff; }
  .ill { font-size: 12.5px; color: var(--c-faint); margin-top: 12px; }
  #discover h2.pl { margin-top: 64px; font-size: 34px; }
  .cmp.c3 .cmp-r { grid-template-columns: minmax(0,1.3fr) repeat(2, minmax(0,1fr)); }
  .cmp.c3 em { display: block; font-style: normal; font-size: 30px; font-weight: 800; letter-spacing: -.02em; margin: 6px 0 4px; }
  .cmp.c3 .cmp-r:first-child > div { font-size: 16px; padding-top: 20px; padding-bottom: 18px; } .cmp.c3 .cmp-r:first-child span { font-size: 14px; }
  .cmp-b .btn { justify-content: center; width: 100%; border-color: rgba(12,24,48,.25); } .cmp-b span { display: block; margin-top: 8px; font-size: 13px; font-weight: 500; text-align: center; color: var(--c-muted); }
  .cmp.c3 .cmp-b > div { padding-top: 18px; padding-bottom: 18px; }
  .cmp.c3 .pro { background: rgba(0,180,179,.07); }
  @media (max-width: 900px) { .dp { grid-template-columns: minmax(0,1fr); } }
  @media (max-width: 700px) { .dp-t, .dp-v { padding-left: 16px; padding-right: 16px; } .call { grid-template-columns: 50px minmax(0,1fr); } .call .chip { grid-column: 2; justify-self: start; } .gt { grid-template-columns: 84px repeat(4, minmax(0,1fr)); } .gb { font-size: 11px; padding: 0 4px; }
    .cmp.c3 .cmp-r { grid-template-columns: repeat(2, minmax(0,1fr)); } .cmp.c3 .cmp-r > div:first-child { grid-column: 1 / -1; font-weight: 600; padding-bottom: 2px; } .cmp.c3 .cmp-r > div + div { border-left: 0; padding-top: 4px; } .cmp.c3 .cmp-r:first-child > div:first-child, .cmp.c3 .cmp-b > div:first-child { display: none; } .cmp.c3 .cmp-r:first-child > div + div { padding-top: 14px; } .cmp.c3 .cmp-b > div + div { padding-top: 14px; } .cmp.c3 em { font-size: 24px; } .cmp.c3 .btn { padding: 0 10px; font-size: 15px; } }
  </style>''')
NP_DISCOVER='https://discover.givalgo.ai/nonprofits'
# The page body, as approved in the Discover session's draft. The three trial
# buttons go to Discover; the hero's second button scrolls to the Discover section.
# Each carries utm tags (utm_content says which button) so Discover can tell which sign-ups came from this page.
NP_MAIN='''<main id="main">
<section class="uc-hero dark" id="top">
  <div class="container">
    <div class="col-text"><div class="eyebrow">FOR NONPROFITS &amp; GRANTSEEKERS</div><h1>Find the foundations that fund work like yours.</h1><p class="lead">See the foundations most likely to fund you, ranked, with the grants that prove it. Get them as a PDF report we build for you, or work through them yourself in Discover Pro.</p><div class="cta-row"><a class="btn btn-primary" href="#sample">Get the report</a><a class="btn btn-outline" href="#discover">Try Discover Pro free for 7 days</a></div><p class="hint">The report is a one-time $39, and your first five foundations are free.</p></div>
    <div class="uc-visual"><div class="verify-card rp"><div class="lh"><b>Funder Match Report</b><span>Illustrative example</span></div><div class="lr"><div class="lr-t"><b><span class="rp-n">1</span>A family foundation</b><span>San Antonio, TX</span></div><div class="rp-k">WHY IT FITS</div><ul><li>Funded 18 organizations like yours, 14 within 50 miles</li><li>Typically $15K a grant to organizations your size</li><li>Gives 63% of its grant dollars in Texas</li></ul><div class="rp-ok">Its 2024 return says it accepts applications</div><div class="rp-k">ORGANIZATIONS LIKE YOURS IT FUNDED</div><ul><li>A family services nonprofit: $25,500 in 2024 <span>($115,500 in total, 2020 to 2024)</span></li><li>A youth nonprofit: $20,500 in 2024 <span>($130,500 in total)</span></li><li><span>and 16 more, each named</span></li></ul><div class="rp-k">A WAY IN</div><div class="rp-w">A foundation that already funds you also funds 38 of the organizations this one funds.</div></div><div class="lr rp-more">The same detail for every funder in your top 50, ranked.</div></div></div>
  </div>
</section>
<section class="sec" id="features">
  <div class="container">
    <div class="eyebrow">WHAT'S IN THE REPORT</div>
    <h2>The evidence on every funder, not a list of names.</h2>
    <p class="lead lead-narrow">A list of names leaves the research to you. The report does it for you. Each foundation comes with the grants it made to organizations like yours, so you can judge the fit yourself.</p>
    <div class="uc-grid"><div class="uc-tile"><h3>Why each funder fits</h3><p>How many organizations like yours it has funded, how many of them are within 50 miles, and over which years.</p></div><div class="uc-tile"><h3>What to ask for</h3><p>Its typical grant to organizations your size, and what share of your budget that would be.</p></div><div class="uc-tile"><h3>Where it gives</h3><p>The share of its grant dollars that stays in your state, from the addresses of the organizations it funds.</p></div><div class="uc-tile"><h3>Whether it is open to you</h3><p>What its latest tax return says about taking applications, and whether it funded any organization for the first time last year.</p></div><div class="uc-tile"><h3>The grants behind it</h3><p>Every organization like yours it funded, by name, with the amount, the year and the total over time.</p></div><div class="uc-tile"><h3>A way in</h3><p>A foundation that already funds you and funds the same organizations as this one. That is an introduction you can ask for.</p></div></div>
  </div>
</section>
<section class="sec sec-alt" id="discover">
  <div class="container">
    <div class="eyebrow">DISCOVER PRO</div>
    <h2>Or work your funders yourself.</h2>
    <p class="lead lead-narrow">Discover is the app our report comes from. It starts with the same ranked foundations, then helps you find the deadlines, the introductions and the next step.</p>
    <div class="dp"><div class="dp-c"><div class="dp-t"><h3>Your funders, ranked</h3><p>Type your organization's name. Discover finds nonprofits like yours and ranks the foundations that fund them, with a typical grant for your size.</p></div><div class="dp-v"><div class="f"><div class="f-h"><div>1. A family foundation</div><span>San Antonio, TX</span></div><div class="fb"><i style="width:92%"></i></div><small>Funded 18 organizations like yours · typically $15K</small></div><div class="f"><div class="f-h"><div>2. A community health fund</div><span>Austin, TX</span></div><div class="fb"><i style="width:78%"></i></div><small>Funded 11 organizations like yours · typically $25K</small></div><div class="f"><div class="f-h"><div>3. A company foundation</div><span>Dallas, TX</span></div><div class="fb"><i style="width:66%"></i></div><small>Funded 9 organizations like yours · typically $10K</small></div></div></div><div class="dp-c"><div class="dp-t"><h3>Calls you can apply to now</h3><p>Deadlines from foundations' own websites and tax returns, matched to the funders on your list, with how to apply.</p></div><div class="dp-v"><div class="f call"><div class="cal"><u>FEB</u><b>12</b></div><div><strong>Youth programs grant</strong><small>A family foundation, $10K to $25K</small></div><span class="chip ">Open now</span></div><div class="f call"><div class="cal"><u>MAR</u><b>1</b></div><div><strong>Spring letter of inquiry</strong><small>A community health fund</small></div><span class="chip g">Opens Jan 15</span></div><div class="f call"><div class="cal"><u>MAY</u><b>15</b></div><div><strong>Community grants round</strong><small>A company foundation</small></div><span class="chip g">Usually in May</span></div></div></div><div class="dp-c"><div class="dp-t"><h3>Who you already know</h3><p>See each foundation's trustees and staff, and where your own board overlaps with theirs. Mark the people you know.</p></div><div class="dp-v"><div class="f"><div class="path"><div class="pn y"><i><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.2-4 4.200-6 8-6s6.800 2 8 6"/></svg></i><div><b>Your board chair</b></div></div><div class="ln"></div><div class="pn"><i><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10l9-6 9 6M5 10v9M10 10v9M14 10v9M19 10v9M3 20h18"/></svg></i><div><b>A youth nonprofit</b><span>both on its board</span></div></div><div class="ln"></div><div class="pn"><i><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.2-4 4.200-6 8-6s6.800 2 8 6"/></svg></i><div><b>A trustee</b><span>a family foundation</span></div></div></div></div><div class="f"><div class="f-h"><div>A way in</div><span>Ask for an introduction</span></div><small>You share a board with someone who helps decide its grants.</small></div></div></div><div class="dp-c"><div class="dp-t"><h3>A plan for each program</h3><p>Give each program its own funder list. Track every ask, put deadlines on your calendar, and get an email when a funder changes.</p></div><div class="dp-v"><div class="f"><div class="gt"><span></span><span class="m">Jan</span><span class="m">Feb</span><span class="m">Mar</span><span class="m">Apr</span><b>Family fdn.</b><span class="gb" style="grid-column:2/4">Planned</span><span class="gb d" style="grid-column:4/6">Applied, $15K</span><b>Health fund</b><span class="gb" style="grid-column:2/4">Letter of inquiry</span><span class="gb" style="grid-column:4/6;background:#E9EEF3;color:#4A5A70">Decision</span><b>Company fdn.</b><span class="gb w" style="grid-column:2/4">Awarded, $10K</span><span class="gb" style="grid-column:4/6;background:#E9EEF3;color:#4A5A70">Report due</span></div></div><div class="f"><div class="f-h"><div>New this week</div><span>1 alert</span></div><small>A community health fund opened its spring round.</small></div></div></div></div>
    <p class="ill">Illustrative examples.</p>
    <div class="cta-row"><a class="btn btn-primary" href="@@NP_DISCOVER@@?utm_source=givalgo.ai&amp;utm_medium=landing&amp;utm_campaign=for-nonprofits&amp;utm_content=features-cta">Start your 7-day free trial</a><span class="hint" style="margin-top:0;font-size:14px">No card needed. Then $25 a month, or $20 a month billed annually.</span></div>
    <h2 class="pl">Two ways to find your funders.</h2>
    <div class="cmp c3"><div class="cmp-r"><div></div><div>Funder Match Report<em>$39</em><span>One time. A PDF we email you.</span></div><div class="pro">Discover Pro<em>7 days free</em><span>Then $25 a month, or $20 a month billed annually.</span></div></div><div class="cmp-r"><div>Foundations ranked for you</div><div>Your top 50</div><div class="pro">Your top 50, plus up to 50 for each program</div></div><div class="cmp-r"><div>The evidence: grants, typical size, where it gives</div><div class="cmp-y">Yes</div><div class="cmp-y pro">Yes</div></div><div class="cmp-r"><div>A way in through a funder you already have</div><div class="cmp-y">Yes</div><div class="cmp-y pro">Yes</div></div><div class="cmp-r"><div>How to apply and deadlines</div><div>From its tax return</div><div class="pro">From its tax return and its website</div></div><div class="cmp-r"><div>Stays current</div><div>A snapshot from the day we build it</div><div class="cmp-y pro">Yes</div></div><div class="cmp-r"><div>Open calls, with dates and links</div><div class="cmp-n">No</div><div class="cmp-y pro">Yes</div></div><div class="cmp-r"><div>Who you know at each foundation</div><div class="cmp-n">No</div><div class="cmp-y pro">Yes</div></div><div class="cmp-r"><div>Funders side by side, with a PDF for your board</div><div class="cmp-n">No</div><div class="cmp-y pro">Yes</div></div><div class="cmp-r"><div>A funder list for each program, calendar and alerts</div><div class="cmp-n">No</div><div class="cmp-y pro">Yes</div></div><div class="cmp-r cmp-b"><div></div><div><a class="btn btn-outline" href="#sample">Get the report</a><span>First five foundations free</span></div><div class="pro"><a class="btn btn-primary" href="@@NP_DISCOVER@@?utm_source=givalgo.ai&amp;utm_medium=landing&amp;utm_campaign=for-nonprofits&amp;utm_content=compare-table">Start free trial</a><span>No card needed</span></div></div></div>
  </div>
</section>
<section class="sec close" id="sample">
  <div class="container">
    <div class="np-copy"><h2>Get your report.</h2>
    <p class="lead">Tell us where to send it. Within two business days we email your first five foundations, free and in full detail. If you want the rest of your top 50, the full report is $39.</p>
    <p class="hint">Got our email? You can also reply "yes" to it. Rather do it yourself? <a href="@@NP_DISCOVER@@?utm_source=givalgo.ai&amp;utm_medium=landing&amp;utm_campaign=for-nonprofits&amp;utm_content=form-hint">Start a Discover Pro trial</a>.</p></div>
    <div class="np-card">
    <form class="np-form" id="np-form" novalidate>
      <label>Your name<input type="text" name="full_name" autocomplete="name" required maxlength="120"></label>
      <label>Organization you want funders for<input type="text" name="organization" autocomplete="organization" required maxlength="160"></label>
      <label>Work email<input type="email" name="email" autocomplete="email" required maxlength="254"></label>
      <div class="np-hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <button type="submit" class="btn btn-primary">Send my first five</button>
      <p class="np-err" id="np-err" role="alert"></p>
    </form>
    <div class="np-done" id="np-done" hidden aria-live="polite"><h3 id="np-done-title">Thanks. Your first five foundations are on the way.</h3><p id="np-done-text"></p></div>
    </div>
  </div>
</section>
</main>
'''.replace('@@NP_DISCOVER@@',NP_DISCOVER)
NP_JS='''<script>
(function () {
  var ENDPOINT = "@@NP_ENDPOINT@@";
  var form = document.getElementById("np-form"), err = document.getElementById("np-err"), done = document.getElementById("np-done");
  if (!form) return;
  var EMAIL = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/;
  function val(n) { return form.elements[n].value.replace(/\\s+/g, " ").trim(); }
  function fail(msg) { err.textContent = msg; err.classList.add("show"); }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    err.classList.remove("show");
    var bad = ["full_name", "organization", "email"].filter(function (n) {
      var ok = n === "email" ? EMAIL.test(val(n)) : val(n).length >= 2;
      form.elements[n].setAttribute("aria-invalid", ok ? "false" : "true");
      return !ok;
    });
    if (bad.length) { form.elements[bad[0]].focus(); fail(bad[0] === "email" ? "Please enter a valid work email." : "Please fill in your name and your organization."); return; }
    if (!ENDPOINT) { fail("This form isn't connected yet. Please email nishant@givalgo.ai with your organization's name."); return; }
    var btn = form.querySelector("button"), label = btn.textContent;
    btn.disabled = true; btn.textContent = "Sending…";
    var ctrl = new AbortController(), timer = setTimeout(function () { ctrl.abort(); }, 20000);
    // A form-encoded body keeps this a "simple" CORS request, which is what
    // Apps Script web apps accept (they can't answer a preflight).
    fetch(ENDPOINT, { method: "POST", signal: ctrl.signal, body: new URLSearchParams({
      full_name: val("full_name"), organization: val("organization"), email: val("email"),
      website: form.elements.website.value, source: "for-nonprofits" }) })
      .then(function (res) { return res.json().catch(function () { return {}; }).then(function (d) { if (!res.ok || !d.ok) throw new Error(d.error || "HTTP " + res.status); }); })
      .then(function () {
        document.getElementById("np-done-title").textContent = "Thanks, " + val("full_name").split(" ")[0] + ". Your first five foundations are on the way.";
        document.getElementById("np-done-text").textContent = "We'll email your first five foundations for " + val("organization") + " to " + val("email") + " within two business days.";
        form.hidden = true; done.hidden = false;
        if (window.gtag) gtag("event", "preview_request");
      })
      .catch(function (e2) {
        fail(e2 && e2.message === "invalid" ? "Something in the form doesn't look right. Please check your details and try again."
          : "We couldn't send your request. Please try again, or email nishant@givalgo.ai.");
      })
      .then(function () { clearTimeout(timer); btn.disabled = false; btn.textContent = label; });
  });
})();
</script>
'''.replace('@@NP_ENDPOINT@@',NP_ENDPOINT)
NP_MODAL=_swap(MODAL,'Book a Demo','Book a call')
NP_MODAL=_swap(NP_MODAL,"Schedule a 30-minute call with one of our co-founders. We'll walk you through the platform and discuss your use case.","Prefer to talk? Tell one of our co-founders about your organization and we'll bring your report preview to the call.")
NP_MODAL=_swap(NP_MODAL,"30 minutes · No commitment · We'll send a calendar invite","Plan on 15 minutes. The calendar holds 30 in case you have questions.")
html=(head('For Nonprofits and Grantseekers | Givalgo','See the foundations most likely to fund your nonprofit, ranked, with the grants that prove it. Get a Funder Match Report (five foundations free, then a one-time $39) or try Discover Pro free for 7 days.','https://givalgo.ai/for/nonprofits/',NP_CSS)
      +'<body>\n\n'+NP_MODAL+'\n<div id="main-site">\n'+_swap(nav(current='/for/nonprofits/')+NP_MAIN+footer(True),'Book a demo','Book a call')+'</div>\n'+scripts(False)+NP_JS+'</body>\n</html>\n').replace('@@LOGO@@',LOGO)
os.makedirs(os.path.join(R,'for/nonprofits'), exist_ok=True)
open(os.path.join(R,'for/nonprofits','index.html'),'w').write(html)
print('for/nonprofits', len(html))

# ---------------- /team/ ----------------
LI_ICON='<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3V9.75zM9.5 9.75h3.8v1.55h.05c.53-.95 1.83-1.95 3.76-1.95 4.02 0 4.76 2.5 4.76 5.76V21h-4v-5.2c0-1.24-.02-2.84-1.83-2.84-1.83 0-2.11 1.35-2.11 2.75V21h-4V9.75z"/></svg>'
MAIL_ICON='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3.5 7l8.5 6 8.5-6"></path></svg>'
TEAM=[dict(img='kshitij',name='Kshitij Chaudhary',first='Kshitij',role='Co-founder &amp; CEO',li='https://www.linkedin.com/in/chaudharykshitij/',
  bio='A two-time impact founder and nonprofit board advisor, Kshitij has counseled governments, donors, and corporations on impact strategy, led a $200M+ grantmaking program at an a16z-backed Web3 foundation, and built products at Amazon. Kshitij is an alumnus of the prestigious ODI Fellowship for economists and a recipient of Harvard’s Goldsmith Fellowship for exemplary nonprofit leadership.',
  prev='Amazon, Dapper Labs, Invest India, ODI',edu='Harvard Business School, University of Oxford'),
 dict(img='nishant',name='Nishant Sapru',first='Nishant',role='Co-founder &amp; CPTO',li='https://www.linkedin.com/in/nishantsapru/',
  bio='An engineer turned product leader, Nishant built philanthropy software for Fortune 500 companies at Benevity, helping donations grow past $3B, along with compliance and payment products in fintech and anti-money laundering systems for Citi and Morgan Stanley. At CIBC, Nishant launched and scaled digital onboarding, growing adoption more than fivefold to 260,000 users.',
  prev='Benevity, CIBC',edu='University of Toronto, Ramaiah Institute of Technology')]
TEAM_CSS="""  <style>
  .team-hero { padding: 104px 0 280px; }
  .team-hero .container { display: block; }
  .team-hero .container > * { max-width: 980px; margin-left: auto; margin-right: auto; }
  .team-hero h1 { font-size: 60px; line-height: 1.05; text-wrap: balance; }
  .team-hero .lead { margin-top: 24px; padding-right: min(34%, 340px); font-size: 20px; }
  .team-sec.sec { padding-top: 0; display: flow-root; }
  .team { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 48px; max-width: 980px; margin: -200px auto 0; position: relative; z-index: 1; }
  .person img { display: block; width: 100%; height: auto; aspect-ratio: 9 / 10; object-fit: cover; border-radius: 16px; background: #C4C8CD; }
  .person-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; margin-top: 28px; }
  .person h2 { font-size: 32px; line-height: 1.15; }
  .person .role { margin-top: 6px; font-size: 17px; color: var(--c-muted); }
  .person .links { display: flex; flex-shrink: 0; gap: 8px; }
  .person .li { flex-shrink: 0; display: flex; align-items: center; justify-content: center; width: 44px; height: 44px; border-radius: 10px; border: 1px solid var(--c-border); color: var(--c-text); transition: background .15s ease, color .15s ease; }
  .person .li:hover { background: #0C1830; color: #FFFFFF; }
  .person .bio { margin-top: 18px; max-width: 520px; font-size: 17px; line-height: 1.6; color: var(--c-text); }
  .person dl { margin: 24px 0 0; display: grid; grid-template-columns: 96px minmax(0, 1fr); gap: 8px 16px; font-size: 15px; line-height: 1.5; }
  .person dt { color: var(--c-faint); } .person dd { margin: 0; font-weight: 600; color: var(--c-text); }
  @media (max-width: 960px) { .team-hero h1 { font-size: 46px; } .team { gap: 24px; } }
  @media (max-width: 700px) { .team-hero { padding: 56px 0 190px; } .team-hero h1 { font-size: 38px; } .team-hero .lead { font-size: 17px; } .team { grid-template-columns: minmax(0, 1fr); gap: 56px; margin-top: -150px; } .team-hero .lead { padding-right: 0; } .person-head { margin-top: 20px; } .person h2 { font-size: 28px; } }
  </style>
"""
TEAM_MAIN=('<main id="main">\n<section class="uc-hero team-hero dark" id="top"><div class="container"><h1>Making it easier to trust where giving goes.</h1>'
 '<p class="lead">We have worked with donors, nonprofits, and banks. Now we are building the tools we wanted: one place to research, verify, and monitor any US nonprofit.</p></div></section>\n'
 '<section class="sec team-sec" id="founders"><div class="container"><div class="team">'
 + ''.join('<article class="person"><img src="/team/%(img)s.jpg" width="1080" height="1200" alt="%(name)s" /><div class="person-head"><div><h2>%(name)s</h2><p class="role">%(role)s</p></div><div class="links"><a class="li" href="%(li)s" target="_blank" rel="noopener" aria-label="%(name)s on LinkedIn">'%t+LI_ICON+'</a><a class="li" href="mailto:%(img)s@givalgo.ai" aria-label="Email %(name)s" title="%(img)s@givalgo.ai">'%t+MAIL_ICON
   +'</a></div></div><p class="bio">%(bio)s</p><dl><dt>Previously</dt><dd>%(prev)s</dd><dt>Education</dt><dd>%(edu)s</dd></dl></article>'%t for t in TEAM)
 + '</div></div></section>\n<section class="sec close" id="get-started"><div class="container"><h2>Talk to a founder.</h2><div class="cta-row center"><button type="button" class="btn btn-primary" onclick="openModal()">Book a demo</button></div><p class="hint">30-minute call · No commitment</p></div></section>\n</main>\n')
html=(head('Team | Givalgo','Meet the founders of Givalgo: Kshitij Chaudhary and Nishant Sapru.','https://givalgo.ai/team/',TEAM_CSS)
      +'<body>\n\n'+MODAL+'\n<div id="main-site">\n'+nav(current='/team/')+TEAM_MAIN+footer(True)+'</div>\n'+scripts(False)+'</body>\n</html>\n').replace('@@LOGO@@',LOGO)
os.makedirs(os.path.join(R,'team'), exist_ok=True)
open(os.path.join(R,'team','index.html'),'w').write(html)
print('team', len(html))

# ---------------- Insights (articles in build/insights/*.html: JSON front matter + body) ----------------
import json, datetime, html as _html
def _load_insights():
    out=[]
    for f in sorted(os.listdir(os.path.join(B,'insights'))):
        if not f.endswith('.html'): continue
        _, meta, body = open(os.path.join(B,'insights',f)).read().split('---\n', 2)
        m=json.loads(meta); m['body']=body
        m['words']=len(re.sub(r'<[^>]+>',' ',body).split())
        m['mins']=max(3, round(m['words']/230))
        d=datetime.date.fromisoformat(m['date']); m['date_h']=d.strftime('%B ')+str(d.day)+d.strftime(', %Y')
        out.append(m)
    # newest first, featured first among equals
    return sorted(out, key=lambda m: (m['date'], m.get('featured', False)), reverse=True)
INSIGHTS=_load_insights()
def ins_tags(m): return ''.join('<span class="ins-tag">%s</span>'%t for t in m['tags'])
def ins_card(m, big=False):
    return ('<a class="ins-card%s" href="/insights/%s/">'
            '<div class="ins-card-stat dark"><b>%s</b><span>%s</span></div>'
            '<div class="ins-card-body"><div class="ins-tags">%s</div><h3>%s</h3><p>%s</p>'
            '<div class="ins-card-meta"><span>%s · %d min read</span><span class="ins-read">Read %s</span></div></div></a>'
            % (' big' if big else '', m['slug'], m['stat'], m['stat_label'], ins_tags(m), m['title'], m['dek'], m['date_h'], m['mins'], I['arrow']))
INS_CLOSE=('<section class="sec close" id="get-started"><div class="container">'
           '<h2>See what the data says about<br>the organizations you fund.</h2>'
           '<div class="cta-row center"><a class="btn btn-primary" href="https://discover.givalgo.ai">Open Discover %s</a>'
           '<a class="btn btn-outline" href="https://www.linkedin.com/company/givalgo" target="_blank" rel="noopener">Follow us on LinkedIn</a></div>'
           '<p class="hint">New pieces every month · Free to start, no card required</p></div></section>') % I['arrow']
def insights_index():
    feat=next((m for m in INSIGHTS if m.get('featured')), INSIGHTS[0])
    rest=[m for m in INSIGHTS if m is not feat]
    return ('<main id="main">'
            '<section class="hero hero-sm ins-hero"><div class="container hero-inner"><div class="eyebrow">INSIGHTS</div>'
            '<h1>Data and analysis for<br><span>better grantmaking.</span></h1>'
            '<p class="lead">Research for grantmakers and nonprofits, built on IRS filings, grants data and compliance records covering nearly two million organizations.</p></div></section>'
            '<section class="sec ins-list"><div class="container">'
            '<div class="ins-grid%s">%s%s</div></div></section>%s</main>\n') % (' n2' if len(rest) == 2 else '', ins_card(feat, big=True), ''.join(ins_card(m) for m in rest), INS_CLOSE)
def ins_body(body):
    return re.sub(r'<div class="ins-cta">(.*?)</div>',
                  lambda mo: '<div class="ins-cta dark"><p>%s</p><a class="btn btn-primary btn-sm" href="https://discover.givalgo.ai">Open Discover %s</a></div>' % (mo.group(1), I['arrow']),
                  body, flags=re.S)
def insights_article(m):
    url='https://givalgo.ai/insights/%s/'%m['slug']
    share='https://www.linkedin.com/sharing/share-offsite/?url='+url
    more=[x for x in INSIGHTS if x is not m][:3]
    return ('<main id="main">'
            '<section class="ins-hero ins-article-hero dark"><div class="container ins-narrow">'
            '<a class="ins-back" href="/insights/">&larr; All insights</a><div class="ins-tags">%s</div>'
            '<h1>%s</h1><p class="lead">%s</p><div class="ins-meta">%s · %s · %d min read</div></div></section>'
            '<section class="sec ins-article"><div class="container ins-narrow"><article class="ins-body">%s</article>'
            '<div class="ins-share"><span>Share this piece</span><a class="btn btn-outline btn-sm" href="%s" target="_blank" rel="noopener">Share on LinkedIn</a>'
            '<button type="button" class="btn btn-outline btn-sm" onclick="copyLink(this)">Copy link</button></div></div></section>'
            '<section class="sec sec-alt ins-more"><div class="container"><div class="eyebrow">MORE INSIGHTS</div><div class="ins-grid%s">%s</div></div></section>'
            '%s</main>\n') % (ins_tags(m), m['title'], m['dek'], m.get('byline','Givalgo Research'), m['date_h'], m['mins'], ins_body(m['body']), share, ' n2' if len(more) == 2 else '', ''.join(ins_card(x) for x in more), INS_CLOSE)
def ins_page(title, desc, canonical, main, extra=''):
    h=(head(title, desc, canonical, extra)+'<body>\n\n'+MODAL+'\n<div id="main-site">\n'+nav(current='/insights/')+main+footer(True)+'</div>\n'+scripts(False)+'</body>\n</html>\n')
    return h.replace('@@LOGO@@',LOGO)
os.makedirs(os.path.join(R,'insights'),exist_ok=True)
# Drop pages for articles whose source was removed, so an unpublished piece never stays live.
import shutil
for d in os.listdir(os.path.join(R,'insights')):
    if os.path.isdir(os.path.join(R,'insights',d)) and d not in {m['slug'] for m in INSIGHTS}:
        shutil.rmtree(os.path.join(R,'insights',d))
# Share images: one per page, rendered by insights_og (see that file for caching).
import insights_og
def with_share_image(page, img_url, alt):
    if not img_url: return page
    return (page.replace('https://givalgo.ai/givalgo-og.png', img_url)
                .replace('<meta property="og:image:width" content="2203" />','<meta property="og:image:width" content="2400" />')
                .replace('<meta property="og:image:height" content="847" />','<meta property="og:image:height" content="1254" />')
                .replace('content="Givalgo — Research, verify, and monitor the nonprofits you fund"','content="%s"' % _html.escape(alt, quote=True)))
idx_img=insights_og.render(os.path.join(R,'insights'), LOGO)
open(os.path.join(R,'insights','index.html'),'w').write(with_share_image(ins_page('Insights | Givalgo',
    'Data-driven research for grantmakers and nonprofits on compliance, due diligence, foundation giving and the philanthropy landscape.',
    'https://givalgo.ai/insights/', insights_index()), idx_img and 'https://givalgo.ai/insights/'+idx_img, 'Givalgo Insights: data and analysis for better grantmaking'))
for m in INSIGHTS:
    url='https://givalgo.ai/insights/%s/'%m['slug']
    m.setdefault('og_title', m['title'])
    m.setdefault('og_tag', next((t for t in m['tags'] if not t.startswith('For ')), ''))
    img=insights_og.render(os.path.join(R,'insights',m['slug']), LOGO, m)
    img_url=url+img if img else 'https://givalgo.ai/givalgo-og.png'
    ld={"@context":"https://schema.org","@type":"Article","headline":m['title'],"description":m['dek'],"datePublished":m['date'],"dateModified":m.get('updated',m['date']),
        "author":{"@type":"Organization","@id":"https://givalgo.ai/#org","name":"Givalgo","url":"https://givalgo.ai/"},"publisher":{"@id":"https://givalgo.ai/#org"},"mainEntityOfPage":url,"image":img_url}
    extra=('  <meta name="author" content="Givalgo" />\n  <meta property="article:author" content="Givalgo" />\n'
           '  <meta property="article:published_time" content="%s" />\n  <script type="application/ld+json">%s</script>\n'%(m['date'], json.dumps(ld, ensure_ascii=False)))
    page=ins_page(_html.unescape(m['title'])+' | Givalgo Insights', m['dek'], url, insights_article(m), extra)
    page=page.replace('<meta property="og:type" content="website" />','<meta property="og:type" content="article" />',1)
    page=with_share_image(page, img and img_url, _html.unescape(m['og_title']))
    os.makedirs(os.path.join(R,'insights',m['slug']),exist_ok=True)
    open(os.path.join(R,'insights',m['slug'],'index.html'),'w').write(page)
    print('insights/'+m['slug'], len(page))

# ---------------- sitemap.xml ----------------
SITEMAP_BASE=[('https://givalgo.ai/','2026-09-18','1.0'),('https://givalgo.ai/pricing/','2026-09-18','0.8'),
              ('https://givalgo.ai/for/daf-sponsors/','2026-09-18','0.8'),('https://givalgo.ai/for/platforms/','2026-09-18','0.8'),
              ('https://givalgo.ai/for/foundations/','2026-09-18','0.8'),('https://givalgo.ai/for/cpas/','2026-12-07','0.8'),('https://givalgo.ai/for/nonprofits/','2026-12-14','0.8'),('https://givalgo.ai/team/','2026-12-14','0.6')]
sm=SITEMAP_BASE+[('https://givalgo.ai/insights/',INSIGHTS[0]['date'],'0.8')]+[('https://givalgo.ai/insights/%s/'%m['slug'],m.get('updated',m['date']),'0.7') for m in INSIGHTS]
open(os.path.join(R,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join('  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n'%u for u in sm) + '</urlset>\n')
