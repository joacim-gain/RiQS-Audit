#!/bin/zsh
# Copies the three single-file reports from ../audit into this site, adds a back link, and pushes.
# Working files in ../audit are never edited.
set -e
cd "$(dirname "$0")"
SRC="../audit"
BACK='<a href="./" style="position:fixed;top:14px;right:16px;z-index:50;font:600 13px/20px Figtree,system-ui,sans-serif;color:#1d8062;background:#fff;border:1px solid #1d8062;border-radius:999px;padding:6px 14px;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.08)">← All reports</a>'
for pair in "RiQS-system-audit.html:system-audit.html" "RiQS-text-layout-audit.html:text-layout-audit.html" "RiQS-UX-improvements.html:ux-improvements.html"; do
  python3 -c 'import sys;s=open(sys.argv[1]).read();b=sys.argv[3];i=s.index("<body");j=s.index(">",i)+1;open(sys.argv[2],"w").write(s[:j]+b+s[j:])' "$SRC/${pair%%:*}" "${pair#*:}" "$BACK"
done
python3 add_sidenav.py text-layout text-layout-audit.html
python3 add_sidenav.py ux ux-improvements.html
touch .nojekyll
if [ -d .git ]; then git add -A && (git diff --cached --quiet || git commit -qm "${1:-Update reports}") && git push -q origin main; fi
