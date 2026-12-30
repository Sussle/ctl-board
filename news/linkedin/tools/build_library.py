"""Rebuild news/linkedin from the LinkedIn library data.
Usage: python3 news/linkedin/tools/build_library.py <data.json> [--all]
<data.json> is the JSON inside <script id="data"> of the library repo's board/index.html.
Every post gets two 1080x1350 images:
  img/<id>.jpg    cover: an illustration from the Figma libraries with the post title on it
  img/<id>_i.jpg  infographic: a big number, a three step list, or the post's key line
Only posts without images are rendered, unless --all is given (the fortnightly refresh uses --all).
Then it writes news/linkedin/index.html."""
import json, html, os, asyncio, re, hashlib, subprocess, sys
from playwright.async_api import async_playwright
from PIL import Image

D = json.load(open(sys.argv[1]))
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
NEWS = os.path.abspath(os.path.join(ROOT, '..'))
OUT = os.path.join(ROOT, 'img')
ALL = '--all' in sys.argv
if not os.path.exists('/tmp/fnt/package/files/manrope-latin-800-normal.woff2'):
    os.makedirs('/tmp/fnt', exist_ok=True)
    subprocess.run('cd /tmp/fnt && npm pack @fontsource/manrope@5 --silent && tar xzf *.tgz', shell=True, check=True)
F = '/tmp/fnt/package/files'
os.makedirs('/tmp/li', exist_ok=True)

# Figma image libraries: the CrowdtoLive London illustrations and the news board photos
LON = sorted(os.path.join(NEWS, 'img/photos/ctl-london', f) for f in os.listdir(os.path.join(NEWS, 'img/photos/ctl-london')) if f.endswith('.jpg'))
GEN = sorted(os.path.join(NEWS, 'img/photos', f) for f in os.listdir(os.path.join(NEWS, 'img/photos')) if f.endswith('.jpg'))
LONDON_FIRST = {'home-financing', 'personal-branding'}
cat = {c['id']: c['name'] for c in D['cats']}
W = "Don't invest unless you're prepared to lose all the money you invest. This is a high-risk investment and you are unlikely to be protected if something goes wrong."
ENTITY = re.compile(r'Bayuti is a trading name.*$', re.S)


def pick(p, i):
    h = int(hashlib.sha1(p['id'].encode()).hexdigest(), 16)
    pool = LON + GEN[:40] if p['cat'] in LONDON_FIRST else GEN
    return pool[(h + i) % len(pool)]


def clean(t):
    t = t.replace(W, '').replace('bayuti.com/risk-warning', '')
    return ENTITY.sub('', t).strip()


def under(t):
    words = t.split()
    j = max(range(len(words)), key=lambda k: len(re.sub(r'\W', '', words[k])))
    return ' '.join('<u>' + html.escape(w) + '</u>' if k == j else html.escape(w) for k, w in enumerate(words))


NUM = re.compile(r'(£\s?\d[\d,\.]*\s?(?:bn|billion|m|million|k)?|\d[\d,\.]*\s?%|\d[\d,]*\s?(?:years|months|times))', re.I)


def infographic(p):
    body = clean(p['text'])
    sents = [re.sub(r'^[•\-\*\s]+', '', s).strip() for s in re.split(r'(?<=[\.\?\!])\s+|\n+', body) if s.strip()]
    for s in sents:  # 1. a big number
        m = NUM.search(s)
        if m and len(s) < 220:
            cap = s if len(s) <= 120 else s[:117].rsplit(' ', 1)[0] + '...'
            src = re.search(r'\(([^)]*\d{4}[^)]*)\)', s) or re.search(r'\(([A-Z][^)]{2,40})\)', s)
            return 'num', m.group(1).strip(), cap, src.group(1) if src else ''
    steps = [re.sub(r'^\s*(\d+[\.\)]|[•\-])\s*', '', l) for l in body.split('\n') if re.match(r'^\s*(\d+[\.\)]|[•])\s+', l)]
    if len(steps) >= 3:  # 2. a three step list
        return 'steps', '', [s if len(s) <= 70 else s[:67].rsplit(' ', 1)[0] + '...' for s in steps[:3]], ''
    good = [s for s in sents[:8] if 25 <= len(s) <= 120 and not s.endswith(':') and not re.search(r'learn more|find out', s, re.I) and not re.search(r'\b(message me|DM|link|comment|bayuti\.com|download)\b', s, re.I)]
    key = good[0] if good else (sents[0] if sents else p['title'])
    return 'quote', '', key, ''  # 3. the key line


