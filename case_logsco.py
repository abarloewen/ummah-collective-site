# -*- coding: utf-8 -*-
"""Case study: Logsco Agri Technology (logsco-agritech.com), added 24 Dec 2026.
Imported by the site generator. Text nodes carry no inline tags, so every sentence can be translated whole (i18n_data)."""
URL="https://logsco-agritech.com"
V="?v=20261224"
TITLE="Logsco Agri Technology — Bilingual Agritech Website"
DESC="How we designed and built logsco-agritech.com: an 86-page English and Malay website that explains pineapple machinery, with buyer tools and SEO built in."
LD={"@context":"https://schema.org","@type":"CreativeWork","name":"Logsco Agri Technology — Agritech Website",
    "about":"Bilingual website design, build, buyer tools and SEO for a Malaysian agricultural machinery company"}
INTRO=("A Kuala Lumpur company that equips Malaysia&rsquo;s pineapple industry now has one clear website, in English and Malay, "
       "that explains heavy machinery in plain language.")
BUILT=[("Two design directions","Two full concepts, compared on real pages. The client chose one, and that one became the website."),
       ("Interactive grading line","Seven stations from washing to packaging. Tap one to see what it does."),
       ("Line sizing tool","Enter daily tonnage, hours and days, and see an indicative line size straight away."),
       ("English and Malay","43 pages in each language, linked so search engines show the right one."),
       ("14 buyer guides","Articles on grading, export quality, funding and packhouse planning, written for the questions buyers search."),
       ("Search and analytics","Structured data, a clean sitemap and consent-based Google Analytics, in place from launch.")]
NUM=[("86","Pages"),("2","Languages"),("14","Buyer guides"),("7","Stations in the interactive line")]

def _shot(name,w,h,alt):
    return ('<img class="pimg reveal" src="/assets/work/'+name+V+'" alt="'+alt+'" width="'+str(w)+'" height="'+str(h)+'" loading="lazy" decoding="async">')
def _eb(t): return '<div class="eyebrow"><span class="t"></span><span class="mono">'+t+'</span></div>'
def _txt(eb,h2,p):
    return '<div class="reveal">'+_eb(eb)+'\n    <h2 style="margin-top:10px">'+h2+'</h2>\n    <p style="color:var(--dim);margin-top:14px">'+p+'</p>\n  </div>'
def _row(a,b):
    return ('<section style="padding-top:0"><div class="wrap"><div class="grid g2" style="align-items:center;gap:32px">\n  '+a+'\n  '+b+'\n</div></div></section>\n')

def main():
    _a='/assets/work/logsco-scroll.webp'+V
    def im(alt,rest):  # phones load the 640 px version
        return ('<img class="sa-img" src="'+_a+'" srcset="/assets/work/logsco-scroll-640.webp'+V+' 640w, '+_a+' 1120w" sizes="(max-width:700px) 240px, 1100px" alt="'+alt+'" width="1120" height="4806" '+rest+'>')
    show=('<section style="padding-top:10px"><div class="wrap"><div class="site-anim reveal"><div class="site-bar"><i></i><i></i><i></i><span class="site-url">logsco-agritech.com</span></div>'
      '<div class="site-view"><div class="site-track">'+im('Logsco Agri Technology homepage','fetchpriority="high"')+im('','loading="lazy" decoding="async"')+'</div></div></div>'
      '<div class="site-cap mono reveal">A scroll through the site we built &middot; <a href="'+URL+'" target="_blank" rel="noopener">visit logsco-agritech.com &rarr;</a></div></div></section>\n')
    company=_row(_txt("The company","One pineapple value chain, from field to can.",
        "Logsco Agri Technology supplies, installs and services post-harvest machinery for Malaysia&rsquo;s pineapple growers. Its two main products are the Reemoon sorting and grading line for packhouses and the Zummo Isla cutting machine for shops, hotels and juice bars, alongside an estate in Pontian, Johor and a beverage division. Each audience buys differently, so the website had to speak to estate managers, procurement teams and retailers without confusing any of them."),
        _shot("logsco-grading-line.jpg",1280,960,"Logsco website: the pineapple sorting and grading line page"))
    build=_row(_shot("logsco-interactive-line.jpg",1280,796,"Interactive diagram of the seven-station pineapple grading line"),
        _txt("The build","Heavy machinery, explained simply.",
        "The design pairs full-width photography and large type with deep green and pineapple yellow. Buyers can follow a pineapple through all seven stations of the grading line in an interactive diagram, from the washing tank to the packing table. Every page exists in English and Malay, each with its own address, so both can be found in search."))
    cards="".join('<div class="card reveal"><h3 style="font-size:19px">'+t+'</h3><p>'+d+'</p></div>' for t,d in BUILT)
    built=('<section style="padding-top:0"><div class="wrap"><div class="sh"><h2 class="reveal">What we built</h2><div class="eyebrow reveal"><span class="t"></span><span class="mono">Design &middot; tools &middot; search</span></div></div>'
      '<div class="grid g3">'+cards+'</div></div></section>\n')
    tool=_row(_txt("The sizing tool","Visitors size their own line.",
        "An enquiry is more useful when the buyer already knows the numbers. The tool turns daily intake, working hours and operating days into an indicative throughput, compares it with a real reference line and shows which sections are needed. It is clearly marked as indicative, so the quotation still comes from the Logsco team."),
        _shot("logsco-sizing-tool.jpg",1280,875,"Line sizing tool with sliders for daily intake, hours and days"))
    cells="".join('<div class="stat"><b>'+v+'</b><div class="k">'+k+'</div></div>' for v,k in NUM)
    nums=('<section style="padding-top:0"><div class="wrap"><div class="eyebrow reveal"><span class="t"></span><span class="mono">By the numbers</span></div>\n'
      '  <div class="stats reveal" style="margin-top:24px">'+cells+'</div>\n'
      '  <div class="reveal" style="margin-top:34px;display:flex;gap:12px;flex-wrap:wrap"><a href="'+URL+'" class="btn btn-fill" target="_blank" rel="noopener">Visit logsco-agritech.com &rarr;</a><a href="booking.html" class="btn btn-ghost" data-i18n="book">Book a call</a></div></div></section>\n')
    return '\n'+show+company+build+built+tool+nums
