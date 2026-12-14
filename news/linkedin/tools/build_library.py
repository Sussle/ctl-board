"""Rebuild news/linkedin from the LinkedIn library data.
Usage: python3 news/linkedin/tools/build_library.py <data.json> [--all]
<data.json> is the JSON inside <script id="data"> of the library repo's board/index.html.
Renders a 1080x1350 image for every post that has none yet (all with --all), then writes news/linkedin/index.html."""
import json, html, os, asyncio, re
from playwright.async_api import async_playwright
from PIL import Image
import sys
D=json.load(open(sys.argv[1]))
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
OUT=os.path.join(ROOT,'img')
ONLY_NEW='--all' not in sys.argv
import subprocess
if not os.path.exists('/tmp/fnt/package/files/manrope-latin-800-normal.woff2'):
    os.makedirs('/tmp/fnt',exist_ok=True); subprocess.run('cd /tmp/fnt && npm pack @fontsource/manrope@5 --silent && tar xzf *.tgz',shell=True,check=True)
os.makedirs('/tmp/li',exist_ok=True)
photos=sorted(f for f in os.listdir(OUT+'/photos') if f.endswith('.jpg'))
F='/tmp/fnt/package/files'
cat={c['id']:c['name'] for c in D['cats']}
W="Don't invest unless you're prepared to lose all the money you invest. This is a high-risk investment and you are unlikely to be protected if something goes wrong."
styles=['ph','','ph','g','ph','l']
tiles=[]
todo=[p for p in D['posts'] if not ONLY_NEW or not os.path.exists(os.path.join(OUT,p['id']+'.jpg'))]
for i,p in enumerate(D['posts']):
    if p not in todo: continue
    st=styles[i%len(styles)]
    t=re.sub(r'\[city\]','your city',p['title']).replace('[city 1]','your city')
    words=t.split()
    # underline the longest word for the green highlight
    j=max(range(len(words)),key=lambda k:len(words[k]))
    words[j]='<u>'+html.escape(words[j])+'</u>'
    big=' '.join(w if w.startswith('<u>') else html.escape(w) for w in words)
    size='m' if len(t)>34 else ''
    ph=f"--ph:url('{OUT}/photos/{photos[i%len(photos)]}')" if st=='ph' else ''
    risk=f'<div class="rk">{html.escape(W)} bayuti.com/risk-warning</div>' if p['warn'] else ''
    tiles.append(f'''<div class="tile {st}" style="{ph}" data-id="{p['id']}"><div class="k">{html.escape(cat[p['cat']])}</div><div class="bk"></div><div class="bg {size}">{big}</div>{risk}<div class="ft"><span>Bayuti</span><span>Own together. Owe no one.</span></div></div>''')
css=open(os.path.join(ROOT,'..','index.html')).read()
rules='\n'.join(re.findall(r'^\.tile[^\n]*$',css,re.M))
page=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Manrope;font-weight:600;src:url({F}/manrope-latin-600-normal.woff2)}}@font-face{{font-family:Manrope;font-weight:800;src:url({F}/manrope-latin-800-normal.woff2)}}
body{{margin:0;background:#fff}}{rules}
.tile{{width:432px!important;border-radius:0!important;border:0!important;padding:34px 30px;margin:0 0 4px}}
.tile .k{{font-size:15px}}.tile .bg{{font-size:58px}}.tile .bg.m{{font-size:42px}}.tile .ft{{font-size:13px;padding-top:10px}}.tile .bk{{width:22px;height:12px;right:30px;top:34px}}
.tile.ph .k{{top:26px;left:26px;padding:6px 12px}}
.rk{{font-size:10.5px;line-height:1.35;font-weight:600;background:rgba(0,10,80,.85);color:#fff;padding:8px 10px;border-radius:8px}}
.tile.l .rk{{background:#000F96}}
.tile .bg u{{text-decoration:none;background:linear-gradient(transparent 62%,#00A569 62%)}}.tile.g .bg u{{background:linear-gradient(transparent 62%,#000F96 62%)}}.tile.l .bg u{{background:linear-gradient(transparent 62%,#5CF0B0 62%)}}
</style></head><body>{''.join(tiles)}</body></html>'''
open('/tmp/li/tiles.html','w').write(page)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); pg=await b.new_page(viewport={'width':432,'height':900},device_scale_factor=2.5)
        await pg.goto('file:///tmp/li/tiles.html'); await pg.wait_for_timeout(1500)
        for el in await pg.query_selector_all('.tile'):
            i=await el.get_attribute('data-id'); await el.screenshot(path=f'/tmp/li/{i}.png')
        await b.close()
asyncio.run(main())
n=0
for p in todo:
    im=Image.open(f"/tmp/li/{p['id']}.png").convert('RGB').resize((1080,1350),Image.LANCZOS)
    im.save(f"{OUT}/{p['id']}.jpg",quality=84); n+=1
print(n,'new images')
import html as _h
blob=json.dumps(D,ensure_ascii=False).replace('<','\\u003c')
t=open(os.path.join(ROOT,'tools','template.html')).read().replace('__DATA__',blob)
open(os.path.join(ROOT,'index.html'),'w').write(t)
print('wrote news/linkedin/index.html with',len(D['posts']),'posts and',len(D['news']),'briefings')
