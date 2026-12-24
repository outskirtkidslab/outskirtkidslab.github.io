(function () {
  var C = window.OKL || {};
  var L = (document.documentElement.lang || "en").toLowerCase().indexOf("zh") === 0 ? "zh" : "en";
  var root = document.body.getAttribute("data-root") || "";
  var zh = L === "zh";
  var t = function (v) { return v && typeof v === "object" ? (v[L] || v.en || "") : (v || ""); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); };
  var T = {
    en: { next: "Next experiment", nextBody: 'Something new is on the bench. Got an idea? <a href="contact.html">Tell us.</a>',
          listenOn: "Listen on", soonOn: "Soon on", contact: "Contact",
          epTitle: "First episode lands soon.", epBody: "Follow on your podcast app and it will show up the day it drops.", ep: "Episode 01" },
    zh: { next: "下一個實驗", nextBody: '新項目正在籌備中。有好構想？<a href="contact.html">告訴我們。</a>',
          listenOn: "收聽：", soonOn: "即將登陸", contact: "聯絡",
          epTitle: "第一集即將推出。", epBody: "在你的 Podcast 應用程式追蹤，推出後即可收聽。", ep: "第一集" }
  }[L];
  var stickerClass = function (st) {
    st = (st || "").toUpperCase();
    if (st === "LIVE") return "sticker sticker--live";
    if (st === "SOLD OUT" || st === "ARCHIVED") return "sticker sticker--plain";
    return "sticker";
  };
  var mailto = "mailto:" + (C.contactEmail || "") + "?subject=" + encodeURIComponent("Outskirt Kids Lab");

  /* every "Get in touch" button with data-mail opens the email app */
  Array.prototype.forEach.call(document.querySelectorAll("[data-mail]"), function (a) { a.href = mailto; });
  Array.prototype.forEach.call(document.querySelectorAll("[data-email-text]"), function (el) { el.textContent = C.contactEmail || ""; });

  /* project cards */
  var cards = document.getElementById("project-cards");
  if (cards && C.projects) {
    var html = C.projects.map(function (p) {
      var href = p.page || p.url, tag = href ? "a" : "div";   /* a closed project with nowhere to go is a plain card */
      return '<' + tag + ' class="card' + (href ? '' : ' card--closed') + '"' + (href ? ' href="' + esc(href) + '"' + (p.url && !p.page ? ' target="_blank" rel="noopener"' : '') : '') + '>' +
        (p.cover ? '<div class="card__media card__media--photo"><img src="' + root + esc(p.cover) + '" alt="" loading="lazy"></div>' : '<div class="card__media"><img src="' + root + 'assets/img/okl-star.svg" alt=""></div>') +
        '<div class="card__body"><span class="code muted">' + esc(p.code) + ' · ' + esc(t(p.kind)) + '</span>' +
        '<h3>' + (p.spoiler ? '<span class="spoiler" aria-hidden="true">' + esc(t(p.name)) + '</span><span class="sr-only">' + (L === "zh" ? "名稱即將公布" : "Name to be revealed") + '</span>' : esc(t(p.name))) + '</h3><p>' + esc(t(p.pitch)) + '</p></div>' +
        '<span class="' + stickerClass(p.status) + '">' + esc(p.status) + '</span></' + tag + '>';
    }).join("");
    var nextNo = C.projects.reduce(function (m, p) { var n = parseInt(String(p.code).replace(/\D/g, ""), 10); return isNaN(n) ? m : Math.max(m, n); }, -1) + 1;
    html += '<div class="card card--placeholder"><span class="code muted">OKL/EXP-' +
      String(nextNo).padStart(3, "0") + '</span><h3>' + T.next + '</h3>' +
      '<p class="muted">' + T.nextBody + '</p></div>';
    cards.innerHTML = html;
  }

  /* lab log */
  var log = document.getElementById("lab-log");
  if (log && C.projects) {
    log.innerHTML = C.projects.slice().sort(function (a, b) { return a.code < b.code ? -1 : 1; }).map(function (p) {
      return '<tr><td class="code">' + esc(p.code) + '</td><td class="name">' + ((p.page || p.url) ? '<a href="' + esc(p.page || p.url) + '"' + (p.url && !p.page ? ' target="_blank" rel="noopener"' : '') + '>' : '<span>') + (p.spoiler ? '<span class="spoiler" aria-hidden="true">' + esc(t(p.name)) + '</span>' : esc(t(p.name))) + ((p.page || p.url) ? '</a>' : '</span>') + '</td>' +
        '<td class="code">' + esc(t(p.kind)) + '</td><td><span class="' + stickerClass(p.status) + '">' + esc(p.status) + '</span></td>' +
        '<td class="code muted">' + esc(p.date || "—") + '</td></tr>';
    }).join("");
  }

  /* socials (footer + contact page) */
  var socialLinks = function () {
    var s = C.social || {}, out = [];
    if (s.instagram) out.push('<a href="' + esc(s.instagram) + '" target="_blank" rel="noopener">Instagram ↗</a>');
    if (s.linkedin) out.push('<a href="' + esc(s.linkedin) + '" target="_blank" rel="noopener">LinkedIn ↗</a>');
    if (s.youtube) out.push('<a href="' + esc(s.youtube) + '" target="_blank" rel="noopener">YouTube ↗</a>');
    return out;
  };
  var soc = document.getElementById("socials");
  if (soc) soc.innerHTML = socialLinks().join(" · ");
  var soc2 = document.getElementById("contact-socials");
  if (soc2) { var l = socialLinks(); soc2.innerHTML = l.join(""); if (!l.length) soc2.style.display = "none"; }

  /* podcast: player + listen-on tags */
  var player = document.getElementById("player");
  if (player && C.podcast) {
    var id = (C.podcast.spotifyShowId || "").trim();
    if (id) {
      player.className = "player player--consent";
      player.setAttribute("data-embed", "https://open.spotify.com/embed/show/" + encodeURIComponent(id) + "?utm_source=generator");
      player.innerHTML = '<button class="btn btn--yellow" type="button">' + (zh ? "載入 Spotify 播放器" : "Load the Spotify player") + '</button><p class="code muted">' + (zh ? "載入後 Spotify 或會設置 Cookie，詳見" : "Spotify may set cookies once loaded — see our") + ' <a href="privacy.html">' + (zh ? "私隱政策" : "Privacy policy") + '</a></p>';
    } else if (false) {
      player.innerHTML = '<iframe title="Spotify" src="https://open.spotify.com/embed/show/' + encodeURIComponent(id) +
        '?utm_source=generator" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>';
    } else {
      player.className = "player player--soon";
      player.innerHTML = '<img src="' + root + 'assets/img/okl-star.svg" alt=""><div><span class="code muted">' + T.ep + '</span>' +
        '<h3>' + T.epTitle + '</h3><p class="muted" style="margin:6px 0 0">' + T.epBody + '</p></div>';
    }
  }
  var listen = document.getElementById("listen");
  if (listen && C.podcast && C.podcast.platforms) {
    listen.innerHTML = C.podcast.platforms.map(function (pl) {
      return pl.url
        ? '<a href="' + esc(pl.url) + '" target="_blank" rel="noopener"><small>' + T.listenOn + '</small>' + esc(pl.name) + ' ↗</a>'
        : '<span><small>' + T.soonOn + '</small>' + esc(pl.name) + '</span>';
    }).join("");
  }

  /* tarot: main buttons in the ticket + full platform list */
  if (C.tarot && C.tarot.links) {
    var tl = document.getElementById("tarot-links");
    if (tl) {
      tl.innerHTML = C.tarot.links.filter(function (x) { return x.main; }).map(function (x, i) {
        return '<a class="btn"' + (i === 0 ? ' style="background:#1a1a1a;color:#f3f0e8"' : '') + ' href="' + esc(x.url) + '" target="_blank" rel="noopener">' + esc(t(x.label)) + ' ↗</a>';
      }).join("");
    }
    var tp = document.getElementById("tarot-platforms");
    if (tp) {
      tp.innerHTML = C.tarot.links.map(function (x) {
        return '<a class="linkbtn" href="' + esc(x.url) + '" target="_blank" rel="noopener"><small>' + esc(x.platform) + '</small><span>' + esc(t(x.label)) + '</span><b aria-hidden="true">↗</b></a>';
      }).join("") + (C.tarot.linktree ? '<a class="linkbtn linkbtn--ghost" href="' + esc(C.tarot.linktree) + '" target="_blank" rel="noopener"><small>Linktree</small><span>' + (L === "zh" ? "所有連結" : "All links") + '</span><b aria-hidden="true">↗</b></a>' : "");
    }
  }

  var y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();
})();

