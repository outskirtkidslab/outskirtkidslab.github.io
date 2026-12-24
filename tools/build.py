"""Builds the English pages (site root) and Chinese pages (/zh/). Run: python3 tools/build.py"""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE="https://outskirtkidslab.github.io"
import re as _re
STAR_D=_re.search(r' d="([^"]+)"',open(os.path.join(ROOT,"assets/img/okl-star.svg")).read()).group(1)
def star_block(label):
    return f'''<div class="hero-star" id="hero-star" role="img" aria-label="{label}">
    <svg viewBox="0 -40 160 160" aria-hidden="true"><defs><filter id="okl-grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 14 -8.6" result="holes"/><feComposite in="SourceGraphic" in2="holes" operator="out"/></filter></defs>
    <g id="hero-star-rot" style="transform-origin:80px 40px"><path d="{STAR_D}" fill="#1a1a1a" filter="url(#okl-grain)"/></g></svg>
  </div>'''

_SIG=_re.search(r' d="([^"]+)"',open(os.path.join(ROOT,"assets/img/okl-signature.svg")).read()).group(1)
def _glyphs():
    subs=_re.findall(r'M[^M]+',_SIG)
    def bb(sp):
        n=list(map(float,_re.findall(r'-?\d+\.?\d*',sp))); return min(n[0::2]),max(n[0::2])
    boxes=[(bb(x),x) for x in subs]
    star=[x for (a,b),x in boxes if a<250]
    rest=sorted([(a,b,x) for (a,b),x in boxes if a>=250],key=lambda t:-(t[1]-t[0]))
    groups=[]
    for a,b,x in rest:
        for g in groups:
            if a>=g[0]-1 and b<=g[1]+1: g[2].append(x); break
        else: groups.append([a,b,[x]])
    groups.sort(key=lambda g:g[0])
    return "".join(star),[("".join(g[2]),(g[0]+g[1])/2) for g in groups]
def lockup(label):
    star,letters=_glyphs()
    ls="".join(f'<path class="lk-l" style="--i:{i}" d="{d}"/>' for i,(d,cx) in enumerate(letters))
    return f'''<div class="lockup hero-star" id="hero-star" role="img" aria-label="{label}">
  <svg viewBox="-10 -40 1843 180" aria-hidden="true"><defs><filter id="lk-grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.17" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 14 -10.2"/><feComposite in="SourceGraphic" in2="n" operator="out"/></filter><clipPath id="lk-clip"><rect x="280" y="-4" width="1560" height="108"/></clipPath></defs>
    <g class="lk-star"><g id="hero-star-rot" style="transform-origin:122.5px 50px"><path d="{star}" fill="#1a1a1a" filter="url(#lk-grain)"/></g></g>
    <g clip-path="url(#lk-clip)" fill="#1a1a1a" filter="url(#lk-grain)">{ls}</g>
  </svg>
</div>'''

PAGES=["home.html","projects.html","about.html","podcast.html","daily-reset-tarot.html","sofar.html","contact.html","terms.html","privacy.html"]
import time as _t
V=str(int(_t.time()))

S={
'en':dict(lang="en",nav=[("projects.html","Projects"),("about.html","About"),("contact.html","Contact"),("https://iffyiffyuk.myshopify.com","Shop")],
  cta="Get in touch",switch=("中","zh"),signoff="Made on the outskirts.",loc="London",terms="Terms",privacy="Privacy"),
'zh':dict(lang="zh-Hant",nav=[("projects.html","項目"),("about.html","關於"),("contact.html","聯絡"),("https://iffyiffyuk.myshopify.com","商店")],
  cta="聯絡我們",switch=("EN","en"),signoff="Made on the outskirts.",loc="倫敦",terms="使用條款",privacy="私隱政策"),
}
def head(L,page,title,desc,cur):
    s=S[L]; r="" if L=="en" else "../"
    other = ("zh/" if L=="en" else "../")+page
    nav="".join((f'<a class="nav-shop" href="{h}" target="_blank" rel="noopener" title="iffy iffy by OKL">{l}<span aria-hidden="true">↗</span></a>' if h.startswith("http") else f'<a href="{h}"{" aria-current=\"page\"" if l==cur else ""}>{l}</a>') for h,l in s["nav"])
    zhfont='&family=Chiron+GoRound+TC:wght@400;500;700' if L=='zh' else ''
    url=SITE+"/"+("" if L=="en" else "zh/")+page
    alt_en=SITE+"/"+page; alt_zh=SITE+"/zh/"+page
    bodycls={"home.html":' class="page-home"',"about.html":' class="page-about theme-blue"',"contact.html":' class="page-contact theme-pink"'}.get(page,'')
    return f'''<!doctype html>
<html lang="{s["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/social.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="zh-Hant" href="{alt_zh}">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="{r}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="{r}assets/fonts/fonts.css?v={V}">
<link rel="stylesheet" href="{r}assets/css/okl.css?v={V}">
</head>
<body data-root="{r}"{bodycls}>
<header class="bar"><div class="wrap">
  <a class="bar__home" href="home.html" aria-label="Outskirt Kids Lab"><img class="sig" src="{r}assets/img/okl-signature.svg" alt="Outskirt Kids Lab"><img class="mini" src="{r}assets/img/okl-mini.svg" alt="OKL"></a>
  <nav aria-label="Main" id="site-nav">{nav}</nav>
  <a class="lang" href="{other}" hreflang="{s["switch"][1]}">{s["switch"][0]}</a>
  <a class="btn btn--yellow" href="contact.html">{s["cta"]}</a>
  <button class="menu-btn" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="{"選單" if L=="zh" else "Menu"}"><span></span><span></span></button>
</div></header>
<main>
'''

OKL_SOCIAL=[("Instagram","https://www.instagram.com/outskirtkidslab/","@outskirtkidslab"),("LinkedIn","https://www.linkedin.com/company/outskirtkidslab/","Outskirt Kids Lab"),("YouTube","https://www.youtube.com/channel/UCmNgkxzplsuVH5N-SostthA","Outskirt Kids Lab")]
def okl_social_icons():
    return '<span class="soc">'+"".join(f'<a class="soc__btn" href="{u}" target="_blank" rel="noopener" aria-label="Outskirt Kids Lab on {n}" title="{n}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg></a>' for n,u,_ in OKL_SOCIAL)+'</span>'
def okl_social_tix(L):
    z=L=="zh"
    return "".join(f'<a class="tix" href="{u}" target="_blank" rel="noopener"><span class="tix__stub">{icon(n)}<span>{n}</span></span><span class="tix__label">{h}</span><span class="tix__arrow" aria-hidden="true">↗</span></a>' for n,u,h in OKL_SOCIAL)

def sitemap(L):
    z=L=="zh"
    cols=[
      ("實驗室" if z else "The lab",[("home.html","主頁" if z else "Home"),("projects.html","項目" if z else "Projects"),("about.html","關於" if z else "About"),("contact.html","聯絡" if z else "Contact"),("https://iffyiffyuk.myshopify.com","商店 · iffy iffy ↗" if z else "Shop · iffy iffy ↗")]),
      ("項目" if z else "Projects",[("daily-reset-tarot.html","Daily Reset Tarot"),("podcast.html",pod_name(L)),("sofar.html","sofar."),("https://iffyiffyuk.myshopify.com","iffy iffy by OKL ↗")]),
      ("法律資訊" if z else "Legal",[("terms.html","使用條款" if z else "Terms of use"),("privacy.html","私隱政策" if z else "Privacy policy")]),
      ("語言" if z else "Language",[("../home.html" if z else "home.html","English"),("home.html" if z else "zh/home.html","中文")]),
    ]
    out=""
    for h,links in cols:
        out+=f'<div class="sitemap__col"><p class="code muted">{h}</p><ul>'+"".join(f'<li><a href="{u}"'+(' target="_blank" rel="noopener"' if u.startswith("http") else '')+f'>{t}</a></li>' for u,t in links)+'</ul></div>'
    return f'<nav class="sitemap" aria-label="{"網站地圖" if z else "Site map"}">{out}</nav>'

def foot(L):
    s=S[L]; r="" if L=="en" else "../"
    return f'''</main>
<footer>
<div class="motto-band"><div class="wrap motto-band__inner">
  <img class="motto-band__motto" src="{r}assets/img/okl-motto-banner.svg" alt="OKL — Made on the outskirts." width="1013" height="99">
</div><div class="motto-band__stripe" aria-hidden="true"><span></span><span></span><span></span></div></div>
<div class="wrap">
  {sitemap(L)}
  <div class="foot"><span class="code muted">© <span id="year">2026</span> Outskirt Kids Lab · {s["loc"]}</span>{okl_social_icons()}</div>
</div></footer>
<script src="{r}assets/js/config.js?v={V}"></script>
<script src="{r}assets/js/site.js?v={V}"></script>
</body>
</html>
'''
def div(L,kind="star"): return f'<div class="wrap"><img class="divider" src="{"" if L=="en" else "../"}assets/img/okl-divider-{kind}.svg" alt=""></div>'

C={'en':{},'zh':{}}
# ---------- INDEX
def home(L):
    z=L=="zh"
    return f'''
<div class="hero-home"><canvas class="grain" id="grain" aria-hidden="true"></canvas>
  <div class="wrap hero--lockup"><h1 class="sr-only">Outskirt Kids Lab</h1>{lockup("Outskirt Kids Lab")}</div>
</div>
<nav class="split" aria-label="{"主要連結" if z else "Main links"}">
  <a class="split__half split__half--yellow" href="projects.html"><span class="code">{"01 · 項目" if z else "01 · Projects"}</span><span class="split__label">{"瀏覽項目" if z else "See the projects"}<span class="split__arrow" aria-hidden="true">→</span></span></a>
  <a class="split__half split__half--dark" href="contact.html"><span class="code">{"02 · 聯絡" if z else "02 · Contact"}</span><span class="split__label">{"聯絡我們" if z else "Get in touch"}<span class="split__arrow" aria-hidden="true">↗</span></span></a>
</nav>
'''
C['en']['home.html']=("Outskirt Kids Lab — Made on the outskirts.","An independent London project hub for podcasts, YouTube, apps and events. Made on the outskirts.","",home)
C['zh']['home.html']=("Outskirt Kids Lab — Made on the outskirts.","倫敦獨立項目平台：Podcast、YouTube、應用程式及活動。Made on the outskirts.","",home)

