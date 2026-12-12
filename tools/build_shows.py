"""Rebuild the static shows hero + grid in index.html from the `shows` array.
Usage: python3 tools/build_shows.py   (run from the repo root)
The first entry of `shows` is the latest show: it becomes the big hero.
Each entry: [date, title, subtitle, image-name(without .webp), optional long text]."""
import re, json, html
p = 'index.html'
s = open(p, encoding='utf-8').read()
arr = re.search(r'const shows=(\[.*?\]\]);', s, re.S).group(1)
shows = json.loads(arr)
e = lambda t: html.escape(t, quote=True)
h = shows[0]
hero = (f'<button class="shero rv" data-i="0" aria-label="Latest show: {e(h[1])}, {e(h[0])}">'
        f'<img src="img/{e(h[3])}.webp" alt="{e(h[1])}" fetchpriority="low">'
        f'<span class="tx"><span class="kk"><i></i>Latest show · <time>{e(h[0])}</time></span>'
        f'<h3>{e(h[1])}</h3><small>{e(h[2])}</small>'
        + (f'<p>{e(h[4])}</p>' if len(h) > 4 and h[4] else '') +
        '<span class="cta">View</span></span></button>')
grid = ''.join(
    f'<button class="sh rv" data-i="{i}" aria-label="{e(x[1])}, {e(x[0])}"><img src="img/{e(x[3])}.webp" alt="" loading="lazy">'
    f'<span class="tx"><time>{e(x[0])}</time><h3>{e(x[1])}</h3><small>{e(x[2])}</small></span></button>'
    for i, x in enumerate(shows) if i > 0)
s = re.sub(r'<div class="showhero" id="showhero">.*?</div><!--/showhero-->',
           f'<div class="showhero" id="showhero">{hero}</div><!--/showhero-->', s, flags=re.S)
s = re.sub(r'<div class="shows" id="showgrid">.*?</div>(?=\s*</div>\s*<div class="lb")',
           f'<div class="shows" id="showgrid">{grid}</div>', s, flags=re.S)
open(p, 'w', encoding='utf-8').write(s)
print('hero:', h[1], '| grid:', len(shows) - 1)