/* ---- home hero: spinnable star + animated film grain ---- */
(function () {
  var box = document.getElementById("hero-star"), rot = document.getElementById("hero-star-rot");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (box && rot) {
    var angle = 0, vel = reduce ? 0 : 0.25, dragging = false, last = null, lastT = 0, hover = null;
    var center = function () { var r = rot.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; };
    var ang = function (e) { var c = center(); return Math.atan2(e.clientY - c.y, e.clientX - c.x) * 180 / Math.PI; };
    var norm = function (d) { while (d > 180) d -= 360; while (d < -180) d += 360; return d; };
    var downX = 0, downY = 0, moved = 0, zooming = false;
    box.addEventListener("pointerdown", function (e) { if (zooming) return; dragging = true; last = ang(e); lastT = performance.now(); vel = 0; downX = e.clientX; downY = e.clientY; moved = 0; box.setPointerCapture(e.pointerId); });
    box.addEventListener("pointermove", function (e) { if (dragging) moved = Math.max(moved, Math.abs(e.clientX - downX) + Math.abs(e.clientY - downY)); });
    /* splash: a tap (not a drag) on the star zooms into the main page */
    var go = document.getElementById("splash-go");
    var enter = function () {
      if (zooming) return; zooming = true;
      var next = document.body.getAttribute("data-next") || "home.html";
      if (reduce) { location.href = next; return; }
      document.body.classList.add("is-zooming");
      setTimeout(function () { document.body.classList.add("is-leaving"); }, 820);
      setTimeout(function () { location.href = next; }, 1050);
    };
    if (go) {
      go.addEventListener("click", function (e) { e.preventDefault(); if (moved < 8) enter(); });
      go.addEventListener("keydown", function (e) { if (e.key === " ") { e.preventDefault(); enter(); } });
      window.addEventListener("pageshow", function (e) { if (e.persisted) { zooming = false; document.body.classList.remove("is-zooming", "is-leaving"); } });
    }
    box.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      var a = ang(e), d = norm(a - last), now = performance.now();
      angle += d; vel = d / Math.max(1, now - lastT) * 16; last = a; lastT = now;
    });
    var up = function () { dragging = false; };
    box.addEventListener("pointerup", up); box.addEventListener("pointercancel", up);
    /* moving the cursor across the hero nudges the star (desktop) */
    var hero = box.closest(".hero-home") || document;
    hero.addEventListener("pointermove", function (e) {
      if (dragging || e.pointerType !== "mouse") return;
      if (hover !== null) vel += (e.clientX - hover) * 0.02;
      hover = e.clientX;
    });
    hero.addEventListener("pointerleave", function () { hover = null; });
    var idle = reduce ? 0 : 0.25;
    (function tick() {
      if (!dragging && !zooming) { vel += (idle - vel) * 0.03; angle += vel; }
      vel = Math.max(-40, Math.min(40, vel));
      rot.style.transform = "rotate(" + angle.toFixed(2) + "deg)";
      window.OKLstarAngle = angle;
      requestAnimationFrame(tick);
    })();
  }
  var cv = document.getElementById("grain");
  if (cv) {
    var S = 160, frames = [], ctx = cv.getContext("2d");
    var make = function () {
      var c = document.createElement("canvas"); c.width = c.height = S;
      var x = c.getContext("2d"), img = x.createImageData(S, S), d = img.data;
      for (var i = 0; i < d.length; i += 4) { var v = Math.random() * 255 | 0; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255; }
      x.putImageData(img, 0, 0); return c;
    };
    for (var k = 0; k < 6; k++) frames.push(make());
    var fit = function () { var r = cv.getBoundingClientRect(); cv.width = Math.ceil(r.width / 2); cv.height = Math.ceil(r.height / 2); };
    fit(); window.addEventListener("resize", fit);
    var f = 0, lastDraw = 0;
    var draw = function (t) {
      if (t - lastDraw > 90) {
        ctx.fillStyle = ctx.createPattern(frames[f++ % frames.length], "repeat");
        ctx.fillRect(0, 0, cv.width, cv.height); lastDraw = t;
      }
      if (!reduce) requestAnimationFrame(draw);
    };
    reduce ? draw(1000) : requestAnimationFrame(draw);
  }

  /* click-to-load embeds (no third-party cookies until the visitor opts in) */
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".player--consent button");
    if (!b) return;
    var box = b.closest(".player--consent");
    var f = document.createElement("iframe");
    f.src = box.getAttribute("data-embed");
    f.title = box.getAttribute("data-title") || "Spotify";
    f.allow = "autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture";
    var vid = box.classList.contains("player--video");
    if (vid) f.setAttribute("allowfullscreen", "");
    box.className = "player" + (vid ? " player--video" : ""); box.innerHTML = ""; box.appendChild(f);
  });
})();