def projects(L):
    z=L=='zh'
    return f'''
<div class="wrap page-head">
  <p class="code">{"項目" if z else "Projects"}</p>
  <h1>{"進行中的實驗" if z else "What's on"}</h1>
  <p class="lead">{"每個項目都是一次實驗：有編號、有狀態、有日期。" if z else "Every project is an experiment. It gets a number, a status and a date."}</p>
</div>
<section class="tight-top"><div class="wrap"><div class="grid" id="project-cards"></div></div></section>
{div(L,"line")}
<section><div class="wrap">
  <div class="head"><h2>{"實驗紀錄" if z else "The lab log"}</h2></div>
  <table class="log"><thead><tr><th class="code">{"編號" if z else "Code"}</th><th class="code">{"項目" if z else "Project"}</th><th class="code">{"類型" if z else "Kind"}</th><th class="code">{"狀態" if z else "Status"}</th><th class="code">{"日期" if z else "Date"}</th></tr></thead><tbody id="lab-log"></tbody></table>
</div></section>
'''
C['en']['projects.html']=("Projects — Outskirt Kids Lab","Every Outskirt Kids Lab project: podcasts, YouTube, apps and events.","Projects",projects)
C['zh']['projects.html']=("項目 — Outskirt Kids Lab","Outskirt Kids Lab 所有項目：Podcast、YouTube、應用程式及活動。","項目",projects)

def about(L):
    z=L=='zh'
    return f'''
<div class="wrap page-head">
  <p class="code">{"關於" if z else "About"}</p>
  <h1>{"關於我們" if z else "About the lab"}</h1>
  <p class="lead">{"我們從邊緣出發：城市的邊緣，也是各個領域的邊緣。藝術、科學與商業，共處一室。" if z else "We start from the outskirts: of the city, and of every discipline. Art, science and business, in the same room."}</p>
</div>
{div(L)}
<section><div class="wrap narrow">
  <p class="body-lg">{"Outskirt Kids Lab 是一個以倫敦為基地的項目平台，專門孕育難以歸類的項目：Podcast、YouTube 頻道、應用程式、活動，以及下一個未知的構想。" if z else "Outskirt Kids Lab is a London-based project hub for ideas that are hard to label: podcasts, YouTube channels, apps, events and whatever comes next."}</p>
  <p class="body-lg">{"以孩子的好奇心，做出成熟的成果。每次實驗都有編號，每個編號都會完成。" if z else "Kids' curiosity, grown-up results. Every experiment gets a number, and every number gets finished."}</p>
</div></section>
{div(L,"line")}
<section><div class="wrap founder">
  <figure class="founder__portrait"><img src="{"" if L=="en" else "../"}assets/img/kelwyn-portrait.svg" alt="{"Kelwyn Chim 的線條肖像" if z else "Line portrait of Kelwyn Chim"}" width="1200" height="1200"></figure>
  <div class="founder__text">
    <p class="code">{"創辦人的話" if z else "A note from the founder"}</p>
    <h2>{"來自城市的郊外孩子" if z else "A city kid on the outskirts"}</h2>
    <p class="body-lg">{"中學時，我在化學與生物的實驗室裏學會觀察與求證；大學時，我在商學院裏學會計算與取捨。然而一直讓我心跳加速的，卻是藝術。理性與感性、數據與直覺，在我身上從來不是二選一的題目，而是同一枚硬幣的正面與反面。生活亦然，好壞參半，明暗相依。" if z else "At school I studied chemistry and biology, and learned to observe and to test. At university I studied business, and learned to weigh things up and choose. But what always made my heart race was art. Reason and feeling, data and instinct, were never an either-or for me; they are two sides of the same coin. Life is the same: part good, part bad, light and shade together."}</p>
    <p class="body-lg">{"我是在城市長大的孩子，習慣了高樓、時間表與各種無形的框架。把這裏命名為 Outskirt Kids Lab，是想給自己一個出口：暫時掙脫城市的束縛，像郊外的孩子一樣，赤著腳走進未知，看看會長出甚麼。" if z else "I grew up a city kid, used to tall buildings, timetables and frames you can’t see. I named this place Outskirt Kids Lab to give myself a way out: to slip the city’s ties for a while and, like a kid on the outskirts, walk barefoot into the unknown and see what grows."}</p>
    <p class="body-lg">{"在這裏，每個構想都是一次實驗。成功固然可喜；即使失敗，至少我們試過。" if z else "Here, every idea is an experiment. If it works, wonderful. If it doesn’t, at least we tried."}</p>
    <p class="code muted founder__sig">— Kelwyn Chim · {"創辦人、品牌設計師、創意總監" if z else "founder, brand designer and creative director"}</p>
  <div class="hero__cta" style="margin-top:40px"><a class="btn btn--yellow" href="projects.html">{"瀏覽項目" if z else "See the projects"}</a><a class="btn" href="contact.html">{"聯絡我們" if z else "Get in touch"}</a></div>
</div></section>
'''
C['en']['about.html']=("About — Outskirt Kids Lab","About Outskirt Kids Lab, an independent London project hub.","About",about)
C['zh']['about.html']=("關於 — Outskirt Kids Lab","關於 Outskirt Kids Lab：倫敦獨立項目平台。","關於",about)
# ---------- PODCAST
# Spoiler mode: set PODCAST_REVEAL=True on launch day to show the real name and format.
PODCAST_REVEAL=False
POD_NAME={"en":"GenZ City Forum","zh":"GenZ城市論壇"}
POD_FAKE={"en":"Xxxx Xxxx Xxxxx","zh":"某某某某某某"}
def spo(real,fake,inline=True):
    return real if PODCAST_REVEAL else f'<span class="spoiler" aria-hidden="true">{fake}</span>'
def pod_name(L,other=False):
    k=("zh" if L=="en" else "en") if other else L
    return spo(POD_NAME[k],POD_FAKE[k])
def pod(L):
    z=L=='zh'
    return f'''
<div class="wrap project-hero">
  <p class="code">OKL/EXP-002 · Podcast · <span class="sticker" style="margin-left:6px">Soon</span></p>
  <h1 style="margin-top:18px">{pod_name(L)}{"" if PODCAST_REVEAL else '<span class="sr-only">'+("節目名稱即將公布" if z else "Name to be revealed")+'</span>'}</h1>
  <p class="code muted" style="margin-top:10px">{pod_name(L,True)}{"" if PODCAST_REVEAL else ' <span class="sticker sticker--plain" style="margin-left:8px">'+("名稱即將公布" if z else "Name drops at launch")+'</span>'}</p>
  <p class="lead">{"專為香港及澳門聽眾而設的粵語清談節目。0 prep, 0 chur, 0嬲。" if z else "A Cantonese talk show for listeners in Hong Kong and Macau. 0 prep, 0 pressure, 0 anger."}</p>
  <div class="ticket" style="margin-top:32px">
    <div class="ticket__stub"><span class="code">{"第一集" if z else "Episode 01"}</span><b>{"即將推出" if z else "Coming soon"}</b></div>
    <div class="ticket__go"><a class="btn" href="#listen-on" style="background:#1a1a1a;color:#f3f0e8">{"收聽平台" if z else "Where to listen"}</a><a class="btn" href="contact.html">{"提議話題" if z else "Pitch a topic"}</a></div>
  </div>
</div>
{div(L)}
<section id="listen-on"><div class="wrap">
  <div class="head"><h2>{"收聽" if z else "Listen"}</h2><p class="code muted">{"立即追蹤，新一集推出時會自動出現。" if z else "Follow now — new episodes show up automatically."}</p></div>
  <div class="listen" id="listen"></div>
  <div class="player" id="player"></div>
</div></section>
<section><div class="wrap">
  <h2>{"玩法" if z else "How it works"}{"" if PODCAST_REVEAL else ' <span class="sticker sticker--plain" style="margin-left:10px;vertical-align:middle">'+("首播時揭曉" if z else "Revealed at launch")+'</span>'}</h2>
  <div class="facts">
    <div class="fact"><span class="code muted">01</span><h3>{spo("開場宣誓" if z else "The oath","某某某某" if z else "Xxx xxxx")}</h3><p>{spo("每集開首一同承諾：無論談甚麼話題，都不准動氣。" if z else "Every episode opens with a shared promise: whatever the topic, nobody gets angry.","某某某某某某某某某某某，某某某某某某某某某某某某。" if z else "Xxxxx xxxxxxx xxxxx xxxx x xxxxxx xxxxxxx: xxxxxxxx xxx xxxxx, xxxxxx xxxx xxxxx.")}</p></div>
    <div class="fact"><span class="code muted">02</span><h3>{spo("真心辯論" if z else "The argument","某某某某" if z else "Xxx xxxxxxxx")}</h3><p>{spo("三位主持，一個城市話題，說真心話。粵語進行，沒有劇本。" if z else "Three hosts, one city topic, honest opinions. In Cantonese, with no script.","某某某某，某某某某某某，某某某某。某某某某，某某某某。" if z else "Xxxxx xxxxx, xxx xxxx xxxxx, xxxxxx xxxxxxxx. Xx Xxxxxxxxx, xxxx xx xxxxxx.")}</p></div>
    <div class="fact"><span class="code muted">03</span><h3>{spo("AI 判決" if z else "The verdict","某某某某" if z else "Xxx xxxxxxx")}</h3><p>{spo("節目最後由 AI 為主持評分。最高分者成為 MVP，最低分者負責選定下集話題。" if z else "At the end, AI scores the hosts. The top scorer is MVP; the lowest picks the next topic.","某某某某某某某某某某某。某某某某某某某某，某某某某某某某某某某某某。" if z else "Xx xxx xxx, XX xxxxxx xxx xxxxx. Xxx xxx xxxxxx xx XXX; xxx xxxxxx xxxxx xxx xxxx xxxxx.")}</p></div>
  </div>
</div></section>
'''
C['en']['podcast.html']=((POD_NAME["en"] if PODCAST_REVEAL else "EXP-002: a new podcast")+" — Outskirt Kids Lab","A Cantonese talk show for listeners in Hong Kong and Macau. 0 prep, 0 pressure, 0 anger.","Podcast",pod)
C['zh']['podcast.html']=((POD_NAME["zh"] if PODCAST_REVEAL else "EXP-002：全新 Podcast")+" — Outskirt Kids Lab","專為香港及澳門聽眾而設的粵語清談節目。0 prep, 0 chur, 0嬲。","Podcast",pod)
# ---------- TAROT

TAROT_LINKS=[
 ("YouTube",{"en":"Today's reading","zh":"今日塔羅"},"https://www.youtube.com/@DailyResetTarot"),
 ("YouTube",{"en":"Sunday Reset: your week ahead","zh":"星期日一週預測"},"https://www.youtube.com/playlist?list=PLPTGCUf97HzI"),
 ("Spotify",{"en":"Weekly Stars podcast","zh":"Weekly Stars Podcast"},"https://open.spotify.com/show/4R14Eyit98D3VgG0cWjmU6"),
 ("Instagram",{"en":"@dailyresettarot","zh":"@dailyresettarot"},"https://www.instagram.com/dailyresettarot"),
 ("TikTok",{"en":"@dailyresettarot","zh":"@dailyresettarot"},"https://tiktok.com/@dailyresettarot"),
 ("Pinterest",{"en":"Boards","zh":"靈感板"},"https://www.pinterest.com/dailyresettarot/"),
 ("Linktree",{"en":"All links","zh":"所有連結"},"https://linktr.ee/dailyresettarot"),
]
TAROT_SPOTIFY="4R14Eyit98D3VgG0cWjmU6"

