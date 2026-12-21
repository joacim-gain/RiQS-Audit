#!/bin/zsh
# Copies the three single-file reports from ../audit into this site, adds the side-nav report switcher (site_nav.py), and pushes.
# Working files in ../audit are never edited.
set -e
cd "$(dirname "$0")"
SRC="../audit"
for pair in "RiQS-system-audit.html:system-audit.html" "RiQS-text-layout-audit.html:text-layout-audit.html" "RiQS-UX-improvements.html:ux-improvements.html"; do
  cp "$SRC/${pair%%:*}" "${pair#*:}"
done
python3 add_sidenav.py text-layout text-layout-audit.html
python3 add_sidenav.py ux ux-improvements.html
python3 site_nav.py system-audit.html text-layout-audit.html ux-improvements.html
touch .nojekyll
if [ -d .git ]; then git add -A && (git diff --cached --quiet || git commit -qm "${1:-Update reports}") && git push -q origin main; fi