/* ---- mobile menu ---- */
(function () {
  var bar = document.querySelector(".bar"), btn = bar && bar.querySelector(".menu-btn");
  if (!btn) return;
  var set = function (open) { bar.classList.toggle("is-open", open); btn.setAttribute("aria-expanded", open ? "true" : "false"); };
  btn.addEventListener("click", function () { set(!bar.classList.contains("is-open")); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") set(false); });
  document.addEventListener("click", function (e) { if (!bar.contains(e.target)) set(false); });
})();

/* ---- copy email ---- */
(function () {
  Array.prototype.forEach.call(document.querySelectorAll("[data-copy]"), function (b) {
    var label = b.textContent;
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-copy"), done = function () { b.textContent = b.getAttribute("data-done"); setTimeout(function () { b.textContent = label; }, 1800); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(v).then(done, fallback); else fallback();
      function fallback() { var t = document.createElement("textarea"); t.value = v; t.style.position = "fixed"; t.style.opacity = "0"; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); done(); } catch (e) {} t.remove(); }
    });
  });
})();

/* ---- lightbox (sofar. archive) ---- */
(function () {
  var box = document.getElementById("lightbox");
  if (!box || !box.showModal) return;
  var img = box.querySelector("img"), cap = box.querySelector("p");
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".sf-shot");
    if (b) { img.src = b.getAttribute("data-full"); img.alt = b.getAttribute("data-cap") || ""; cap.textContent = b.getAttribute("data-cap") || ""; box.showModal(); return; }
    if (e.target === box || (e.target.closest && e.target.closest(".lightbox__close"))) box.close();
  });
})();

