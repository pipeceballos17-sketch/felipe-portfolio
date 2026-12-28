const data = JSON.parse(document.getElementById("data").textContent);
const status = document.querySelector("[role=status]");
document.querySelector("main").addEventListener("click", async (e) => {
  const b = e.target.closest("button");
  if (!b) return;
  const card = b.closest("article"), item = data[card.id];
  if ("read" in b.dataset) {
    const box = card.querySelector(".prompt"), pre = box.firstElementChild;
    pre.textContent = item.prompt;
    box.hidden = !box.hidden;
    b.setAttribute("aria-expanded", !box.hidden);
    b.textContent = box.hidden ? "Read prompt" : "Hide prompt";
    return;
  }
  const label = b.dataset.label || (b.dataset.label = b.textContent);
  try { await navigator.clipboard.writeText(item[b.dataset.copy]); b.textContent = "Copied"; }
  catch { b.textContent = "Could not copy"; }
  status.textContent = b.textContent;
  clearTimeout(b.t);
  b.t = setTimeout(() => (b.textContent = label), 1500);
});

/* the bar becomes a glass pill when the page moves */
const nav = document.getElementById("nav"), pill = () => nav.classList.toggle("is-pill", scrollY > 40);
addEventListener("scroll", pill, { passive: true });
pill();