# generic line icons (not brand logos) — 24px, stroke = currentColor
ICON={
 "YouTube":'<path d="M9 7.5v9l7.5-4.5z" fill="currentColor" stroke="none"/><rect x="2.5" y="4.5" width="19" height="15" rx="4"/>',
 "Spotify":'<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4.5" height="6" rx="1.5"/><rect x="16.5" y="14" width="4.5" height="6" rx="1.5"/>',
 "Instagram":'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/>',
 "TikTok":'<path d="M9 18.5a3 3 0 1 1-3-3"/><path d="M9 18.5V4.5h3.5"/><path d="M12.5 4.5c0 3 2 5 5 5"/>',
 "Pinterest":'<path d="M12 21s6-6.2 6-11a6 6 0 0 0-12 0c0 4.8 6 11 6 11z"/><circle cx="12" cy="10" r="2.2"/>',
 "LinkedIn":'<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5A1.5 1.5 0 0 1 10 4h4a1.5 1.5 0 0 1 1.5 1.5V7"/><path d="M3 12.5h18"/>',
 "Linktree":'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
}
def icon(name): return f'<svg class="tix__icon" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON.get(name,"")}</svg>'
def tix(L):
    return "".join(f'<a class="tix" href="{u}" target="_blank" rel="noopener"><span class="tix__stub">{icon(p)}<span>{p}</span></span><span class="tix__label">{lab[L]}</span><span class="tix__arrow" aria-hidden="true">↗</span></a>' for p,lab,u in TAROT_LINKS)
def tarot(L):
    z=L=='zh'
    return f'''
<div class="wrap project-hero">
  <p class="code">OKL/EXP-001 · YouTube · <span class="sticker sticker--live" style="margin-left:6px">Live</span></p>
  <h1 style="margin-top:18px">Daily Reset<br>Tarot</h1>
  <p class="lead">{"YouTube 每日塔羅。每天抽一張牌，給你一個提示，讓一天重新開始。逢星期日更有一週生活預測。" if z else "A daily tarot reading on YouTube. One card a day, one prompt, a fresh start. Every Sunday: a life forecast for the week ahead."}</p>
  <div class="ticket" style="margin-top:32px">
    <div class="ticket__stub"><span class="code">{"每日 + 逢星期日" if z else "Daily + Sundays"}</span><b>{"已推出" if z else "Out now"}</b></div>
    <div class="ticket__go"><a class="btn" style="background:#1a1a1a;color:#f3f0e8" href="https://www.youtube.com/@DailyResetTarot" target="_blank" rel="noopener">{"YouTube 今日塔羅" if z else "Today's reading"} ↗</a><a class="btn" href="#watch">{"所有平台" if z else "All platforms"}</a></div>
  </div>
</div>
<div class="wrap"><figure class="project-photo"><img src="{"" if L=="en" else "../"}assets/img/projects/daily-reset-tarot.jpg" alt="{"Daily Reset Tarot：每日塔羅頻道封面" if z else "Daily Reset Tarot channel artwork"}" width="2400" height="1350" loading="eager"></figure></div>
{div(L)}
<section id="watch"><div class="wrap">
  <div class="head"><h2>{"收看及收聽" if z else "Watch & listen"}</h2><p class="code muted">{"一按即達各平台" if z else "One tap to every platform"}</p></div>
  <div class="tix-grid">{tix(L)}</div>
  <div class="player player--consent" style="margin-top:56px" data-embed="https://open.spotify.com/embed/show/{TAROT_SPOTIFY}?utm_source=generator" data-title="Weekly Stars on Spotify"><button class="btn btn--yellow" type="button">{"載入 Spotify 播放器" if z else "Load the Spotify player"}</button><p class="code muted">{"載入後 Spotify 或會設置 Cookie，詳見" if z else "Spotify may set cookies once loaded — see our"} <a href="privacy.html">{"私隱政策" if z else "Privacy policy"}</a></p></div>
</div></section>
<section><div class="wrap">
  <h2>{"如何使用" if z else "How to use it"}</h2>
  <div class="facts">
    <div class="fact"><span class="code muted">01</span><h3>{"停一停" if z else "Pause"}</h3><p>{"每天選一個時間，泡一杯飲品，想想今天最想處理的事。" if z else "Pick a moment each day, make a drink, and think about what you most want to work through today."}</p></div>
    <div class="fact"><span class="code muted">02</span><h3>{"抽一張" if z else "Pull"}</h3><p>{"觀看當日的影片，聽聽今天的牌想告訴你甚麼。" if z else "Watch the day's video and hear what today's card wants to tell you."}</p></div>
    <div class="fact"><span class="code muted">03</span><h3>{"重新開始" if z else "Reset"}</h3><p>{"帶著一個提示展開這一天，明天再來。" if z else "Carry one prompt into your day. Come back tomorrow."}</p></div>
  </div>
  <div class="fact fact--wide"><span class="code muted">{"逢星期日" if z else "Every Sunday"}</span><h3>{"一週生活預測" if z else "The week ahead"}</h3><p>{"星期日的影片為你預測整個星期：工作、感情與日常生活，各有一個提示。" if z else "Sunday's video forecasts the whole week: work, relationships and everyday life, each with one prompt."}</p></div>
</div></section>
'''
C['en']['daily-reset-tarot.html']=("Daily Reset Tarot — Outskirt Kids Lab","A daily tarot reading on YouTube from Outskirt Kids Lab, plus a weekly life forecast every Sunday.","Tarot",tarot)
C['zh']['daily-reset-tarot.html']=("Daily Reset Tarot — Outskirt Kids Lab","Outskirt Kids Lab 的 YouTube 每日塔羅，逢星期日更有一週生活預測。","塔羅",tarot)

SOFAR_IG="https://www.instagram.com/sofar_here/"
# sofar. chapters: (no, year, en title, zh title, img, en format, zh format, en note, zh note, status)
SOFAR_CH=[
 ("01","2020","Psychopath","Psychopath","ch01-psychopath","Photography, straight out of camera","相機直出攝影","Part of the Spring ’20 series.","屬 Spring ’20 系列。",""),
 ("02","2020","Thumbnail with Breeze.","Thumbnail with Breeze.","ch02-thumbnail-with-breeze","Concept video & stills","概念影片及靜態攝影","“More swoon. More noon.” The Spring ’20 series continues through February and March 2020 with single frames and one-line captions.","「More swoon. More noon.」Spring ’20 系列延續至 2020 年 2 至 3 月，以單張照片配一句短語發布。",""),
 ("03","2020","The Empire on Which the Sun Never Sets","日不落帝國","ch03-recit","sofar. Récit · interactive","sofar. Récit · 互動媒體","A new Story every day, and the audience voted on where the plot went next.","每日於 Instagram 限時動態更新，由觀眾投票決定故事走向。",""),
 ("04","2020","L’escarre","L’escarre","ch04-lescarre","Effects photography + Concept Readers Theatre","特效攝影 + 概念讀者劇場","Includes the micro-film reading “It Turns Out You and I Have Always Lived in a Space Capsule”.","包括微電影讀者劇場《原來你和我一直活在太空艙裏》。",""),
 ("05","2020","Chaos When Dawn","混沌清晨","ch05-chaos-when-dawn","Conceptual photography, stream of consciousness","意識流概念攝影","","",""),
 ("06","2020","SUNLIKE","SUNLIKE","ch06-sunlike","sofar. Event · immersive","sofar. Event · 沉浸式體驗","Planned as an online sensory event for life at home. The pandemic cut it short, and it became the “What is sunkiss” element photo series.","原為居家期間的網上感官活動，因疫情中斷，後轉為「What is sunkiss」元素攝影。","interrupted"),
 ("07","2020","Freefall","割喉","ch07-freefall","Statement","宣言","Updates stopped in response to social issues, with a public statement. The pause lasted nine weeks.","因社會議題發表停更宣言，其後停止更新九週。","paused"),
 ("08","2020","Sinking","沈沒","ch08-sinking","Novel · serial fiction","小說 · 連載","A serial of stories in fiction form, to be read slowly and digested for meaning.","以小說形式連載故事，讓讀者在細嚼的過程中領悟當中意義。",""),
 ("09","2021","CENTRE","CENTRE","ch09-centre","Concept photography & edit","概念攝影及後期","","",""),
 ("10","2023","White Night","白夜","ch10-white-night","sofar. Récit · interactive","sofar. Récit · 互動媒體","“White night, freaky moon dream.”","「White night, freaky moon dream.」","paused"),
 ("11","2025","Moonstruck","Moonstruck","ch11-moonstruck","Mini project","迷你項目","The final update.","最後一次更新。","paused"),
]
SOFAR_EXTRA=[
 ("2021","sofar. Festival: The Dimensions That We Should Find","sofar. Festival：維度","festival-2021-dimensions","An open discussion on the philosophy of micro- and macro-worlds. Readers could message the account to join in.","探討微觀與宏觀世界哲學的公開討論，讀者可私訊官方帳號參與。","paused"),
 ("2021","First anniversary","一週年紀念","anniversary-1st-2021","","",""),
 ("","Second anniversary","兩週年紀念","anniversary-2nd","","",""),
]
SOFAR_FORMATS=[
 ("sofar. Récit","Interactive media art that lets anyone step into a sofar. Project and decide how a personal or shared story unfolds.","互動媒體藝術，讓每個人都能參與 sofar. 項目，決定屬於個人或群體的故事。"),
 ("sofar. Event","An immersive experience. With everyone at home, it offered something for the senses and brought people together online to find some fun: staying in without shutting out.","沉浸式體驗。在全民居家的時期提供感官體驗，透過網絡聯繫大家一同尋找樂趣，做到「停外出卻不止外出」。"),
 ("Concept Readers Theatre","A micro-film told as a staged reading.","以讀者劇場形式呈現的微電影。"),
 ("Novel","Stories published in serial fiction form.","以小說形式連載出版的故事。"),
]

SOFAR_GALLERY={
 "ch03":[("ch03-logo","Chapter 3 logo","第三章節標誌")],
 "recall":[("recall-pt2-crew","Part 2 crew list","第二部份 Crew List")],
 "hiatus":[("hiatus-2025-avatar","Profile image","頭像"),("hiatus-2025-banner","Banner: we’ve gone SOfAR","橫額：we’ve gone SOfAR")],
 "ch04":[("ch04-readers-theatre","Concept Readers Theatre: It Turns Out You and I Have Always Lived in a Space Capsule","概念讀者劇場：《原來你和我一直活在太空艙裏》")]}

