"""Render every post tile on news/index.html to 1080 wide PNGs in news/img and zip them.
Usage: python3 news/tools/export_visuals.py   (run from the repo root)
Needs: pip install playwright pillow; playwright install chromium (if missing);
Manrope font: npm pack @fontsource/manrope@5 in /tmp/fnt and untar (the script does it if missing)."""
import asyncio, glob, os, subprocess, zipfile
from PIL import Image
from playwright.async_api import async_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
F='/tmp/fnt/package/files'
if not os.path.exists(F+'/manrope-latin-800-normal.woff2'):
    os.makedirs('/tmp/fnt',exist_ok=True)
    subprocess.run('cd /tmp/fnt && npm pack @fontsource/manrope@5 --silent && tar xzf *.tgz',shell=True,check=True)
import sys
PAGE=sys.argv[1] if len(sys.argv)>1 else 'index.html'
OUT=os.path.join(ROOT,sys.argv[2]) if len(sys.argv)>2 else os.path.join(ROOT,'img')
os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(ROOT,PAGE)).read()
inj=f'<base href="file://{ROOT}/"><style>@font-face{{font-family:Manrope;font-weight:600;src:url({F}/manrope-latin-600-normal.woff2)}}@font-face{{font-family:Manrope;font-weight:800;src:url({F}/manrope-latin-800-normal.woff2)}}.tile{{border-radius:0!important;border:0!important}}</style></head>'
open('/tmp/render_news.html','w').write(src.replace('</head>',inj,1))
for f in glob.glob(os.path.join(OUT,'*.png')): os.remove(f)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':900},device_scale_factor=5)
        await pg.goto('file:///tmp/render_news.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("document.querySelectorAll('.who').forEach(e=>e.remove())")
        b_=await pg.evaluate("(()=>{const B=window.__BOARD;return B?{DAY:B.DAY,P:B.P.map(p=>({id:p.id,ch:p.ch,d:p.d,t:p.t,h:p.h,c:p.c,p:p.p||0,fmt:p.fmt||'',n:(p.tiles||[]).length}))}:null})()")
        if b_ and b_['DAY']:
            import json; os.makedirs(os.path.join(ROOT,'days'),exist_ok=True)
            json.dump(b_,open(os.path.join(ROOT,'days',b_['DAY']+'.json'),'w'),ensure_ascii=False)
        for t in await pg.query_selector_all('[data-png]'):
            n=await t.get_attribute('data-png'); await t.scroll_into_view_if_needed()
            await t.screenshot(path=os.path.join(OUT,n+'.png'))
        await b.close()
asyncio.run(main())
pngs=sorted(glob.glob(os.path.join(OUT,'*.png')))
for f in pngs:
    im=Image.open(f).convert('RGB'); w,h=im.size; im=im.crop((6,6,w-6,h-6))
    im.resize((1080,1920 if h/w>1.5 else 1350),Image.LANCZOS).save(f)
with zipfile.ZipFile(os.path.join(OUT,'all_visuals.zip'),'w') as z:
    for f in pngs: z.write(f,os.path.basename(f))
import json as _j, shutil as _sh
_day=None
try:
    import re as _re
    _day=_re.search(r"DAY='(\d{8})'",open(os.path.join(ROOT,PAGE)).read()).group(1)
except Exception: pass
if _day:
    _dd=os.path.join(ROOT,'img','d',_day);os.makedirs(_dd,exist_ok=True)
    for f in pngs:
        if os.path.basename(f).endswith('_1.png'): Image.open(f).convert('RGB').save(os.path.join(_dd,os.path.basename(f)[:-4]+'.jpg'),quality=88)
ph=os.path.join(ROOT,'img','photos');os.makedirs(ph,exist_ok=True)
_j.dump(sorted(f for f in os.listdir(ph) if f.lower().endswith(('.jpg','.jpeg','.png','.webp'))),open(os.path.join(ph,'index.json'),'w'))
print(len(pngs),'visuals exported')