CSS = f'''@font-face{{font-family:M;font-weight:600;src:url({F}/manrope-latin-600-normal.woff2)}}@font-face{{font-family:M;font-weight:800;src:url({F}/manrope-latin-800-normal.woff2)}}
body{{margin:0;background:#fff;font-family:M,sans-serif}}
.t{{width:432px;height:540px;position:relative;overflow:hidden;box-sizing:border-box;padding:28px;color:#fff;display:flex;flex-direction:column;margin:0 0 4px}}
.cv{{background:#000F96 var(--ph) center/cover}}
.cv::before{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,8,70,.05) 30%,rgba(0,8,70,.88) 78%)}}
.t>*{{position:relative}}
.pill{{align-self:flex-start;background:#5CF0B0;color:#000F96;font-weight:800;font-size:13px;padding:6px 12px;border-radius:30px}}
.cv .big{{margin-top:auto;font-weight:800;font-size:38px;line-height:1.05;letter-spacing:-.5px}}
.big u{{text-decoration:none;background:linear-gradient(transparent 62%,#00A569 62%)}}
.ft{{display:flex;justify-content:space-between;font-weight:600;font-size:12px;border-top:1px solid rgba(255,255,255,.5);padding-top:9px;margin-top:14px}}
.rk{{font-size:9.5px;line-height:1.3;font-weight:600;color:#fff;background:rgba(0,10,80,.9);padding:7px 9px;border-radius:8px;margin-top:12px}}
.ig{{background:#000F96}}.ig.g{{background:#00A569}}.ig.l{{background:#F0F1FA;color:#000F96}}.ig.l .ft{{border-color:#000F96}}
.ig::after{{content:"";position:absolute;right:-90px;top:-90px;width:260px;height:260px;border-radius:50%;background:rgba(92,240,176,.18)}}
.n{{font-weight:800;font-size:96px;line-height:.95;letter-spacing:-3px;margin-top:auto;color:#5CF0B0}}.ig.g .n{{color:#fff}}.ig.l .n{{color:#00A569}}
.cap{{font-weight:600;font-size:19px;line-height:1.3;margin-top:14px}}
.src{{font-size:11px;opacity:.8;margin-top:8px}}
.st{{margin-top:auto;display:grid;gap:12px}}.st div{{display:flex;gap:12px;align-items:flex-start;font-weight:600;font-size:18px;line-height:1.25}}
.st b{{flex:none;width:34px;height:34px;border-radius:50%;background:#5CF0B0;color:#000F96;display:grid;place-items:center;font-size:17px}}
.q{{margin-top:auto;font-weight:800;font-size:34px;line-height:1.12}}.q::before{{content:"\\201C";display:block;font-size:90px;line-height:.6;color:#5CF0B0}}
.ig.l .q::before{{color:#00A569}}'''

todo = [p for p in D['posts'] if ALL or not (os.path.exists(os.path.join(OUT, p['id'] + '.jpg')) and os.path.exists(os.path.join(OUT, p['id'] + '_i.jpg')))]
tiles = []
for i, p in enumerate(todo):
    t = re.sub(r'\[city[^\]]*\]', 'your city', p['title'])
    risk = f'<div class="rk">{html.escape(W)} bayuti.com/risk-warning</div>' if p.get('warn') else ''
    ft = '<div class="ft"><span>Bayuti</span><span>Own together. Owe no one.</span></div>'
    tiles.append(f'<div class="t cv" data-f="{p["id"]}" style="--ph:url(\'file://{pick(p, 0)}\')"><div class="pill">{html.escape(cat.get(p["cat"], ""))}</div><div class="big">{under(t)}</div>{risk}{ft}</div>')
    kind, n, body, src = infographic(p)
    tone = ['', 'g', 'l'][i % 3]
    if kind == 'num':
        inner = f'<div class="n">{html.escape(n)}</div><div class="cap">{html.escape(body)}</div>' + (f'<div class="src">Source: {html.escape(src)}</div>' if src else '')
    elif kind == 'steps':
        inner = '<div class="st">' + ''.join(f'<div><b>{k + 1}</b><span>{html.escape(s)}</span></div>' for k, s in enumerate(body)) + '</div>'
    else:
        inner = f'<div class="q">{html.escape(body)}</div>'
    tiles.append(f'<div class="t ig {tone}" data-f="{p["id"]}_i"><div class="pill">{html.escape(t[:42])}</div>{inner}{risk}{ft}</div>')

open('/tmp/li/tiles.html', 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(tiles)}</body></html>')


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': 432, 'height': 900}, device_scale_factor=2.5)
        await pg.goto('file:///tmp/li/tiles.html')
        await pg.wait_for_timeout(2000)
        for el in await pg.query_selector_all('.t'):
            f = await el.get_attribute('data-f')
            await el.screenshot(path=f'/tmp/li/{f}.png')
        await b.close()

if tiles:
    asyncio.run(main())
for p in todo:
    for f in (p['id'], p['id'] + '_i'):
        Image.open(f'/tmp/li/{f}.png').convert('RGB').resize((1080, 1350), Image.LANCZOS).save(f'{OUT}/{f}.jpg', quality=84)
print(len(todo), 'posts rendered (cover and infographic)')
blob = json.dumps(D, ensure_ascii=False).replace('<', '\\u003c')
t = open(os.path.join(ROOT, 'tools', 'template.html')).read().replace('__DATA__', blob)
open(os.path.join(ROOT, 'index.html'), 'w').write(t)
print('wrote news/linkedin/index.html with', len(D['posts']), 'posts and', len(D['news']), 'briefings')
