"""Copies Component Factory (its own repo, next to this one) into factory/, where the site serves it."""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT.parent / "component-factory", ROOT / "factory"
for d in ("assets", "components"):
    shutil.copytree(SRC / d, OUT / d, dirs_exist_ok=True)
for f in ("LICENSE", "README.md"):
    shutil.copy(SRC / f, OUT / f)
html = (SRC / "index.html").read_text(encoding="utf8")
assert html.count("<head>") == 1
html = html.replace("<head>", '<head>\n<base href="/factory/">')
html = html.replace("https://felipe-portfolio-chi.vercel.app/#", "/#").replace('class="nav__logo" href="https://felipe-portfolio-chi.vercel.app"', 'class="nav__logo" href="/"')
# Vercel Web Analytics, only in the copy the site serves
VA = '<script>window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };</script>\n<script defer src="/_vercel/insights/script.js"></script>\n'
assert html.count("</body>") == 1
html = html.replace("</body>", VA + "</body>")
(OUT / "index.html").write_text(html, encoding="utf8", newline="\n")
print("factory/ updated")
