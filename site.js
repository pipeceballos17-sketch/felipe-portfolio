(function () {
  const root = document.documentElement;
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Language: English is in the HTML, Spanish in data-es ---------- */
  const btn = document.querySelector(".nav__lang");
  const nodes = document.querySelectorAll("[data-es]");
  nodes.forEach((n) => (n.dataset.en = n.textContent));
  function setLang(lang) {
    root.lang = lang;
    nodes.forEach((n) => (n.textContent = n.dataset[lang]));
    btn.textContent = lang === "es" ? "EN" : "ES";
    btn.setAttribute("aria-label", lang === "es" ? "Switch to English" : "Cambiar a español");
  }
  let saved = null;
  try { saved = localStorage.getItem("site-lang"); } catch (e) {}
  if (saved === "es") setLang("es");
  btn.addEventListener("click", () => {
    const next = root.lang === "es" ? "en" : "es";
    setLang(next);
    try { localStorage.setItem("site-lang", next); } catch (e) {}
  });

  /* ---------- The bar becomes a glass pill when the page moves ---------- */
  const nav = document.getElementById("nav");
  const pill = () => nav.classList.toggle("is-pill", scrollY > 40);
  addEventListener("scroll", pill, { passive: true });
  pill();

  /* ---------- About photo: the note writes itself when the photo is in view ---------- */
  const doodle = document.querySelector(".doodle");
  if (doodle) {
    const io = new IntersectionObserver((e) => {
      if (!e[0].isIntersecting) return;
      doodle.classList.add("is-in");
      io.disconnect();
    }, { threshold: 0.45 });
    io.observe(doodle.parentElement);
  }

  /* ---------- Films: silent loops in the page, full size and with sound when opened ---------- */
  const cine = document.getElementById("cine");
  if (cine) {
    const full = cine.querySelector("video");
    const own = { film: full.getAttribute("src"), poster: full.getAttribute("poster") };
    const light = navigator.connection && navigator.connection.saveData;
    const loops = [];
    document.querySelectorAll(".film, .reel__play").forEach((b) => {
      const v = b.querySelector("video");
      const item = { near: false, play: () => {
        if (calm || light || cine.open || !item.near) return;
        if (!v.src) v.src = v.dataset.src;
        v.play().catch(() => {});
      }, stop: () => v.pause() };
      loops.push(item);
      new IntersectionObserver((e) => {
        item.near = e[0].isIntersecting;
        if (item.near) item.play(); else item.stop();
      }, { threshold: 0.2 }).observe(b);
      b.addEventListener("click", () => {
        loops.forEach((l) => l.stop());
        const src = b.dataset.film || own.film;
        if (full.getAttribute("src") !== src) {
          full.poster = b.dataset.poster || own.poster;
          full.src = src;
        }
        cine.setAttribute("aria-label", b.getAttribute("aria-label"));
        cine.showModal();
        root.style.overflow = "hidden";
        full.currentTime = 0;
        full.play().catch(() => {});
      });
    });
    cine.addEventListener("click", (e) => { if (e.target !== full) cine.close(); });
    full.addEventListener("ended", () => { if (!document.fullscreenElement) cine.close(); });
    cine.addEventListener("close", () => {
      full.pause();
      root.style.overflow = "";
      loops.forEach((l) => l.play());
    });
  }

  /* ---------- Shelf: drifts slowly, can be dragged, stops under the cursor ---------- */
  const shelf = document.getElementById("shelf");
  if (shelf) {
    const track = shelf.firstElementChild;
    const own = [...track.children];
    own.forEach((n) => {
      const c = n.cloneNode(true);
      c.tabIndex = -1;
      c.setAttribute("aria-hidden", "true");
      track.appendChild(c);
    });
    let x = 0, v = 0, down = null, moved = 0, hover = false, seen = true, last = 0;
    const loop = () => track.children[own.length].offsetLeft - own[0].offsetLeft;
    const draw = () => {
      const w = loop();
      x = ((x % w) + w) % w;
      track.style.translate = -x + "px 0";
    };
    const tick = (now) => {
      const dt = Math.min(50, now - last);
      last = now;
      if (seen && !down) {
        const base = calm || hover ? 0 : 0.032;
        v += (base - v) * 0.05;
        if (Math.abs(v) > 0.0005) { x += v * dt; draw(); }
      }
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    new IntersectionObserver((e) => (seen = e[0].isIntersecting)).observe(shelf);
    shelf.addEventListener("pointerenter", (e) => (hover = e.pointerType === "mouse"));
    shelf.addEventListener("pointerleave", () => (hover = false));
    shelf.addEventListener("dragstart", (e) => e.preventDefault());
    shelf.addEventListener("pointerdown", (e) => { if (e.button) return; down = { x: e.clientX, t: e.timeStamp }; moved = 0; v = 0; });
    addEventListener("pointermove", (e) => {
      if (!down) return;
      const dx = e.clientX - down.x;
      moved += Math.abs(dx);
      if (moved > 5) shelf.classList.add("is-drag");
      x -= dx;
      v = -dx / Math.max(8, e.timeStamp - down.t);
      down = { x: e.clientX, t: e.timeStamp };
      draw();
    });
    const up = () => { down = null; shelf.classList.remove("is-drag"); };
    addEventListener("pointerup", up);
    addEventListener("pointercancel", up);
    shelf.addEventListener("click", (e) => { if (moved > 5) e.preventDefault(); }, true);
    shelf.addEventListener("focusin", (e) => {
      if (!e.target.matches(":focus-visible")) return;
      hover = true; shelf.scrollLeft = 0; x = e.target.offsetLeft - own[0].offsetLeft; v = 0; draw();
    });
    shelf.addEventListener("focusout", () => (hover = false));
  }

  /* ---------- Filter by discipline ---------- */
  const filters = document.querySelectorAll("[data-filter]");
  const panels = [...document.querySelectorAll(".panel")];
  const count = document.querySelector(".count");
  /* each filter opens with the projects where that discipline comes first */
  const rank = (p, d) => p.dataset.disc.split(" ").indexOf(d);
  filters.forEach((f) =>
    f.addEventListener("click", () => {
      const apply = () => {
        filters.forEach((o) => o.setAttribute("aria-pressed", String(o === f)));
        const shown = [];
        const d = f.dataset.filter;
        const order = d === "all" ? panels : [...panels].sort((a, b) => rank(a, d) - rank(b, d));
        order.forEach((p) => {
          p.parentNode.append(p);
          p.hidden = d !== "all" && rank(p, d) < 0;
          p.style.gridColumn = "";
          if (!p.hidden) shown.push(p);
        });
        if (count) count.textContent = shown.length;
        /* a half panel left alone in its row takes the whole row */
        if (f.dataset.filter !== "all") {
          let half = null;
          shown.forEach((p) => {
            const full = p.classList.contains("panel--12");
            if (full && half) { half.style.gridColumn = "span 12"; half = null; }
            else if (!full) half = half ? null : p;
          });
          if (half) half.style.gridColumn = "span 12";
        }
      };
      if (document.startViewTransition && !calm) document.startViewTransition(apply);
      else apply();
    })
  );
})();
