#!/usr/bin/env python3
"""Make index.html (the public page) from talk.html: drop the speaker notes and the HTML comments.
Run after every change to talk.html, then commit and push (see README.md)."""
import re
from pathlib import Path

here = Path(__file__).resolve().parent
src = (here / 'talk.html').read_text()
out = re.sub(r'\s*<aside class="notes">.*?</aside>', '', src, flags=re.S)
out = re.sub(r'\s*<!--.*?-->', '', out, flags=re.S)
assert 'class="notes"' not in out and '<!--' not in out
(here / 'index.html').write_text(out)
print(f'index.html written ({len(src) - len(out)} characters removed)')
