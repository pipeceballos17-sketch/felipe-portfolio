/* The logo eye is always alive: it rests, listens, thinks and speaks, and looks at the pointer.
   Every value is a spring, so any state can interrupt any other. */
(() => {
  const svg = document.querySelector(".eye");
  if (!svg || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const [upper, lower] = svg.querySelectorAll("path"), pupil = svg.querySelector("ellipse");
  const spring = (v, k, c) => ({ v, s: 0, k, c });
  const e = { up: spring(0, 260, 22), low: spring(0, 260, 22), x: spring(0, 190, 22), y: spring(0, 190, 22), w: spring(1, 240, 17), h: spring(1, 240, 17) };
  const LAST = [3000, 2600, 2800, 2800];                       // ms in each state
  let state = 0, since = 0, last = 0, blink = 1200, shut = 0, look = null, jump = 0, spot = 0;
  pupil.setAttribute("cx", 0); pupil.setAttribute("cy", 0);
  const voice = (t) => Math.max(0, Math.sin(t * 2.3) * 0.35 + 0.55) * (0.35 + 0.65 * Math.abs(Math.sin(t * 9.1) * Math.sin(t * 5.3 + 1)));

  function frame(now) {
    requestAnimationFrame(frame);
    const dt = Math.min(0.03, (now - last) / 1000), t = now / 1000, level = voice(t);
    last = now;
    if (now - since > LAST[state]) { state = (state + 1) % 4; since = now; jump = 0; }
    let up = 0, low = 0, x = look ? look[0] * 9 : Math.sin(t * 1.1) * 7, y = look ? look[1] * 3 : Math.sin(t * 0.7), w = 1, h = 1;
    if (state === 1) { up = -2.6; low = 1.6; x *= 0.6; w = h = 0.82 + level * 0.5; }
    if (state === 2) {
      up = 3.4; low = -3; h = 0.5; w = 0.6; y = 0;
      if (now > jump) { jump = now + 240 + Math.random() * 420; spot = [-10, -5, 0, 5, 10][Math.floor(Math.random() * 5)]; }
      x = spot;
    }
    if (state === 3) { up = -level * 7; low = level * 7; h = 0.55 + level * 1.15; w = 1.06 - level * 0.22; x *= 0.4; }
    if (now > blink) { shut = now + 95; blink = now + 1800 + Math.random() * 3200; }
    const closed = now < shut && state !== 3;
    if (closed) { up = 10; low = -10; h = 0.04; }
    for (const [n, to] of Object.entries({ up, low, x, y, w, h })) {
      const s = e[n], hurry = closed ? 5 : 1;
      s.s += ((to - s.v) * s.k * hurry - s.s * s.c * Math.sqrt(hurry)) * dt;
      s.v += s.s * dt;
    }
    upper.setAttribute("transform", `translate(0 ${e.up.v.toFixed(2)})`);
    lower.setAttribute("transform", `translate(0 ${e.low.v.toFixed(2)})`);
    pupil.setAttribute("transform", `translate(${(28.2 + e.x.v).toFixed(2)} ${(23.2 + e.y.v).toFixed(2)}) scale(${Math.max(0.02, e.w.v).toFixed(3)} ${Math.max(0.02, e.h.v).toFixed(3)})`);
  }
  requestAnimationFrame(frame);

  addEventListener("pointermove", (ev) => {
    const r = svg.getBoundingClientRect(), dx = ev.clientX - r.left - r.width / 2, dy = ev.clientY - r.top - r.height / 2, d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 260);
    look = [(dx / d) * k, (dy / d) * k];
  }, { passive: true });
  document.documentElement.addEventListener("pointerleave", () => (look = null));
  addEventListener("pointerdown", () => (blink = 0), { passive: true });
})();