# Instagram archive images (assets/img/projects/sofar/ig/NN.jpg), grouped per timeline item
def _ig(n,en,zh=None): return ("ig/%02d"%n,en,zh or en)
SOFAR_IG_GALLERY={
 "ch01":[_ig(64,"“Shows the light that stop me turn” · 4 Feb 2020","「Shows the light that stop me turn」· 2020年2月4日")],
 "ch02":[_ig(61,"“More swoon. More noon.” · 18 Feb 2020","「More swoon. More noon.」· 2020年2月18日"),_ig(62,"Poster · 18 Feb 2020","海報 · 2020年2月18日"),_ig(63,"“It’s da maxi-fiesta!” · 18 Feb 2020","「It’s da maxi-fiesta!」· 2020年2月18日")],
 "spring20":[_ig(n,c,z) for n,c,z in [(60,"“Your scent surrounded me” · 21 Feb 2020","「Your scent surrounded me」· 2020年2月21日"),(59,"“Never forget the aims” · 23 Feb 2020","「Never forget the aims」· 2020年2月23日"),(58,"“Touchdown on the paradise.” · 24 Feb 2020","「Touchdown on the paradise.」· 2020年2月24日"),(57,"“Smoke rises at Far Away Town.” · 28 Feb 2020","「Smoke rises at Far Away Town.」· 2020年2月28日"),(56,"“Never forget please… please…” · 29 Feb 2020","「Never forget please… please…」· 2020年2月29日"),(55,"“Appear once the full moon come.” · 29 Feb 2020","「Appear once the full moon come.」· 2020年2月29日"),(54,"“How many feet did the wreck sink?” · 5 Mar 2020","「How many feet did the wreck sink?」· 2020年3月5日")]],
 "gen2":[_ig(52,"sofar. château logo · 11 Mar 2020","sofar. château 標誌 · 2020年3月11日"),_ig(51,"sofar. château · 17 Mar 2020","sofar. château · 2020年3月17日"),_ig(50,"sofar. château · 18 Mar 2020","sofar. château · 2020年3月18日")],
 "ch03":[_ig(48,"Cover · 24 Mar 2020","封面 · 2020年3月24日"),_ig(49,"“Glory to our empire!” · 24 Mar 2020","「Glory to our empire!」· 2020年3月24日"),_ig(47,"Act your récit · 4 Apr 2020","Act your récit · 2020年4月4日")],
 "presented":[_ig(45,"Grand Presentation · 22 Apr 2020","Grand Presentation · 2020年4月22日")],
 "ch04":[_ig(44,"Cover · 23 Apr 2020","封面 · 2020年4月23日"),_ig(43,"Virtual Futurus · 25 Apr 2020","Virtual Futurus · 2020年4月25日"),_ig(42,"Virtual Futurus · 4 May 2020","Virtual Futurus · 2020年5月4日"),_ig(41,"Virtual Futurus · 7 May 2020","Virtual Futurus · 2020年5月7日"),_ig(40,"Virtual Futurus · 11 May 2020","Virtual Futurus · 2020年5月11日"),_ig(38,"Readers Theatre, “Original” version · 22 May 2020","讀者劇場原來版 · 2020年5月22日")],
 "ch05":[_ig(n,c,z) for n,c,z in [(37,"Cover · 4 Jun 2020","封面 · 2020年6月4日"),(36,"Weather Forecast · 12 Jun 2020","Weather Forecast · 2020年6月12日"),(35,"Weather Forecast · 17 Jun 2020","Weather Forecast · 2020年6月17日"),(34,"Weather Forecast · 2 Jul 2020","Weather Forecast · 2020年7月2日"),(33,"Weather Forecast · 21 Jul 2020","Weather Forecast · 2020年7月21日"),(32,"Weather Forecast · 22 Jul 2020","Weather Forecast · 2020年7月22日")]],
 "ch06":[_ig(n,c,z) for n,c,z in [(31,"Cover · 25 Jul 2020","封面 · 2020年7月25日"),(30,"sofar. Event · 25 Jul 2020","sofar. Event · 2020年7月25日"),(29,"『尊厳』dignity · 29 Jul 2020","『尊厳』· 2020年7月29日"),(28,"『抱える』hold · 29 Jul 2020","『抱える』· 2020年7月29日"),(27,"『開ける』open · 30 Jul 2020","『開ける』· 2020年7月30日"),(26,"『花実が咲く』bloom · 31 Jul 2020","『花実が咲く』· 2020年7月31日"),(25,"『導く』leading · 2 Aug 2020","『導く』· 2020年8月2日"),(24,"『当て込む』expecting · 2 Aug 2020","『当て込む』· 2020年8月2日"),(23,"『愛らしい』lovely · 3 Aug 2020","『愛らしい』· 2020年8月3日"),(22,"『誘惑』temptation · 4 Aug 2020","『誘惑』· 2020年8月4日")]],
 "ch07":[_ig(21,"Statement · 11 Aug 2020","宣言 · 2020年8月11日")],
 "ch08":[_ig(n,c,z) for n,c,z in [(20,"Cover · 9 Oct 2020","封面 · 2020年10月9日"),(19,"Introduction · 9 Oct 2020","序 · 2020年10月9日"),(18,"《黑白的太空人》· 13 Oct 2020","《黑白的太空人》· 2020年10月13日"),(17,"《在這寧亂的世界裏》· 20 Oct 2020","《在這寧亂的世界裏》· 2020年10月20日"),(16,"《Alien》· 23 Oct 2020","《Alien》· 2020年10月23日"),(15,"《除了你，我甚麼都聽不見》· 31 Oct 2020","《除了你，我甚麼都聽不見》· 2020年10月31日"),(14,"《我溶掉了我》· 11 Nov 2020","《我溶掉了我》· 2020年11月11日")]],
 "ch09":[_ig(12,"Coin from sofar. château · 28 Jan 2021","Coin from sofar. château · 2021年1月28日")],
 "anniv1":[_ig(13,"“Stay mysterious.” · 21 Jan 2021","「Stay mysterious.」· 2021年1月21日")],
 "fest":[_ig(n,c,z) for n,c,z in [(7,"Festival launch · 29 Jun 2021","Festival 正式推出 · 2021年6月29日"),(11,"超越想像 · 12 May 2021","超越想像 · 2021年5月12日"),(10,"超越過去 · 23 May 2021","超越過去 · 2021年5月23日"),(9,"超越一切 · 16 Jun 2021","超越一切 · 2021年6月16日"),(8,"超越記憶 · 26 Jun 2021","超越記憶 · 2021年6月26日")]],
 "anniv2":[_ig(6,"“Stay charming.” · 28 Sep 2022","「Stay charming.」· 2022年9月28日")],
 "ch10":[_ig(5,"Cover · 29 Mar 2023","封面 · 2023年3月29日"),_ig(4,"Récit video · 1 Apr 2023","Récit 影片 · 2023年4月1日")],
 "ch11":[_ig(0,"“How far is the pink moon?” · 1 Mar 2025","「How far is the pink moon?」· 2025年3月1日")],
 "hiatus":[_ig(1,"“we’re back.” · 10 Dec 2024","「we’re back.」· 2024年12月10日"),_ig(2,"“we’re back.” · 10 Dec 2024","「we’re back.」· 2024年12月10日"),_ig(3,"“we’re back.” · 10 Dec 2024","「we’re back.」· 2024年12月10日")],
}
SOFAR_IG_GALLERY["ch02"]+=SOFAR_IG_GALLERY.pop("spring20")
for k,v in SOFAR_IG_GALLERY.items(): SOFAR_GALLERY.setdefault(k,[]).extend(v)

