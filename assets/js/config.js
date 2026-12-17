/* =====================================================================
   OUTSKIRT KIDS LAB — site settings
   Edit this file to update projects, links and the podcast.
   Every text has an English (en) and Chinese (zh) version.
   ===================================================================== */

window.OKL = {

  /* "Get in touch" opens the visitor's email app addressed to this */
  contactEmail: "kelwync.w@gmail.com",

  /* Social links on the contact page and footer. Leave "" to hide one. */
  social: {
    instagram: "",
    linkedin: "",
    youtube: ""
  },

  /* ---------------------------------------------------------------
     PROJECTS — newest first. To add one, copy a { ... } block.
     status: "LIVE" | "BETA" | "SOON" | "SOLD OUT" | "ARCHIVED"
     page:   the project's own page file name (same name in /zh/)
     url:    use instead of page to link somewhere else (opens a new tab)
     --------------------------------------------------------------- */
  projects: [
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
      cover: "assets/img/projects/daily-reset-tarot-card.jpg"
    },
    {
      code: "OKL/EXP-002",
      kind: { en: "Podcast", zh: "Podcast" },
      status: "SOON",
      date: "2027",
      name: { en: "GenZ City Forum", zh: "GenZ城市論壇" },
      pitch: {
        en: "A Cantonese talk show for listeners in Hong Kong and Macau. 0 prep, 0 pressure, 0 anger.",
        zh: "專為香港及澳門聽眾而設的粵語清談節目。0 prep, 0 chur, 0嬲。"
      },
      page: "podcast.html"
    },
    {
      code: "OKL/EXP-000",
      kind: { en: "Photo · Film", zh: "攝影 · 影像" },
      status: "ARCHIVED",
      date: "Feb 2020",
      name: { en: "sofar.", zh: "sofar." },
      pitch: {
        en: "Our first cross-media experiment, spanning photography, micro-films, short films and post-production.",
        zh: "我們的第一個跨媒體實驗，橫跨攝影、微電影、短片及後期製作。"
      },
      /* no page of its own: "url" opens an outside link in a new tab */
      url: "https://www.instagram.com/sofar_here/",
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
