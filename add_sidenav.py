"""Add the system audit's sticky 'Contents' side nav + scroll highlight to a report.
usage: add_sidenav.py text-layout|ux FILE"""
import sys, re, pathlib

kind, path = sys.argv[1], pathlib.Path(sys.argv[2])
h = path.read_text()
if 'class="side"' in h:
    print("already has side nav:", path); sys.exit(0)

SECTIONS = {
    "text-layout": [("results", "Results at a glance"), ("method", "How the rules were applied"),
                    ("type", "Typography"), ("contrast", "Contrast"), ("guide", "Guide"),
                    ("todo", "To-Do"), ("training", "Training"), ("monitor", "Monitor"),
                    ("conflicts", "Conflicts and open questions")],
    "ux": [("quick", "Quick wins"), ("screens", "On the screens"), ("t-C", "Fewer clicks (12)"),
           ("t-H", "Hierarchy and text (13)"), ("t-V", "Visual balance and layout (8)"),
           ("t-U", "UI components and feedback (6)"), ("t-N", "Navigation and shell (3)"),
           ("t-A", "Accessibility (3)"), ("how", "How to read · sources"), ("gaps", "Not checked")],
}[kind]

CSS = """
/* side nav: same as the system audit */
.layout{display:grid;grid-template-columns:260px minmax(0,1fr);max-width:1560px;margin:0 auto}
.side{position:sticky;top:0;align-self:start;height:100vh;overflow-y:auto;padding:40px 16px 40px 24px;border-right:1px solid #e5e9ed;background:#fff;box-sizing:border-box}
.side .lbl{font-family:Figtree,system-ui,sans-serif;font-size:12px;font-weight:600;color:#637381;text-transform:uppercase;letter-spacing:.04em;margin:0 0 10px 10px}
.side nav a{display:block;font-family:Figtree,system-ui,sans-serif;font-size:14px;line-height:20px;color:#637381;text-decoration:none;padding:7px 10px;border-radius:8px;border-left:3px solid transparent;margin:0}
.side nav a:hover{background:#f4f6f8;color:#212b36}
.side nav a.on{color:#1d8062;background:#effaf5;border-left-color:#1d8062;font-weight:600}
.maincol{min-width:0}
html{scroll-behavior:smooth}
h2[id]{scroll-margin-top:16px}
@media(max-width:900px){.layout{grid-template-columns:1fr}.side{position:static;height:auto;border-right:0;border-bottom:1px solid #e5e9ed}}
@media print{.side{display:none}.layout{display:block}}
"""

nav = "".join(f'<a href="#{i}">{n}. {t}</a>' for n, (i, t) in enumerate(SECTIONS, 1))
ASIDE = f'<div class="layout"><aside class="side"><div class="lbl">Contents</div><nav>{nav}</nav></aside><div class="maincol">'

JS = """<script>
(function(){
const L=[...document.querySelectorAll('.side nav a')];
const on=()=>{let i=0;L.forEach((a,k)=>{const s=document.getElementById(a.getAttribute('href').slice(1));if(s&&s.getBoundingClientRect().top<120)i=k});L.forEach((a,k)=>a.classList.toggle('on',k===i))};
addEventListener('scroll',on,{passive:true});addEventListener('load',on);on();
})();
</script>"""

def once(old, new):
    global h
    assert h.count(old) == 1, (old[:60], h.count(old))
    h = h.replace(old, new)

if kind == "text-layout":
    h = re.sub(r'<p class="toc"[^>]*>.*?</p>\n?', '', h, count=1)
    once("</style>", CSS + "</style>")
    once("<body>", "<body>" + ASIDE)
    i = h.rindex("</body>")
    h = h[:i] + "</div></div>\n" + JS + "\n" + h[i:]
else:
    h = re.sub(r'<aside>.*?</aside>', '', h, count=1, flags=re.S)
    once("</style>", CSS + ".wrap{display:block!important}\n</style>")
    once("<body>", "<body>" + ASIDE)
    i = h.rindex("</body>")
    h = h[:i] + "</div></div>\n" + JS + "\n" + h[i:]

# every nav target must exist (statically, or built by the page script)
for i, _ in SECTIONS:
    assert f'id="{i}"' in h or (kind == "text-layout" and i in ("guide", "todo", "training", "monitor")), i
path.write_text(h)
print("ok", path)