SOFAR_VIDEOS={
 "ch04":[("kVdk7lz55fc","It Turns Out You and I Have Always Lived in a Space Capsule · “Original” version","《原來你和我一直活在太空艙裏》原來版"),("qPMZiJ4kERU","It Turns Out You and I Have Always Lived in a Space Capsule · “You and Me” version","《原來你和我一直活在太空艙裏》你和我版")],
 "recall":[("-J9Kn_vjTBE","Part 1: Recall","第一部份：迴想"),("bRtPC6LLg10","Part 2: Abuse (Cantonese version of “濕了分寸”)","第二部份：虐（《濕了分寸》粵語版）")],
 "guerilla":[("WxnWOTYv2PY","Guerilla (Cantonese version)","遊擊隊 Guerilla（粵語版）")],
}
SOFAR_LINKS={"ch08":[("#sinking","Read the stories ↓","閱讀小說 ↓")],"recall":[("https://www.youtube.com/channel/UCmNgkxzplsuVH5N-SostthA","sofar. studio, now Outskirt Kids Lab on YouTube","sofar. studio（現為 OKL YouTube 頻道）")]}
SOFAR_DATES={"01":("Feb 2020","2020年2月"),"02":("Feb 2020","2020年2月"),"03":("Mar 2020","2020年3月"),"04":("Apr 2020","2020年4月"),"05":("Jun 2020","2020年6月"),"06":("Jul 2020","2020年7月"),"07":("Aug 2020","2020年8月"),"08":("Oct 2020","2020年10月"),"09":("Jan 2021","2021年1月"),"10":("Mar 2023","2023年3月"),"11":("Mar 2025","2025年3月")}
# sofar. timeline: (id, date_en, date_zh, era, kind, en, zh, img, full, fmt_en, fmt_zh, note_en, note_zh, status, approx)
SOFAR_TL=[
 ("start","Feb 2020","2020年2月","2020","identity","sofar. begins","sofar. 誕生","logo-gen1",None,"First-generation logo","第一代標誌","The first post goes up on Instagram. The green logo carries chapters 1–2.","第一個帖子在 Instagram 發布。綠色第一代標誌沿用至第 1–2 章。","",False),
]
for no,yr,en,zh,img,fen,fzh,nen,nzh,st in SOFAR_CH:
    if no=="03":
        SOFAR_TL.append(("gen2","Mar 2020","2020年3月","2020","identity","Second-generation logo","第二代標誌","logo-gen2",None,"Gold f. on deep blue","深藍底金色 f.","Designed with sofar. château, the world every chapter comes from (“Kiss from sofar. château”, “Coin from sofar. château”…). From chapter 3 on, sofar. wears the gold f., until chapter 9.","與 sofar. château 世界觀一同推出：每個章節都是「來自 sofar. château」的禮物（如 Kiss、Coin from sofar. château）。由第 3 章起換上金色 f. 標誌，一直沿用至第 9 章。","",False))
    if no=="11":
        SOFAR_TL.append(("hiatus","Dec 2024","2024年12月","2024","identity","2025 logo: we’ve gone SOfAR","2025 標誌：we’ve gone SOfAR","hiatus-2025",None,"2025 stamp","2025 標誌","Unveiled on 10 December 2024 with the words “we’re back.” It is the logo sofar. carried through 2025, the year it closed its doors.","2024 年 12 月 10 日以「we’re back.」一同公布，是 sofar. 於 2025 年使用、直至休館的標誌。","",False))
    if no=="10":
        SOFAR_TL+= [
         ("anniv1","Jan 2021","2021年1月","2021","special","First anniversary","一週年紀念","anniversary-1st-2021",None,"Anniversary","週年紀念","One year of sofar.","sofar. 一週年。","",False),
         ("fest","Jun 2021","2021年6月","2021","special","sofar. Festival: The Dimensions That We Should Find","sofar. Festival：維度","festival-2021-dimensions","festival-2021-poster","Festival","節慶","An open discussion on the philosophy of micro- and macro-worlds. Readers could message the account to join in.","探討微觀與宏觀世界哲學的公開討論，讀者可私訊官方帳號參與。","paused",False),
         ("festlogo","Jun 2021","2021年6月","2021","identity","Festival logo","Festival 標誌","logo-fest2021",None,"Framed f. · SOFAR PRESENTED","方框 f. · SOFAR PRESENTED","Made for the 2021 Festival. Now the main sofar. logo on this site.","為 2021 Festival 而設計，現為本網站上的 sofar. 主標誌。","",False),
         ("guerilla","May 2022","2022年5月","2022","presented","Guerilla (Cantonese version)","遊擊隊 Guerilla（粵語版）","guerilla-2022",None,"sofar. Presented · music","sofar. Presented · 音樂","A second collaboration with oh stop!: a Cantonese re-write of Oh My Girl’s “Guerilla”.","再度與 oh stop! 噢停合作，以粵語重新填詞演繹 Oh My Girl 的《Guerilla》。","",False),
         ("anniv2","Sep 2022","2022年9月","2022","special","Second anniversary","兩週年紀念","anniversary-2nd",None,"Anniversary","週年紀念","Two years of sofar.","sofar. 兩週年。","",False),
        ]
    tid="ch"+no+("b" if img.endswith("readers-theatre") else "")
    de,dz=SOFAR_DATES.get(no,(yr or "TBC",(yr+"年") if yr else "年份待補"))
    SOFAR_TL.append((tid,de,dz,(de[-4:] if de[-4:].isdigit() else ""),"chapter",en,zh,img,None,fen,fzh,nen,nzh,st,de=="TBC"))
    if no=="03":
        SOFAR_TL.append(("presented","Apr 2020","2020年4月","2020","presented","sofar. Presented","sofar. Presented","presented-mark",None,"Grand Presentation mark","重大發表標記","The mark for sofar.’s most significant projects, and a seal of quality on work released together with partner platforms. Announced alongside Part 2 of the Recall trilogy, Abuse.","sofar. 重大發表項目的證明，亦會在與其他合作平台共同發表作品時使用，以確保作品質素。隨《迴想》三步曲第二部份《虐》一同公布。","",False))
        SOFAR_TL.append(("recall","Apr 2020","2020年4月","2020","presented","The Recall trilogy","《迴想》三步曲","recall-pt2-poster",None,"sofar. Presented · music video","sofar. Presented · 音樂錄影帶","Music videos made with music production team Mumentum, creators and post-production team oh stop! and art team 90laboratory. Part 2, Abuse (the Cantonese version of “濕了分寸”), premiered on sofar. studio at noon on 6 April, and became the most-watched sofar. video. It was the first work to carry the sofar. Presented mark. Kelwyn Chim produced and directed.","與音樂製作團隊 Mumentum、創作者及後製團隊 oh stop! 噢停，以及美術團隊久實實驗室 90laboratory 合作的音樂錄影帶。第二部份《虐》（《濕了分寸》粵語版）於四月六日正午十二時在 sofar. studio 首播，成為 sofar. 點擊次數最高的影片，亦是首個以 sofar. Presented 標記發表的作品。監製及導演：Kelwyn Chim。","",False))
def sofar_timeline(L):
    z=L=='zh'; r="" if L=="en" else "../"; P=f"{r}assets/img/projects/sofar/"
    ST={"paused":("暫停" if z else "Paused"),"interrupted":("中斷" if z else "Interrupted")}
    KIND={"chapter":("章節" if z else "Chapter"),"special":("特別篇" if z else "Special"),"identity":("標誌" if z else "Identity"),"presented":"sofar. Presented"}
    import json as _j
    data=[];nodes=""
    for i,(tid,de,dz,era,kind,en,zh,img,full,fen,fzh,nen,nzh,st,approx) in enumerate(SOFAR_TL):
        title=zh if z else en; alt=en if z else zh
        label=("CH."+tid[2:4]) if kind=="chapter" else KIND[kind]
        date=dz if z else de
        gal=[dict(img=P+img+"-sq.jpg",full=P+(full or img)+".jpg",cap=title)]+[dict(img=P+g+"-sq.jpg",full=P+g+".jpg",cap=(gz if z else ge)) for g,ge,gz in SOFAR_GALLERY.get(tid,[])]
        data.append(dict(id=tid,label=label,kind=kind,kindName=KIND[kind],date=date,approx=approx,title=title,alt=alt if alt!=title else "",
            img=P+img+"-sq.jpg",full=P+(full or img)+".jpg",fmt=fzh if z else fen,note=nzh if z else nen,status=ST.get(st,""),gallery=gal,
            videos=[dict(id=v,title=(vz if z else ve)) for v,ve,vz in SOFAR_VIDEOS.get(tid,[])],
            links=[dict(url=u,title=(lz if z else le)) for u,le,lz in SOFAR_LINKS.get(tid,[])]))
        nodes+=f'<li class="tl-node tl-node--{kind}" data-i="{i}" data-kind="{kind}"{" data-era="+chr(34)+era+chr(34) if era else ""}><button type="button" aria-label="{label} · {title}"><span class="tl-node__date code">{date}</span><span class="tl-node__dot" aria-hidden="true"></span><span class="tl-node__img"><img src="{P}{img}-sq.jpg" alt="" loading="lazy" width="800" height="800"></span><span class="tl-node__label code">{label}</span><span class="tl-node__title">{title}</span></button></li>'
    js=_j.dumps(data,ensure_ascii=False).replace("</","<\\/")
    chips="".join(f'<button type="button" class="chip{" is-on" if k=="all" else ""}" data-filter="{k}">{n}</button>' for k,n in [("all","全部" if z else "All"),("chapter","章節" if z else "Chapters"),("special","特別篇" if z else "Specials"),("presented","合作發表" if z else "Presented"),("identity","標誌" if z else "Identity")])
    eras="".join(f'<button type="button" class="chip chip--era" data-era="{e}">{e}</button>' for e in ["2020","2021","2022","2023","2024","2025"])
    return f"""
<section id="library"><div class="wrap">
  <div class="head"><h2>{"時間線資料庫" if z else "The timeline library"}</h2><p class="code muted" id="tl-count"></p></div>
  <div class="tl-controls">
    <div class="tl-chips" role="group" aria-label="{"篩選" if z else "Filter"}">{chips}</div>
    <div class="tl-chips" role="group" aria-label="{"跳至年份" if z else "Jump to year"}">{eras}</div>
  </div>
  <div class="tl">
    <button class="tl-arrow tl-arrow--prev" type="button" aria-label="{"上一項" if z else "Previous"}">←</button>
    <ol class="tl-track" id="tl-track" tabindex="0" aria-label="{"sofar. 時間線，可用左右方向鍵瀏覽" if z else "sofar. timeline: use the arrow keys to browse"}">{nodes}</ol>
    <button class="tl-arrow tl-arrow--next" type="button" aria-label="{"下一項" if z else "Next"}">→</button>
  </div>
  <article class="tl-detail" id="tl-detail" aria-live="polite">
    <div class="tl-detail__mediawrap"><button class="tl-detail__media sf-shot" type="button" data-full="" data-cap=""><img src="" alt=""></button><div class="tl-detail__thumbs"></div><p class="code muted tl-detail__cap"></p></div>
    <div class="tl-detail__body">
      <p class="code muted tl-detail__meta"></p>
      <h3 class="tl-detail__title"></h3>
      <p class="tl-detail__alt"></p>
      <p class="code tl-detail__fmt"></p>
      <p class="tl-detail__note"></p>
      <p class="tl-detail__status"></p>
      <div class="tl-detail__videos"></div>
      <p class="code muted tl-detail__approx">{"此項目日期待補，按章節次序排列。" if z else "Date to be confirmed; placed in chapter order."}</p>
    </div>
  </article>
  <script type="application/json" id="tl-data">{js}</script>
</div></section>
"""


import json as _json
SINKING=_json.load(open(os.path.join(ROOT,"tools","sofar_sinking.json"),encoding="utf-8"))
def sofar_sinking(L):
    z=L=='zh'; r="" if L=="en" else "../"; P=f"{r}assets/img/projects/sofar/"
    cards=""
    for k,st in enumerate(SINKING):
        first=st["zh" if z else "en"].split("\n")[0]
        note=f'<p class="code muted sk-note">{"內容提及自傷及死亡" if z else "Mentions self-harm and death"}</p>' if st.get("note") else ""
        cards+=f'''<article class="sk-card"><img src="{P}{st["img"]}-sq.jpg" alt="" loading="lazy"><div class="sk-card__body"><span class="code muted">{"第" if z else "No. "}{k+1}{"篇" if z else ""} · {st["posted"][L]}</span><h3>{"《"+st["title"]["zh"]+"》" if z else st["title"]["en"]}</h3>{"" if z else '<p class="sk-sub">《'+st["title"]["zh"]+'》</p>'}<p class="sk-first">{first}</p>{note}<button class="btn btn--yellow" type="button" data-story="{k}">{"閱讀全文" if z else "Read in full"}</button></div></article>'''
    data=_json.dumps(SINKING,ensure_ascii=False).replace("</","<\\/")
    return f'''
<section id="sinking"><div class="wrap">
  <div class="sk-hero">
    <figure class="sk-hero__img"><img src="{P}sinking-key.jpg" alt="{"沈沒：暗色氣球之間的 f. 標記" if z else "Sinking: the f. mark among dark balloons"}" width="651" height="652"></figure>
    <div class="sk-hero__panel">
      <p class="code sk-hero__code">OKL/EXP-000 · sofar. · CH.08 <span class="sticker sticker--plain">{"小說" if z else "Fiction"}</span></p>
      <h2 class="sk-hero__title">{"沈沒" if z else "Sinking"}<span>{"Sinking" if z else "沈沒"}</span></h2>
      <p class="code sk-hero__tag">Sound from sofar. château</p>
      <p class="sk-hero__lead">{"第八章節以小說形式訴說故事，讓讀者在理解及細嚼的過程中悟出當中意義。五篇短篇原刊於 Instagram，現附英文翻譯。" if z else "Chapter 8 told its story as fiction, to be read slowly and digested for meaning. The five short pieces first appeared as Instagram captions; each now has an English translation."}</p>
      <div class="sk-hero__stub"><span class="code">{"5 篇 · 2020 年 10 至 11 月" if z else "5 stories · Oct–Nov 2020"}</span><span class="code">{"中文 / English" if z else "English / 中文"}</span></div>
    </div>
  </div>
  <div class="sk-grid">{cards}</div>
</div></section>
<dialog class="reader" id="reader" aria-labelledby="reader-title">
  <div class="reader__bar"><div class="reader__lang" role="group" aria-label="{"語言" if z else "Language"}"><button type="button" class="chip" data-rl="zh">中文</button><button type="button" class="chip" data-rl="en">English</button></div><button class="reader__close" type="button" aria-label="{"關閉" if z else "Close"}">✕</button></div>
  <p class="code muted reader__meta"></p><h2 class="reader__title" id="reader-title"></h2><p class="code muted reader__note"></p>
  <div class="reader__text"></div>
  <p class="code muted reader__tr">{"英文版本由 Outskirt Kids Lab 翻譯。" if z else "English translation by Outskirt Kids Lab."}</p>
</dialog>
<script type="application/json" id="sk-data">{data}</script>
'''