/* ---- sofar. timeline library ---- */
(function () {
  var track = document.getElementById("tl-track"), det = document.getElementById("tl-detail"), raw = document.getElementById("tl-data");
  if (!track || !det || !raw) return;
  var D = JSON.parse(raw.textContent), nodes = [].slice.call(track.querySelectorAll(".tl-node")), cur = -1;
  var zh = document.documentElement.lang.indexOf("zh") === 0;
  var $ = function (s) { return det.querySelector(s); };
  var count = document.getElementById("tl-count");
  var visible = function () { return nodes.filter(function (n) { return !n.hidden; }); };
  function show(i, scroll) {
    if (i === cur) return;
    var d = D[i]; cur = i;
    nodes.forEach(function (n) { n.classList.toggle("is-active", +n.dataset.i === i); });
    det.classList.add("is-swap");
    setTimeout(function () {
      var m = $(".tl-detail__media"), im = m.querySelector("img"), th = $(".tl-detail__thumbs"), cp = $(".tl-detail__cap");
      var pick = function (k) {
        var g = d.gallery[k]; m.dataset.full = g.full; m.dataset.cap = d.label + " · " + g.cap; im.src = g.full; im.alt = g.cap;
        cp.textContent = d.gallery.length > 1 ? g.cap : "";
        [].forEach.call(th.children, function (b, x) { b.classList.toggle("is-on", x === k); });
      };
      th.innerHTML = d.gallery.length > 1 ? d.gallery.map(function (g, k) { return '<button type="button" aria-label="' + g.cap.replace(/"/g, "&quot;") + '"><img src="' + g.img + '" alt=""></button>'; }).join("") : "";
      [].forEach.call(th.children, function (b, k) { b.addEventListener("click", function () { pick(k); }); });
      pick(0);
      $(".tl-detail__meta").textContent = [d.kindName, d.label !== d.kindName ? d.label : "", d.approx ? "" : d.date].filter(Boolean).join(" · ");
      $(".tl-detail__title").textContent = d.title;
      $(".tl-detail__alt").textContent = d.alt || "";
      $(".tl-detail__fmt").textContent = d.fmt || "";
      $(".tl-detail__note").textContent = d.note || "";
      $(".tl-detail__status").innerHTML = d.status ? '<span class="sticker sticker--plain">' + d.status + "</span>" : "";
      $(".tl-detail__approx").hidden = !d.approx;
      var esc2 = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
      $(".tl-detail__videos").innerHTML = (d.videos || []).map(function (v) {
        return '<div class="tl-video"><p class="code">' + esc2(v.title) + '</p><div class="player player--consent player--video" data-embed="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(v.id) + '?rel=0" data-title="' + esc2(v.title) + '">' +
          '<button class="btn btn--yellow" type="button">' + (zh ? "載入影片" : "Load the video") + '</button>' +
          '<p class="code muted">' + (zh ? "載入後 YouTube 或會設置 Cookie，詳見" : "YouTube may set cookies once loaded — see our") + ' <a href="privacy.html">' + (zh ? "私隱政策" : "Privacy policy") + '</a> · <a href="https://www.youtube.com/watch?v=' + encodeURIComponent(v.id) + '" target="_blank" rel="noopener">' + (zh ? "在 YouTube 觀看 ↗" : "Watch on YouTube ↗") + '</a></p></div></div>';
      }).join("") + (d.links || []).map(function (l) { var ext = l.url.charAt(0) !== "#"; return '<a class="btn' + (ext ? '' : ' btn--yellow') + '" href="' + esc2(l.url) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + esc2(l.title) + (ext ? ' ↗' : '') + '</a>'; }).join("");
      det.classList.remove("is-swap");
    }, 160);
    var v = visible(), pos = v.indexOf(nodes[i]) + 1;
    if (count) count.textContent = String(pos).padStart(2, "0") + " / " + String(v.length).padStart(2, "0");
    if (scroll !== false) { var n = nodes[i]; track.scrollTo({ left: n.offsetLeft - track.clientWidth / 2 + n.offsetWidth / 2, behavior: "smooth" }); }
  }
  function step(dir) {
    var v = visible(), k = v.indexOf(nodes[cur]);
    var nx = v[Math.max(0, Math.min(v.length - 1, k + dir))]; if (nx) show(+nx.dataset.i);
  }
  nodes.forEach(function (n) { n.querySelector("button").addEventListener("click", function () { if (!moved) show(+n.dataset.i); }); });
  det.parentNode.querySelector(".tl-arrow--prev").addEventListener("click", function () { step(-1); });
  det.parentNode.querySelector(".tl-arrow--next").addEventListener("click", function () { step(1); });
  track.addEventListener("keydown", function (e) {
    if (e.key === "ArrowRight") { e.preventDefault(); step(1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); step(-1); }
  });
  /* filters */
  [].forEach.call(document.querySelectorAll(".chip[data-filter]"), function (c) {
    c.addEventListener("click", function () {
      [].forEach.call(document.querySelectorAll(".chip[data-filter]"), function (x) { x.classList.toggle("is-on", x === c); });
      var f = c.dataset.filter;
      nodes.forEach(function (n) { n.hidden = !(f === "all" || n.dataset.kind === f); });
      var v = visible(); if (!v.length) return;
      if (nodes[cur].hidden) { cur = -1; show(+v[0].dataset.i); } else { var c0 = cur; cur = -1; show(c0); }
    });
  });
  /* jump to year */
  [].forEach.call(document.querySelectorAll(".chip[data-era]"), function (c) {
    c.addEventListener("click", function () {
      var t = visible().filter(function (n) { return n.dataset.era === c.dataset.era; })[0];
      if (!t) { [].forEach.call(document.querySelectorAll(".chip[data-filter]"), function (x) { if (x.dataset.filter === "all") x.click(); }); t = nodes.filter(function (n) { return n.dataset.era === c.dataset.era; })[0]; }
      if (t) show(+t.dataset.i);
    });
  });
  /* drag to scroll */
  var down = false, moved = false, sx = 0, sl = 0;
  track.addEventListener("pointerdown", function (e) { if (e.pointerType !== "mouse") return; down = true; moved = false; sx = e.clientX; sl = track.scrollLeft; });
  window.addEventListener("pointermove", function (e) { if (!down) return; var dx = e.clientX - sx; if (Math.abs(dx) > 5) { moved = true; track.classList.add("is-drag"); } track.scrollLeft = sl - dx; });
  window.addEventListener("pointerup", function () { if (!down) return; down = false; track.classList.remove("is-drag"); setTimeout(function () { moved = false; }, 0); });
  var setW = function () { track.style.setProperty("--tl-w", track.scrollWidth + "px"); };
  window.addEventListener("resize", setW); setW();
  show(0, false);
})();

/* ---- sofar. Sinking reader (zh / en) ---- */
(function () {
  var dlg = document.getElementById("reader"), raw = document.getElementById("sk-data");
  if (!dlg || !raw || !dlg.showModal) return;
  var S = JSON.parse(raw.textContent), cur = 0;
  var lang = (document.documentElement.lang || "en").indexOf("zh") === 0 ? "zh" : "en";
  var $ = function (q) { return dlg.querySelector(q); };
  function render() {
    var st = S[cur];
    $(".reader__meta").textContent = (lang === "zh" ? "沈沒 · 第" + (cur + 1) + "篇 · " : "Sinking · No. " + (cur + 1) + " · ") + st.posted[lang];
    $(".reader__title").textContent = lang === "zh" ? "《" + st.title.zh + "》" : st.title.en;
    $(".reader__note").textContent = st.note ? (lang === "zh" ? "內容提及自傷及死亡。" : "This story mentions self-harm and death.") : "";
    var box = $(".reader__text"); box.innerHTML = ""; box.lang = lang === "zh" ? "zh-Hant" : "en";
    st[lang].split(/\n\n+/).forEach(function (para) {
      var p = document.createElement("p");
      para.split("\n").forEach(function (line, i) { if (i) p.appendChild(document.createElement("br")); p.appendChild(document.createTextNode(line)); });
      box.appendChild(p);
    });
    $(".reader__tr").hidden = lang !== "en";
    [].forEach.call(dlg.querySelectorAll("[data-rl]"), function (b) { b.classList.toggle("is-on", b.dataset.rl === lang); });
    dlg.scrollTop = 0;
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-story]");
    if (b) { cur = +b.dataset.story; render(); dlg.showModal(); return; }
    var l = e.target.closest && e.target.closest("[data-rl]");
    if (l && dlg.contains(l)) { lang = l.dataset.rl; render(); return; }
    if (e.target === dlg || (e.target.closest && e.target.closest(".reader__close"))) dlg.close();
  });
})();

/* ---- home hero: project marks orbiting the star ----
   Built from window.OKL.projects: every project with a `mark` orbits.
   The orbit rides the star's own spin (drag or fling the star and the
   projects follow); hovering or focusing a project holds the orbit.  */
(function () {
  var C = window.OKL || {}, stage = document.querySelector(".hero--lockup");
  var star = document.querySelector(".lk-star");
  if (!stage || !star || !C.projects) return;
  var L = (document.documentElement.lang || "en").toLowerCase().indexOf("zh") === 0 ? "zh" : "en";
  var root = document.body.getAttribute("data-root") || "";
  var t = function (v) { return v && typeof v === "object" ? (v[L] || v.en || "") : (v || ""); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); };
  var num = function (p) { var n = parseInt(String(p.code).replace(/\D/g, ""), 10); return isNaN(n) ? 999 : n; };
  var list = C.projects.filter(function (p) { return p.mark; }).sort(function (a, b) { return num(a) - num(b); });
  if (!list.length) return;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var stCls = function (st) { st = (st || "").toUpperCase(); return st === "LIVE" ? "sticker sticker--live" : (st === "SOLD OUT" || st === "ARCHIVED") ? "sticker sticker--plain" : "sticker"; };

  var wrap = document.createElement("nav");
  wrap.className = "orbit";
  wrap.setAttribute("aria-label", L === "zh" ? "項目" : "Projects");
  wrap.innerHTML = list.map(function (p) {
    var isImg = /\.(svg|png)$/i.test(p.mark);
    var name = p.spoiler ? (L === "zh" ? "即將公布" : "To be revealed") : t(p.name);
    var ext = p.url && !p.page;
    return '<a class="sat" href="' + esc(p.page || p.url) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' +
      (isImg ? '<span class="sat__mark" aria-hidden="true" style="-webkit-mask-image:url(\'' + esc(root + p.mark) + '\');mask-image:url(\'' + esc(root + p.mark) + '\')"></span>'
             : '<span class="sat__glyph" aria-hidden="true">' + esc(p.mark) + '</span>') +
      '<span class="sat__tag"><span class="code">' + esc(String(p.code).replace(/^OKL\//, "")) + '</span>' +
      '<span class="sat__name">' + esc(name) + (ext ? ' <span aria-hidden="true">↗</span>' : '') + '</span>' +
      '<span class="' + stCls(p.status) + '">' + esc(p.status) + '</span></span></a>';
  }).join("");
  stage.appendChild(wrap);
  var sats = Array.prototype.slice.call(wrap.children);

  /* geometry: an ellipse around the whole lockup */
  var g = {};
  var measure = function () {
    /* read the star's place from the lockup's viewBox (-10 -40 1843 180; star 0..245 wide,
       centre 122.5,50), not from the star itself, which is mid-animation at load */
    var s = stage.getBoundingClientRect(), lock = stage.querySelector(".lockup").getBoundingClientRect();
    var k = lock.width / 1843, r = { width: 245 * k, left: lock.left + 10 * k, top: lock.top + 40 * k + 50 * k - 122.5 * k, height: 245 * k };
    /* orbit the whole lockup: star and lettering */
    g.cx = lock.left + lock.width / 2 - s.left; g.cy = lock.top + lock.height / 2 - s.top;
    g.rx = Math.min(lock.width * 0.5 + 50, s.width / 2 - 34); g.w = s.width; g.ry = Math.min(s.height * 0.36, 180);
    g.tilt = s.width > 700 ? -0.06 : 0;
    g.sx = r.left + r.width / 2 - s.left; g.sy = r.top + r.height / 2 - s.top;
  };
  measure(); window.addEventListener("resize", measure);

  var phase = -Math.PI / 2, hold = 0, holding = false, lastA = null, t0 = performance.now();
  var easeBack = function (x) { var c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  var setHold = function (v) { holding = v; };
  sats.forEach(function (a) {
    a.addEventListener("pointerenter", function () { setHold(true); });
    a.addEventListener("pointerleave", function () { setHold(false); });
    a.addEventListener("focus", function () { setHold(true); });
    a.addEventListener("blur", function () { setHold(false); });
  });

  var place = function (now) {
    var a = window.OKLstarAngle;
    if (!reduce && typeof a === "number") {
      if (lastA !== null) phase += (a - lastA) * 0.35 * Math.PI / 180 * (1 - hold);
      lastA = a;
    }
    hold += ((holding ? 1 : 0) - hold) * 0.18;
    var ct = Math.cos(g.tilt), stt = Math.sin(g.tilt);
    sats.forEach(function (el, i) {
      var th = phase + i * 2 * Math.PI / sats.length;
      var ex = Math.cos(th) * g.rx, ey = Math.sin(th) * g.ry;
      var x = g.cx + ex * ct - ey * stt, y = g.cy + ex * stt + ey * ct;
      var depth = Math.sin(th);                       /* +1 front, -1 back */
      var sc = 0.72 + 0.28 * (depth + 1) / 2, op = 0.55 + 0.45 * (depth + 1) / 2;
      if (!reduce) {
        var p = Math.max(0, Math.min(1, (now - t0 - 1100 - i * 90) / 600));
        var e = p === 0 ? 0 : easeBack(p);
        x = g.sx + (x - g.sx) * e; y = g.sy + (y - g.sy) * e; sc *= Math.max(0, e);
      }
      if (el.matches(":hover, :focus-visible")) { op = 1; }
      el.style.transform = "translate(" + x.toFixed(1) + "px," + y.toFixed(1) + "px) translate(-50%,-50%) scale(" + sc.toFixed(3) + ")";
      el.style.opacity = op.toFixed(2);
      /* keep the label on screen near the edges */
      el.classList.toggle("sat--r", x > g.w - 170); el.classList.toggle("sat--l", x < 170);
      el.style.zIndex = depth > 0 || el.matches(":hover, :focus-visible") ? 3 : 1;
    });
    if (!reduce) requestAnimationFrame(place);
  };
  reduce ? (place(0), window.addEventListener("resize", function () { place(0); })) : requestAnimationFrame(place);
})();
