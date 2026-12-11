/* Small motion layer, adapted from 21st.dev patterns to plain JS:
   - hero headline: words blur into focus on load (Blur Reveal)
   - hero role: rotating last word (Word Carousel)
   - case "The problem" paragraph: words light up as you scroll (Text Reveal)
   - cards: soft spotlight that follows the cursor
   Everything is skipped or shown static under prefers-reduced-motion. */
(function () {
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const lang = () => (document.documentElement.lang === "es" ? "es" : "en");

  /* ---------- Hero: blur reveal ---------- */
  const title = document.querySelector(".hero__title");
  if (title && !reduced) {
    let i = 0;
    title.querySelectorAll(":scope > span").forEach((part) => {
      if (part.classList.contains("word-rotator")) {
        part.style.setProperty("--d", `${i * 70}ms`);
        part.classList.add("blur-in");
        i++;
        return;
      }
      if (part.classList.contains("hero__title-wave")) {
        part.style.setProperty("--d", `${i * 70}ms`);
        part.classList.add("blur-in");
        i++;
        return;
      }
      const words = part.textContent.split(/(\s+)/);
      part.textContent = "";
      words.forEach((w) => {
        if (!w.trim()) {
          part.appendChild(document.createTextNode(w));
          return;
        }
        const s = document.createElement("span");
        s.className = "blur-in";
        s.style.setProperty("--d", `${i * 70}ms`);
        s.textContent = w;
        part.appendChild(s);
        i++;
      });
    });
  }

  /* ---------- Hero: word carousel ---------- */
  const WORDS = { en: ["designer", "founder", "developer"], es: ["diseñador", "fundador", "desarrollador"] };
  const rot = document.querySelector(".word-rotator");
  if (rot) {
    let idx = 0;
    const word = () => rot.querySelector(".word-rotator__word");
    const set = (w) => {
      word().textContent = w;
    };
    set(WORDS[lang()][0]);
    document.addEventListener("langchange", () => {
      idx = 0;
      set(WORDS[lang()][0]);
    });
    if (!reduced) {
      setInterval(() => {
        if (document.hidden) return;
        const list = WORDS[lang()];
        idx = (idx + 1) % list.length;
        const out = word();
        const next = document.createElement("span");
        next.className = "word-rotator__word is-entering";
        next.textContent = list[idx];
        out.classList.add("is-leaving");
        out.classList.remove("word-rotator__word");
        rot.appendChild(next);
        requestAnimationFrame(() => requestAnimationFrame(() => next.classList.remove("is-entering")));
        setTimeout(() => out.remove(), 600);
      }, 2600);
    }
  }

  /* ---------- Case pages: scroll text reveal ---------- */
  const reveals = Array.from(document.querySelectorAll(".case__split .case__body"));
  function split(el) {
    const words = el.textContent.trim().split(/\s+/);
    el.textContent = "";
    words.forEach((w, n) => {
      const s = document.createElement("span");
      s.className = "scrub-word";
      s.textContent = w;
      el.appendChild(s);
      if (n < words.length - 1) el.appendChild(document.createTextNode(" "));
    });
    el.classList.add("scrub");
  }
  function paint() {
    const vh = window.innerHeight;
    reveals.forEach((el) => {
      const r = el.getBoundingClientRect();
      // 0 when the paragraph's top reaches 85% of the screen, 1 when its bottom passes 45%
      const start = vh * 0.85;
      const end = vh * 0.45;
      const p = Math.max(0, Math.min(1, (start - r.top) / (start - end + r.height)));
      const spans = el.querySelectorAll(".scrub-word");
      const lit = Math.round(p * spans.length);
      spans.forEach((s, n) => s.classList.toggle("is-lit", n < lit));
    });
  }
  if (reveals.length && !reduced) {
    reveals.forEach(split);
    let ticking = false;
    window.addEventListener(
      "scroll",
      () => {
        if (ticking) return;
        ticking = true;
        requestAnimationFrame(() => {
          ticking = false;
          paint();
        });
      },
      { passive: true }
    );
    window.addEventListener("resize", paint);
    document.addEventListener("langchange", () => {
      reveals.forEach(split);
      paint();
    });
    paint();
  }

  /* ---------- Spotlight cards ---------- */
  const fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (fine && !reduced) {
    document.querySelectorAll(".case__decision").forEach((card) => {
      card.classList.add("spotlight");
      card.addEventListener("pointermove", (e) => {
        const r = card.getBoundingClientRect();
        card.style.setProperty("--sx", `${e.clientX - r.left}px`);
        card.style.setProperty("--sy", `${e.clientY - r.top}px`);
      });
    });
  }
})();