def sofar(L):
    z=L=='zh'; r="" if L=="en" else "../"; P=f"{r}assets/img/projects/sofar/"
    ST={"paused":("暫停" if z else "Paused"),"interrupted":("中斷" if z else "Interrupted")}
    def fig(img,cap,alt):
        return f'<button class="sf-shot" type="button" data-full="{P}{img}.jpg" data-cap="{cap}"><img src="{P}{img}-sq.jpg" alt="{alt}" loading="lazy" width="800" height="800"></button>'
    chs=""
    for no,yr,en,zh,img,fen,fzh,nen,nzh,st in SOFAR_CH:
        title=(zh if z else en); sub=(en if z and en!=zh else (zh if not z and zh!=en else ""))
        cap=f"CH.{no} · {title}"
        meta=f'CH.{no}'+(f' · {yr}' if yr else '')
        stk=f'<span class="sticker sticker--plain sf-st">{ST[st]}</span>' if st else ''
        chs+=f'<article class="sf-card">{fig(img,cap,title)}{stk}<div class="sf-card__body"><span class="code muted">{meta}</span><h3>{title}</h3>'+(f'<p class="sf-sub">{sub}</p>' if sub else '')+f'<p class="code sf-fmt">{fzh if z else fen}</p>'+(f'<p>{nzh if z else nen}</p>' if (nzh if z else nen) else '')+'</div></article>'
    ext=""
    for yr,en,zh,img,nen,nzh,st in SOFAR_EXTRA:
        title=zh if z else en
        stk=f'<span class="sticker sticker--plain sf-st">{ST[st]}</span>' if st else ''
        ext+=f'<article class="sf-card">{fig(img,title,title)}{stk}<div class="sf-card__body"><span class="code muted">{yr or "sofar."}</span><h3>{title}</h3>'+(f'<p>{nzh if z else nen}</p>' if (nzh if z else nen) else '')+'</div></article>'
    fm="".join(f'<div class="fact"><span class="code muted">{"形式" if z else "Format"}</span><h3>{n}</h3><p>{dz if z else de}</p></div>' for n,de,dz in SOFAR_FORMATS)
    tixs=f'<a class="tix" href="{SOFAR_IG}" target="_blank" rel="noopener"><span class="tix__stub">{icon("Instagram")}<span>Instagram</span></span><span class="tix__label">{"@sofar_here 作品存檔" if z else "The archive on @sofar_here"}</span><span class="tix__arrow" aria-hidden="true">↗</span></a>'
    tixs+=f'<a class="tix" href="https://www.youtube.com/@sofar_here/featured" target="_blank" rel="noopener"><span class="tix__stub">{icon("YouTube")}<span>YouTube</span></span><span class="tix__label">{"@sofar_here 影片" if z else "Videos on @sofar_here"}</span><span class="tix__arrow" aria-hidden="true">↗</span></a>'
    tixs+=f'<a class="tix" href="https://www.youtube.com/channel/UCmNgkxzplsuVH5N-SostthA" target="_blank" rel="noopener"><span class="tix__stub">{icon("YouTube")}<span>YouTube</span></span><span class="tix__label">{"sofar. studio（現為 Outskirt Kids Lab 頻道）" if z else "sofar. studio (now the Outskirt Kids Lab channel)"}</span><span class="tix__arrow" aria-hidden="true">↗</span></a>'
    return f"""
<div class="wrap project-hero">
  <p class="code">OKL/EXP-000 · {"攝影 · 影像 · 媒體藝術" if z else "Photo · Film · Media art"} · <span class="sticker sticker--plain" style="margin-left:6px">Archived</span></p>
  <h1 style="margin-top:18px">sofar.</h1>
  <p class="lead">{"Outskirt Kids Lab 的零號實驗。sofar. 以章節制度推進，每個章節都是一個獨立項目，橫跨攝影、微電影、互動媒體、沉浸式活動與小說。" if z else "Experiment zero for Outskirt Kids Lab. sofar. ran in chapters: each one a project of its own, across photography, micro-film, interactive media, immersive events and fiction."}</p>
  <div class="ticket" style="margin-top:32px">
    <div class="ticket__stub"><span class="code">{"2020 – 2025 · 11 個章節" if z else "2020 – 2025 · 11 chapters"}</span><b>{"已存檔" if z else "Archived"}</b></div>
    <div class="ticket__go"><a class="btn" style="background:#1a1a1a;color:#f3f0e8" href="{SOFAR_IG}" target="_blank" rel="noopener">{"在 Instagram 觀看" if z else "View on Instagram"} ↗</a><a class="btn" href="#library">{"瀏覽時間線" if z else "Browse the timeline"}</a></div>
  </div>
</div>
<div class="wrap"><figure class="project-photo"><img src="{r}assets/img/projects/sofar.jpg" alt="{"sofar. 標誌：方框 f. 與 SOFAR PRESENTED 字樣" if z else "sofar. logo: a framed f. beside the words SOFAR PRESENTED"}" width="2400" height="1350" loading="eager"></figure></div>
{div(L)}
{sofar_timeline(L)}
{sofar_sinking(L)}
<section><div class="wrap">
  <div class="head"><h2>{"形式" if z else "Formats"}</h2><p class="code muted">{"sofar. 發展出的創作形式" if z else "Forms sofar. invented along the way"}</p></div>
  <div class="facts sf-formats">{fm}</div>
</div></section>
<section><div class="wrap">
  <div class="head"><h2>{"標誌演變" if z else "Identity"}</h2><p class="code muted">{"歷代標誌" if z else "Logos over the years"}</p></div>
  <div class="sf-logos">
    <figure>{fig("logo-gen1","sofar. 第一代標誌" if z else "sofar. logo, first generation","sofar. 第一代標誌" if z else "sofar. first-generation logo")}<figcaption><span class="code muted">{"第一代 · 章節 1–2" if z else "Gen 1 · Chapters 1–2"}</span></figcaption></figure>
    <figure>{fig("logo-fest2021","sofar. 2021 Festival 標誌" if z else "sofar. 2021 Festival logo","sofar. 2021 Festival 標誌" if z else "sofar. 2021 Festival logo")}<figcaption><span class="code muted">{"2021 Festival · 現用主標誌" if z else "2021 Festival · main logo"}</span></figcaption></figure>
    <figure>{fig("logo-gen2","sofar. 第二代標誌" if z else "sofar. logo, second generation","sofar. 第二代標誌" if z else "sofar. second-generation logo")}<figcaption><span class="code muted">{"第二代 · 章節 3–9" if z else "Gen 2 · Chapters 3–9"}</span></figcaption></figure>
  </div>
</div></section>
<section id="archive"><div class="wrap">
  <div class="head"><h2>{"作品存檔" if z else "See the archive"}</h2><p class="code muted">{"一按即達" if z else "One tap away"}</p></div>
  <div class="tix-grid">{tixs}</div>
</div></section>
<dialog class="lightbox" id="lightbox"><button class="lightbox__close" type="button" aria-label="{"關閉" if z else "Close"}">✕</button><img alt=""><p class="code"></p></dialog>
"""
C['en']['sofar.html']=("sofar. — Outskirt Kids Lab","sofar.: experiment zero from Outskirt Kids Lab. Eleven chapters, 2020–2025, across photography, micro-film, interactive media, immersive events and fiction.","",sofar)
C['zh']['sofar.html']=("sofar. — Outskirt Kids Lab","sofar.：Outskirt Kids Lab 零號實驗。2020 至 2025 年共十一個章節，橫跨攝影、微電影、互動媒體、沉浸式活動與小說。","",sofar)
# ---------- CONTACT
def contact(L):
    z=L=='zh'
    return f'''
<div class="wrap hero contact-page">
  <p class="code">{"聯絡" if z else "Contact"}</p>
  <h1>{"聯絡我們" if z else "Get in touch"}</h1>
  <p class="lead">{"無論是合作、場地、Podcast 嘉賓，或是下一個實驗的構想，都歡迎來信。" if z else "Whether it's a collaboration, a venue, a podcast guest or an idea for the next experiment, we'd love to hear from you."}</p>
  <div class="hero__cta mail-actions">
    <a class="btn btn--yellow btn--big" data-mail href="mailto:outskirtkidslab@gmail.com?subject=Outskirt%20Kids%20Lab">{"電郵聯絡" if z else "Email us"} ↗</a>
    <a class="btn btn--big" href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=outskirtkidslab@gmail.com&amp;su=Outskirt%20Kids%20Lab" target="_blank" rel="noopener"><svg class="btn__icon" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7l8 6 8-6"/></svg>{"用 Gmail 撰寫" if z else "Write in Gmail"} ↗</a>
  </div>
  <div class="mail-copy"><span class="mail-copy__addr">outskirtkidslab@gmail.com</span><button class="btn" type="button" data-copy="outskirtkidslab@gmail.com" data-done="{"已複製" if z else "Copied"}">{"複製電郵地址" if z else "Copy email"}</button></div>
  <div class="tix-grid" style="margin-top:36px;max-width:760px">{okl_social_tix(L)}</div>
</div>
'''
C['en']['contact.html']=("Contact — Outskirt Kids Lab","Get in touch with Outskirt Kids Lab.","Contact",contact)
C['zh']['contact.html']=("聯絡 — Outskirt Kids Lab","聯絡 Outskirt Kids Lab。","聯絡",contact)

