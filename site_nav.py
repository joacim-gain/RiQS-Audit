"""Put '← All reports' and a 3-report switcher at the top of the side nav. Idempotent."""
import sys, pathlib
REPORTS = [("system-audit.html", "System audit"), ("text-layout-audit.html", "Text and layout audit"), ("ux-improvements.html", "UX improvement list")]
CSS = """<style>
.side .home{display:flex;align-items:center;gap:6px;font:600 14px/20px Figtree,system-ui,sans-serif;color:#1d8062;text-decoration:none;padding:8px 10px;margin:0 0 16px;border:1px solid #1d8062;border-radius:8px;background:#fff}
.side .home:hover,.side .home:focus-visible{background:#effaf5}
.side .reports{margin:0 0 20px;padding:0 0 16px;border-bottom:1px solid #e5e9ed}
.side .reports a{display:block;font:500 14px/20px Figtree,system-ui,sans-serif;color:#637381;text-decoration:none;padding:7px 10px;border-radius:8px}
.side .reports a:hover{background:#f4f6f8;color:#212b36}
.side .reports a[aria-current="page"]{color:#212b36;font-weight:600;background:#f4f6f8}
</style>"""
for f in sys.argv[1:]:
    p = pathlib.Path(f); h = p.read_text()
    if 'class="home"' in h: continue
    CUR = ' aria-current="page"'
    links = "".join('<a href="%s"%s>%s</a>' % (u, CUR if u == p.name else "", t) for u, t in REPORTS)
    block = f'<a class="home" href="./">← All reports</a><div class="lbl">Reports</div><div class="reports" role="navigation" aria-label="Reports">{links}</div>'
    tag = '<aside class="side">'
    assert h.count(tag) == 1, f
    h = h.replace(tag, tag + block).replace("</head>", CSS + "</head>", 1)
    p.write_text(h); print("nav added:", f)
