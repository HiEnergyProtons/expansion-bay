#!/usr/bin/env python3
"""Fills in the Download section: the size and SHA-256 of the real zip, shown under the button.

    python3 mkdownload.py ExpansionBay.zip            (run it in the site folder; it edits index.html)
    python3 mkdownload.py path/to/App.zip path/to/index.html

Run it again after every new build of the zip. Nothing is shown until it has been run."""
import hashlib, os, re, sys
if len(sys.argv) < 2: sys.exit(__doc__)
zp = sys.argv[1]; page = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
data = open(zp, 'rb').read()
sha = hashlib.sha256(data).hexdigest()
n = len(data); size = '%.1f MB' % (n / 1e6) if n >= 1e6 else '%d KB' % round(n / 1e3)
html = open(page, encoding='utf-8').read()
name = os.path.basename(zp)
pat = re.compile(r'(<a class="btn" href="(?:[^"]*/)?%s")(?: data-size="[^"]*")?(?: data-sha256="[^"]*")?' % re.escape(name))
if not pat.search(html): sys.exit('The Download button for %s was not found in %s' % (name, page))
html = pat.sub(lambda m: '%s data-size="%s" data-sha256="%s"' % (m.group(1), size, sha), html, count=1)
open(page, 'w', encoding='utf-8').write(html)
print('%s: %s, %s' % (name, size, sha))