UPDATED={"en":"17 December 2026","zh":"2026年12月17日"}
PRIVACY_UPDATED={"en":"24 December 2026","zh":"2026年12月24日"}
EMAIL="outskirtkidslab@gmail.com"
def legal_page(L,title_en,title_zh,sections):
    z=L=='zh'
    body="".join(f'<h2>{h[L]}</h2>'+"".join(f'<p>{x}</p>' if not x.startswith("<ul") else x for x in ps[L]) for h,ps in sections)
    note='<p class="legal-note">本中文版本僅供參考。如中英文版本有任何歧義，概以英文版本為準。</p>' if z else ''
    return f'''
<div class="wrap page-head">
  <p class="code">{"法律資訊" if z else "Legal"}</p>
  <h1>{title_zh if z else title_en}</h1>
  <p class="code muted" style="margin-top:20px">{"最後更新：" if z else "Last updated: "}{(PRIVACY_UPDATED if title_en=="Privacy policy" else UPDATED)[L]}</p>
</div>
<section class="tight-top"><div class="wrap narrow legal">{note}{body}</div></section>
'''
M=f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
PRIVACY=[
 ({"en":"1. Who we are","zh":"1. 我們是誰"},{"en":[f"Outskirt Kids Lab is an independent project hub run by Kelwyn Chim in London, United Kingdom (“we”, “us”, “our”). We are the controller of the personal data described in this policy. You can contact us at any time at {M}."],"zh":[f"Outskirt Kids Lab 是由 Kelwyn Chim 於英國倫敦營運的獨立項目平台（下稱「我們」）。我們是本政策所述個人資料的控制者。你可隨時透過 {M} 與我們聯絡。"]}),
 ({"en":"2. What this policy covers","zh":"2. 本政策的適用範圍"},{"en":["This policy explains how we handle personal data when you visit this website (including its Chinese pages) or contact us. It is written to meet the UK General Data Protection Regulation (UK GDPR), the Data Protection Act 2018 and the Privacy and Electronic Communications Regulations (PECR)."],"zh":["本政策說明你瀏覽本網站（包括中文頁面）或聯絡我們時，我們如何處理你的個人資料。本政策依照英國《一般資料保護條例》（UK GDPR）、《2018 年資料保護法》及《私隱及電子通訊規例》（PECR）撰寫。"]}),
 ({"en":"3. Information we collect","zh":"3. 我們收集的資料"},{"en":["<ul><li><b>When you email us:</b> your name, email address, the content of your message and anything else you choose to include.</li><li><b>When you make or join a match page on our 2027 tarot card page:</b> the name or nickname you type and your result, which is your main element, yin or yang, the balance of your five elements and your card. Your date of birth is used on your own device to work out the result. It is not sent to us or saved. Anyone with the link to a match page can see the names, elements and match scores on it, so please use a nickname if you prefer. If you make your own page, a box on the form decides whether a link to it shows beside your name on friends’ pages you join. The box starts ticked. You can untick it then, or at any time afterwards.</li><li><b>When you visit the site:</b> our hosting provider, GitHub, automatically processes technical data such as your IP address and browser details in order to deliver the pages and keep them secure. We do not receive or store these logs.</li><li><b>Embedded content:</b> some pages offer a Spotify player or YouTube videos, which only load if you choose to load them. YouTube videos use YouTube’s privacy-enhanced mode (youtube-nocookie.com). Once loaded, Spotify or YouTube (Google) may collect data and set cookies under their own privacy policies. Links to YouTube, Instagram, TikTok, Pinterest and Linktree take you to those services, which have their own policies.</li><li><b>When you use one of our short links:</b> some links we share, which start with tr.ee, are run by Linktree. Linktree counts the clicks and shows us totals, such as the approximate location and device of visitors. It handles this data, including your IP address, under its own privacy policy.</li><li><b>When you buy a reading:</b> Gumroad sells it and takes the payment under its own privacy policy. We never see your card details. We can see your email address, your name if you give it, and what you bought.</li></ul>","We do not use analytics, advertising cookies or tracking pixels on the pages of this website, we do not take payments on this site, and we never sell your personal data. Our fonts are hosted on this website, so no font service receives your data."],"zh":["<ul><li><b>當你電郵給我們：</b>你的姓名、電郵地址、訊息內容，以及你選擇提供的其他資料。</li><li><b>當你在我們的 2027 塔羅牌頁面建立或加入合拍榜：</b>你輸入的名字或暱稱，以及你的結果，包括你的主要五行、陰陽、五行比例及牌。你的出生日期只會在你自己的裝置上用來計算結果，不會傳送給我們，亦不會被儲存。任何持有合拍榜連結的人都可看到榜上的名字、五行及合拍指數；如有需要，請使用暱稱。如你建立自己的合拍榜，表格上有一個選項，決定你加入朋友的合拍榜時，名字旁邊會否顯示通往你合拍榜的連結。該選項預設為已勾選，你可即時或隨時取消。</li><li><b>當你瀏覽本網站：</b>我們的託管服務供應商 GitHub 會自動處理你的 IP 地址、瀏覽器資料等技術資訊，以傳送網頁及維護安全。我們不會接收或儲存這些紀錄。</li><li><b>嵌入內容：</b>部分頁面提供 Spotify 播放器或 YouTube 影片，只會在你選擇載入後才會啟動；YouTube 影片採用其加強私隱模式（youtube-nocookie.com）。載入後，Spotify 或 YouTube（Google）或會按其私隱政策收集資料及設置 Cookie。前往 YouTube、Instagram、TikTok、Pinterest 及 Linktree 的連結會帶你到相關服務，該等服務各有其私隱政策。</li><li><b>當你使用我們的短連結：</b>我們分享的部分連結（以 tr.ee 開頭）由 Linktree 營運。Linktree 會統計點擊次數，並向我們顯示整體數據，例如訪客的大約位置及裝置。Linktree 會按其私隱政策處理該等資料，包括你的 IP 地址。</li><li><b>當你購買解讀：</b>由 Gumroad 負責銷售及收款，並按其私隱政策處理資料。我們不會看到你的付款卡資料，但可看到你的電郵地址、你提供的姓名，以及你所購買的項目。</li></ul>","本網站的頁面不使用任何分析工具、廣告 Cookie 或追蹤像素；我們不在本網站收取任何款項，亦絕不出售你的個人資料。本網站的字型由本網站自行託管，不會向任何字型服務傳送你的資料。"]}),
 ({"en":"4. How we use your data and our lawful basis","zh":"4. 資料用途及法律依據"},{"en":["<ul><li>To reply to your enquiry and to discuss collaborations, projects or guest appearances — our legitimate interests in running Outskirt Kids Lab, or taking steps at your request before entering into an agreement.</li><li>To show the match page you asked us to make, or asked to join — our legitimate interests in providing that feature to the people who choose to use it.</li><li>To keep the website running and secure — our legitimate interests.</li><li>To meet our legal obligations, for example keeping records required by law — legal obligation.</li></ul>"],"zh":["<ul><li>回覆你的查詢，並商討合作、項目或嘉賓邀請——基於我們營運 Outskirt Kids Lab 的正當利益，或應你要求在訂立協議前採取的步驟。</li><li>顯示你要求建立或加入的合拍榜——基於我們向選擇使用此功能的人提供服務的正當利益。</li><li>維持網站運作及安全——基於我們的正當利益。</li><li>履行法律責任，例如保存法例要求的紀錄——基於法律責任。</li></ul>"]}),
 ({"en":"5. Who we share it with","zh":"5. 資料分享對象"},{"en":["We only share personal data with service providers that help us run the lab: Google (Gmail, which hosts our email), GitHub (which hosts this website) and Cloudflare (which runs and stores the match pages, and uses your IP address for a short time to deliver them and limit misuse). If you choose to load the Spotify player or a YouTube video, Spotify or YouTube will receive data directly from your browser. We may also disclose data where the law requires it."],"zh":["我們只會與協助營運本平台的服務供應商分享個人資料：Google（Gmail，託管我們的電郵）、GitHub（託管本網站）及 Cloudflare（運行及儲存合拍榜，並會短暫使用你的 IP 地址以傳送內容及防止濫用）。如你選擇載入 Spotify 播放器或 YouTube 影片，Spotify 或 YouTube 將直接從你的瀏覽器接收資料。在法律要求下，我們亦可能披露資料。"]}),
 ({"en":"6. International transfers","zh":"6. 跨境轉移"},{"en":["Match pages are stored in the European Union. Google, GitHub, Cloudflare and Spotify may process data outside the UK, including in the United States. Where they do, the transfer is protected by UK adequacy regulations (such as the UK Extension to the EU–US Data Privacy Framework) or by approved safeguards such as the UK International Data Transfer Addendum."],"zh":["合拍榜儲存於歐盟境內。Google、GitHub、Cloudflare 及 Spotify 或會在英國境外（包括美國）處理資料。如有此情況，相關轉移受英國充分性規例（例如歐美資料私隱框架的英國延伸）或英國國際資料轉移附錄等認可保障措施保護。"]}),
 ({"en":"7. How long we keep it","zh":"7. 保存期限"},{"en":["We keep emails for as long as we need to deal with your enquiry and for up to two years afterwards, unless we have an ongoing working relationship with you or the law requires us to keep them longer. After that we delete them.","Match pages for 2027 are deleted automatically on 1 January 2028. Before then, you can delete your own page, or take yourself off a friend’s page, using the buttons on that page. The person who made a page can also remove anyone from it. If you can’t do it yourself, email us and we will."],"zh":["我們會在處理你的查詢所需期間保存電郵，並於其後最多保存兩年；除非我們與你有持續的合作關係，或法律要求保存更長時間。期限屆滿後，我們會將其刪除。","2027 年的合拍榜會於 2028 年 1 月 1 日自動刪除。在此之前，你可使用頁面上的按鈕刪除自己的合拍榜，或退出朋友的合拍榜；建立合拍榜的人亦可移除榜上任何人。如你無法自行處理，請電郵給我們，我們會代你刪除。"]}),
 ({"en":"8. Your rights","zh":"8. 你的權利"},{"en":[f"Under UK data protection law you have the right to access your personal data, to have it corrected or erased, to restrict or object to how we use it, and to data portability. To use any of these rights, email {M}. We will reply within one month.","If you are unhappy with how we handle your data, please tell us first. You also have the right to complain to the Information Commissioner's Office (ICO) at <a href=\"https://ico.org.uk/make-a-complaint/\" target=\"_blank\" rel=\"noopener\">ico.org.uk</a> or on 0303 123 1113."],"zh":[f"根據英國資料保護法，你有權查閱你的個人資料、要求更正或刪除、限制或反對我們使用你的資料，以及要求資料可攜。如欲行使上述權利，請電郵至 {M}，我們會於一個月內回覆。","如你不滿意我們處理資料的方式，請先告知我們。你亦有權向英國資訊專員辦公室（ICO）投訴：<a href=\"https://ico.org.uk/make-a-complaint/\" target=\"_blank\" rel=\"noopener\">ico.org.uk</a>，電話 0303 123 1113。"]}),
 ({"en":"9. Cookies","zh":"9. Cookie"},{"en":["This website does not set any cookies of its own. If you make or join a match page, your browser keeps a small record on your device so that you can manage or leave it later. Clearing your browser’s site data removes that record. The Spotify player and YouTube videos only load after you click to load them; Spotify or YouTube may then set their own cookies. You can control or delete cookies at any time in your browser settings."],"zh":["本網站本身不會設置任何 Cookie。如你建立或加入合拍榜，你的瀏覽器會在裝置上保存一小段紀錄，讓你日後可管理或退出；清除瀏覽器的網站資料即可移除該紀錄。Spotify 播放器及 YouTube 影片只會在你點擊載入後才會啟動，其後 Spotify 或 YouTube 或會設置其 Cookie。你可隨時在瀏覽器設定中管理或刪除 Cookie。"]}),
 ({"en":"10. Children","zh":"10. 兒童"},{"en":[f"This website is not aimed at children under 13. If you believe a child has sent us personal data, please contact {M} and we will delete it."],"zh":[f"本網站並非以 13 歲以下兒童為對象。如你相信有兒童向我們提供了個人資料，請聯絡 {M}，我們會將其刪除。"]}),
 ({"en":"11. Changes to this policy","zh":"11. 政策更新"},{"en":["We may update this policy from time to time, for example when we add a new project or service. The date at the top shows when it was last changed."],"zh":["我們可能不時更新本政策，例如新增項目或服務時。頁首日期為最後更新日期。"]}),
]
TERMS=[
 ({"en":"1. About these terms","zh":"1. 關於本條款"},{"en":[f"These terms apply to your use of this website, which is run by Kelwyn Chim, trading as Outskirt Kids Lab, in London, United Kingdom (“we”, “us”, “our”). By using the website you agree to these terms. If you do not agree, please do not use the website. Contact: {M}."],"zh":[f"本條款適用於你使用本網站。本網站由 Kelwyn Chim 以 Outskirt Kids Lab 名義於英國倫敦營運（下稱「我們」）。使用本網站即表示你同意本條款；如不同意，請勿使用本網站。聯絡電郵：{M}。"]}),
 ({"en":"2. Using the website","zh":"2. 使用本網站"},{"en":["The website is free to use. We may update, change, suspend or withdraw any part of it at any time, and we do not guarantee that it will always be available or free from errors.","You must not misuse the website: for example, by introducing viruses or other harmful code, trying to gain unauthorised access to it, or using it for any unlawful purpose."],"zh":["本網站可免費使用。我們可隨時更新、更改、暫停或撤回網站任何部分，亦不保證網站會一直可用或沒有錯誤。","你不得濫用本網站，例如植入病毒或其他有害程式、試圖未經授權存取網站，或將網站用於任何違法用途。"]}),
 ({"en":"3. Our content and brand","zh":"3. 我們的內容及品牌"},{"en":["Unless stated otherwise, the content on this website — including text, images, the Outskirt Kids Lab name, the OKL star and wordmark — is owned by or licensed to us. You are welcome to view it and to share links to it, but you may not copy, adapt or use it for commercial purposes without our written permission.","Other names and marks shown on this website (such as YouTube, Spotify, Instagram, TikTok, Pinterest and Linktree) belong to their respective owners."],"zh":["除另有說明外，本網站內容——包括文字、圖像、Outskirt Kids Lab 名稱、OKL 星形標誌及字標——均由我們擁有或獲授權使用。歡迎你瀏覽及分享連結，但未經我們書面許可，不得複製、改編或作商業用途。","本網站所示的其他名稱及標記（例如 YouTube、Spotify、Instagram、TikTok、Pinterest 及 Linktree）屬其各自擁有人所有。"]}),
 ({"en":"4. Information only — including tarot content","zh":"4. 內容僅供參考——包括塔羅內容"},{"en":["The content on this website and in our projects is for general information, entertainment and reflection only. In particular, Daily Reset Tarot readings and forecasts are offered for entertainment and personal reflection; they are not professional advice of any kind, including medical, psychological, legal or financial advice, and you should not rely on them to make important decisions."],"zh":["本網站及各項目的內容僅供一般參考、娛樂及自我反思之用。特別是 Daily Reset Tarot 的塔羅解讀及預測，僅作娛樂及個人反思用途，並不構成任何專業意見（包括醫療、心理、法律或財務意見），你不應依賴其作出重要決定。"]}),
 ({"en":"5. Links and embedded content","zh":"5. 連結及嵌入內容"},{"en":["This website links to, and may embed content from, third-party services. We have no control over those services and are not responsible for their content, availability or privacy practices. Your use of them is governed by their own terms."],"zh":["本網站載有第三方服務的連結，亦可能嵌入其內容。我們無法控制該等服務，亦不對其內容、可用性或私隱做法負責。你使用該等服務時，須受其條款約束。"]}),
 ({"en":"6. Messages and ideas you send us","zh":"6. 你寄給我們的訊息及構想"},{"en":["When you contact us, please do not send anything confidential unless we have agreed to keep it confidential in writing. We will handle your personal data as described in our <a href=\"privacy.html\">Privacy policy</a>."],"zh":["聯絡我們時，除非我們已以書面同意保密，否則請勿傳送任何機密資料。我們會按<a href=\"privacy.html\">私隱政策</a>處理你的個人資料。"]}),
 ({"en":"7. Our responsibility to you","zh":"7. 我們的責任"},{"en":["Nothing in these terms excludes or limits our liability for death or personal injury caused by our negligence, for fraud or fraudulent misrepresentation, or for anything else that cannot be excluded or limited under the law of England and Wales. Nothing in these terms affects your statutory rights as a consumer.","Subject to that, because the website is provided free of charge for general information, we are not liable for any loss or damage arising from your use of, or reliance on, the website or its content. If you use the website for business purposes, we are not liable for any loss of profit, sales, business, revenue, goodwill or data, or for any indirect or consequential loss."],"zh":["本條款不排除或限制我們因疏忽導致死亡或人身傷害、欺詐或欺詐性失實陳述，或其他根據英格蘭及威爾斯法律不得排除或限制的責任。本條款不影響你作為消費者的法定權利。","在上述前提下，由於本網站為免費提供的一般資訊，對於你使用或依賴本網站或其內容而引致的任何損失或損害，我們概不負責。如你將本網站用於商業用途，我們不對任何利潤、銷售、業務、收入、商譽或資料的損失，或任何間接或相應損失負責。"]}),
 ({"en":"8. Changes to these terms","zh":"8. 條款更新"},{"en":["We may update these terms from time to time. The date at the top shows when they were last changed. Please check this page when you use the website."],"zh":["我們可能不時更新本條款，頁首日期為最後更新日期。請在使用本網站時查閱本頁。"]}),
 ({"en":"9. Governing law","zh":"9. 管轄法律"},{"en":["These terms are governed by the law of England and Wales. The courts of England and Wales have non-exclusive jurisdiction over any dispute. If you live in Scotland or Northern Ireland, you may also bring proceedings in your local courts."],"zh":["本條款受英格蘭及威爾斯法律管轄。英格蘭及威爾斯法院對任何爭議具非專屬管轄權。如你居於蘇格蘭或北愛爾蘭，亦可在當地法院提出訴訟。"]}),
 ({"en":"10. Contact","zh":"10. 聯絡我們"},{"en":[f"Questions about these terms? Email {M}."],"zh":[f"如對本條款有任何疑問，請電郵至 {M}。"]}),
]
C['en']['terms.html']=("Terms of use — Outskirt Kids Lab","Terms of use for the Outskirt Kids Lab website.","",lambda L:legal_page(L,"Terms of use","使用條款",TERMS))
C['zh']['terms.html']=("使用條款 — Outskirt Kids Lab","Outskirt Kids Lab 網站使用條款。","",lambda L:legal_page(L,"Terms of use","使用條款",TERMS))
C['en']['privacy.html']=("Privacy policy — Outskirt Kids Lab","How Outskirt Kids Lab handles your personal data.","",lambda L:legal_page(L,"Privacy policy","私隱政策",PRIVACY))
C['zh']['privacy.html']=("私隱政策 — Outskirt Kids Lab","Outskirt Kids Lab 如何處理你的個人資料。","",lambda L:legal_page(L,"Privacy policy","私隱政策",PRIVACY))

