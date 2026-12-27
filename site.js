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

  /* ---------- The eye looks at the cursor and blinks on click ---------- */
  const eye = document.querySelector(".eye");
  if (!calm) {
    addEventListener("pointermove", (e) => {
      const r = eye.getBoundingClientRect();
      const dx = e.clientX - (r.left + r.width / 2);
      const dy = e.clientY - (r.top + r.height / 2);
      const d = Math.hypot(dx, dy) || 1;
      const k = Math.min(1, d / 260);
      eye.style.setProperty("--ex", ((dx / d) * 9 * k).toFixed(2) + "px");
      eye.style.setProperty("--ey", ((dy / d) * 3 * k).toFixed(2) + "px");
    }, { passive: true });
    addEventListener("pointerdown", () => {
      eye.classList.add("is-blink");
      setTimeout(() => eye.classList.remove("is-blink"), 130);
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
  const panels = document.querySelectorAll(".panel");
  filters.forEach((f) =>
    f.addEventListener("click", () => {
      const apply = () => {
        filters.forEach((o) => o.setAttribute("aria-pressed", String(o === f)));
        const shown = [];
        panels.forEach((p) => {
          p.hidden = f.dataset.filter !== "all" && !p.dataset.disc.split(" ").includes(f.dataset.filter);
          p.style.gridColumn = "";
          if (!p.hidden) shown.push(p);
        });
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
