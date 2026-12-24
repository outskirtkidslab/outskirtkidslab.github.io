/* =====================================================================
   OUTSKIRT KIDS LAB — site settings
   Edit this file to update projects, links and the podcast.
   Every text has an English (en) and Chinese (zh) version.
   ===================================================================== */

window.OKL = {

  /* "Get in touch" opens the visitor's email app addressed to this */
  contactEmail: "outskirtkidslab@gmail.com",

  /* Social links on the contact page and footer. Leave "" to hide one. */
  social: {
    instagram: "https://www.instagram.com/outskirtkidslab/",
    linkedin: "https://www.linkedin.com/company/outskirtkidslab/",
    youtube: "https://www.youtube.com/channel/UCmNgkxzplsuVH5N-SostthA"
  },

  /* ---------------------------------------------------------------
     PROJECTS — newest first. To add one, copy a { ... } block.
     status: "LIVE" | "BETA" | "SOON" | "SOLD OUT" | "ARCHIVED"
     page:   the project's own page file name (same name in /zh/)
     url:    use instead of page to link somewhere else (opens a new tab)
     mark:   the project's small logo that orbits the star on the home
             page. A one-colour SVG in assets/img/marks/ (any colour: it
             is redrawn in the star's ink), or one or two letters such
             as "?". Leave it out and the project does not orbit.
     --------------------------------------------------------------- */
  projects: [
    {
      code: "OKL/EXP-004",
      kind: { en: "App", zh: "應用" },
      status: "LIVE",
      date: "Dec 2026",
      name: { en: "What does 2027 hold for you?", zh: "你的 2027 年塔羅牌" },
      pitch: {
        en: "Enter your date of birth and the orb draws the one tarot card for your 2027. Share a link and see how your friends match.",
        zh: "輸入出生日期，水晶球為你抽出 2027 年的一張塔羅牌。分享連結，看看朋友與你的契合度。"
      },
      page: "/2027-card/",
      mark: "27",
      cover: "assets/img/projects/2027-card-card.jpg"
    },
    {
      code: "OKL/EXP-001",
      kind: { en: "YouTube", zh: "YouTube" },
      status: "LIVE",
      date: "Dec 2026",
      name: { en: "Daily Reset Tarot", zh: "Daily Reset Tarot" },
      pitch: {
        en: "A daily tarot reading on YouTube, plus a life forecast for the week ahead every Sunday.",
        zh: "YouTube 每日塔羅，逢星期日更有一週生活預測。"
      },
      page: "daily-reset-tarot.html",
      mark: "assets/img/marks/daily-reset-tarot.svg",
      cover: "assets/img/projects/daily-reset-tarot-card.jpg"
    },
    {
      code: "OKL/EXP-003",
      kind: { en: "Shop", zh: "商店" },
      status: "LIVE",
      date: "Dec 2026",
      name: { en: "iffy iffy by OKL", zh: "iffy iffy by OKL" },
      pitch: {
        en: "A card game brand: city playing cards for London and cities across Europe and the US, plus mahjong mats made to look like homeware.",
        zh: "紙牌遊戲品牌：以倫敦及歐美城市為主題的撲克牌，以及設計如家品的麻雀枱布。"
      },
      url: "https://iffyiffyuk.myshopify.com",
      mark: "assets/img/marks/iffy-iffy.svg",
      cover: "assets/img/projects/iffy-iffy-card.jpg"
    },
    {
      code: "OKL/EXP-002",
      kind: { en: "Podcast", zh: "Podcast" },
      status: "SOON",
      date: "2027",
      /* spoiler: the real name is hidden until launch. On launch day set
         spoiler: false and put the real name here (and PODCAST_REVEAL=True in tools/build.py). */
      spoiler: true,
      name: { en: "Xxxx Xxxx Xxxxx", zh: "某某某某某某" },
      pitch: {
        en: "A Cantonese talk show for listeners in Hong Kong and Macau. 0 prep, 0 pressure, 0 anger.",
        zh: "專為香港及澳門聽眾而設的粵語清談節目。0 prep, 0 chur, 0嬲。"
      },
      page: "podcast.html",
      mark: "?"
    },
    {
      code: "OKL/EXP-000",
      kind: { en: "Photo · Film · Media art", zh: "攝影 · 影像 · 媒體藝術" },
      status: "ARCHIVED",
      date: "Feb 2020",
      name: { en: "sofar.", zh: "sofar." },
      pitch: {
        en: "Our first cross-media experiment: eleven chapters across photography, micro-film, interactive media, immersive events and fiction.",
        zh: "我們的第一個跨媒體實驗：十一個章節，橫跨攝影、微電影、互動媒體、沉浸式活動與小說。"
      },
      page: "sofar.html",
      mark: "assets/img/marks/sofar.svg",
      cover: "assets/img/projects/sofar-card.jpg"
    }
  ],

  /* ---------------------------------------------------------------
     PODCAST — spotifyShowId: the part after /show/ in your Spotify
     show link. Leave "" until live. Platform url "" shows as "soon".
     --------------------------------------------------------------- */
  podcast: {
    spotifyShowId: "",
    platforms: [
      { name: "Spotify",        url: "" },
      { name: "Apple Podcasts", url: "" },
      { name: "YouTube",        url: "" },
      { name: "Pocket Casts",   url: "" },
      { name: "Amazon Music",   url: "" }
    ]
  }
};