for L in ('en','zh'):
    d=ROOT if L=='en' else os.path.join(ROOT,'zh'); os.makedirs(d,exist_ok=True)
    for p in PAGES:
        title,desc,cur,body=C[L][p]
        open(os.path.join(d,p),'w').write(head(L,p,title,desc,cur)+body(L)+foot(L))
# splash (index.html): yellow, just the star; tap to zoom into home.html
def splash(L):
    r="" if L=="en" else "../"
    lang=S[L]["lang"]
    label="Outskirt Kids Lab — tap the star to enter" if L=="en" else "Outskirt Kids Lab — 點擊星星進入"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Outskirt Kids Lab — Made on the outskirts.</title>
<meta name="description" content="An independent London project hub. Made on the outskirts.">
<meta property="og:title" content="Outskirt Kids Lab — Made on the outskirts.">
<meta property="og:description" content="An independent London project hub. Made on the outskirts.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{"" if L=="en" else "zh/"}">
<meta property="og:image" content="{SITE}/assets/img/social.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f9e800">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="{r}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="prefetch" href="home.html">
<link rel="stylesheet" href="{r}assets/css/okl.css?v={V}">
</head>
<body class="splash" data-root="{r}" data-next="home.html">
<canvas class="grain" id="grain" aria-hidden="true"></canvas>
<a class="splash__star" id="splash-go" href="home.html" aria-label="{label}">{star_block(label)}</a>
<div class="splash__fade" id="splash-fade" aria-hidden="true"></div>
<script src="{r}assets/js/config.js?v={V}"></script>
<script src="{r}assets/js/site.js?v={V}"></script>
</body>
</html>
'''
for L in ('en','zh'):
    d=ROOT if L=='en' else os.path.join(ROOT,'zh')
    open(os.path.join(d,'index.html'),'w').write(splash(L))
# 404 (root, English, absolute asset paths)
nf=head('en','home.html',"Lost on the outskirts — Outskirt Kids Lab","Page not found.","").replace('href="assets/','href="/assets/').replace('src="assets/','src="/assets/').replace('data-root=""','data-root="/"')
nf=nf.replace('href="home.html','href="/home.html').replace('href="podcast.html','href="/podcast.html').replace('href="daily-reset-tarot.html','href="/daily-reset-tarot.html').replace('href="contact.html','href="/contact.html').replace('href="zh/home.html','href="/zh/home.html')
ff=_re.sub(r'(href|src)="(?!/|https?:|mailto:|#)',r'\1="/',foot('en'))
open(os.path.join(ROOT,'404.html'),'w').write(nf+'<div class="wrap hero"><p class="code">Error 404</p><h1>Lost on<br>the outskirts.</h1><p class="lead">This page doesn\'t exist (yet).</p><div class="hero__cta"><a class="btn btn--yellow" href="/home.html">Back to the hub</a></div></div>\n'+ff)
print("built")
