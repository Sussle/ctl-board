"""Mechanical compliance checks on news/index.html posts. Run from the repo root:
    python3 news/tools/compliance_check.py
Prints ERROR / WARN lines per post and exits 1 if any ERROR. The AI reviewer (news/COMPLIANCE.md) does the judgement calls."""
import json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
src = open(os.path.join(ROOT, 'index.html')).read()
a = src.index('const S={'); b = src.index('const esc=')
js = src[a:b] + "\nconsole.log(JSON.stringify({S,H,P}));"
data = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
S, H, P = data['S'], data['H'], data['P']

DASHES = ['-', '‐', '‑', '‒', '–', '—', '−']
RISKY = ['guarantee', 'risk free', 'risk-free', 'no risk', 'crash', 'everyone can', 'anyone can', 'always cheaper',
         'never pay', 'returns', 'yield', 'invest in', 'back a home', 'earn ']
INVEST_OK = 'bayuti.com/risk-warning'
APP_WORDS = ['step 1', 'bought jointly', 'you live in it', 'buy more of it', 'full process']
CTA_WORDS = ['bayuti score']
errs = 0

def out(level, pid, msg):
    global errs
    if level == 'ERROR': errs += 1
    print(f'{level:5} {pid:5} {msg}')

def texts(p):
    t = [p['h'], p['c']]
    for x in p.get('tiles') or []:
        t += [x['k'], re.sub(r'</?u>', '', x['b']), x['l'], x['f']]
    return t

for h in H:
    if h[2] not in S: out('ERROR', 'hook', f'hook {h[0]} has unknown source {h[2]}')
for p in P:
    pid = p['id']; allt = '\n'.join(texts(p)); low = allt.lower()
    for ch in DASHES:
        for m in re.finditer(re.escape(ch), allt):
            ctx = allt[max(0, m.start()-25):m.end()+25].replace('\n', ' ')
            if 'http' in ctx or '.com/' in ctx: continue
            out('ERROR', pid, f'dash symbol {ch!r}: ...{ctx}...')
    if 'owing anything' in low: out('ERROR', pid, 'standard line must say "owing anyone"')
    if 'own, without owing' in low and 'A home you own, without owing anyone.' not in allt:
        out('ERROR', pid, 'standard line not exact: "A home you own, without owing anyone."')
    if re.search(r'(?<!#)CrowdtoLive(?!®)', allt): out('ERROR', pid, 'CrowdtoLive without ®')
    if re.search(r'\b(amana|wakala)\b', low): out('WARN', pid, 'mentions Amana or Wakala: only if asked; no saving/savings/saved in Amana copy')
    for w in RISKY:
        if w in low:
            lvl = 'ERROR' if w in ['guarantee', 'risk free', 'risk-free', 'no risk'] else 'WARN'
            out(lvl, pid, f'risky wording "{w.strip()}": check it is fair, clear and not misleading')
    if any(w in low for w in ['investor return', 'returns', 'yield', 'invest in']) and INVEST_OK not in low:
        out('ERROR', pid, 'possible investment promotion without the prescribed risk warning and bayuti.com/risk-warning')
    has_fig = re.search(r'£\s?\d|\d+(\.\d+)?\s?%|\d{1,3}(,\d{3})+', allt)
    if has_fig and not p['src']: out('ERROR', pid, 'figures in copy but no source on the card')
    for s in p['src']:
        if s not in S: out('ERROR', pid, f'unknown source key {s}')
    if any(w in low for w in APP_WORDS) and not p.get('p'): out('ERROR', pid, 'explains the app or CrowdtoLive® but is not flagged p:1')
    elif any(w in low for w in CTA_WORDS) and not p.get('p') and ('uses your' in low or 'shows how' in low): out('ERROR', pid, 'describes what the Bayuti Score does but is not flagged p:1')
    if p['ch'] == 'fb' and 'group' in p.get('fmt', '').lower() and 'work at bayuti' not in low:
        out('ERROR', pid, 'Facebook group post must come from a named team member who says they work at Bayuti')
    if re.search(r'\b(wine|beer|champagne|prosecco|cocktail|pint)\b', low): out('ERROR', pid, 'alcohol reference')

print(f'\n{len(P)} posts checked, {errs} errors')
sys.exit(1 if errs else 0)
