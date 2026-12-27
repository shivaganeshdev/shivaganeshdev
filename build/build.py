"""Builds the animated SVGs in assets/. Needs: pip install fonttools brotli, and ImageMagick.
Fonts: Bricolage Grotesque and Space Mono (both SIL Open Font License)."""
import base64, io, re, subprocess
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).parent; OUT = HERE.parent/'assets'
WORK = Path.home()/'Projects/Slick-portfolio/public/work'
INK, PAPER, PAPER2, LIME = '#000', '#f6f6f3', '#ecece7', '#66f400'
EASE = 'cubic-bezier(.2,.8,.2,1)'

def bric(wdth, wght):
    f = TTFont(HERE/'bricolage.woff2', recalcTimestamp=False); ax = {a.axisTag: None for a in f['fvar'].axes}
    ax.update(wdth=wdth, wght=wght)
    return instantiateVariableFont(f, ax)
FONTS = {'D': bric(75, 800), 'B': bric(100, 600), 'M': TTFont(HERE/'spacemono.woff2', recalcTimestamp=False)}

def width(t, font, size, ls=0):
    f = FONTS[font]; cm, hm = f.getBestCmap(), f['hmtx']
    return sum(hm[cm[ord(c)]][0] for c in t)*size/f['head'].unitsPerEm + ls*len(t)

def face(used):
    css = ''
    for k, chars in used.items():
        if not chars: continue
        b = io.BytesIO(); FONTS[k].save(b); b.seek(0); f = TTFont(b, recalcTimestamp=False)
        s = Subsetter(); s.populate(text=''.join(chars)); s.subset(f)
        f.flavor = 'woff2'; o = io.BytesIO(); f.save(o)
        css += f"@font-face{{font-family:{k};src:url(data:font/woff2;base64,{base64.b64encode(o.getvalue()).decode()})}}"
    return css

class Svg:
    def __init__(s, w, h, alt): s.w, s.h, s.alt, s.b, s.css, s.used = w, h, alt, [], '', {k: set() for k in FONTS}
    def add(s, x): s.b.append(x)
    def text(s, x, y, t, font, size, fill=INK, ls=0, extra=''):
        s.used[font] |= set(t); t = t.replace('&', '&amp;')
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{fill}" letter-spacing="{ls}" {extra}>{t}</text>')
    def paper(s, r=0):
        s.add(f'<defs><pattern id="p" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1.2" cy="1.2" r="1.1" fill="#000" opacity=".16"/></pattern></defs>'
              f'<rect width="{s.w}" height="{s.h}" fill="{PAPER}"/><rect width="{s.w}" height="{s.h}" fill="url(#p)"/>')
    def card(s, x, y, w, h, fill='#fff', r=18, sh=6):
        s.add(f'<rect x="{x+sh}" y="{y+sh}" width="{w}" height="{h}" rx="{r}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="#000" stroke-width="3"/>')
    def save(s, name):
        # -still files are for people who turn motion off (picked by <picture> in the README)
        for suffix, css in (('', RISE+s.css+'@media (prefers-reduced-motion:reduce){*{animation:none!important}.off{display:none}}'), ('-still', '.off{display:none}')):
          body = ''.join(s.b) if not suffix else re.sub(r'<animate[^>]*/>', '', ''.join(s.b))
          (OUT/f'{name}{suffix}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" aria-label="{s.alt}">'
            f'<style>{face(s.used)}{css}</style>{body}</svg>')

RISE = f'.r{{animation:r .7s {EASE} both}}@keyframes r{{from{{opacity:0;transform:translateY(28px)}}}}'

def hero(name, w, h, lines, size, x, pill, psize):
    s = Svg(w, h, 'Shivaganesh Gajavelli. Full-stack and AI engineer who ships.'); s.paper()
    s.css = (f'.wipe{{transform-box:fill-box;transform-origin:left;animation:w .5s {EASE} 2.15s both}}@keyframes w{{from{{transform:scaleX(0)}}}}'
             '.ping{transform-box:fill-box;transform-origin:center;animation:g 1.8s ease-out infinite}@keyframes g{from{opacity:.8}to{transform:scale(2.6);opacity:0}}'
             f'.cover{{animation:c .75s {EASE} 1.15s both}}@keyframes c{{to{{transform:translateX({w+h*.95+60:.0f}px)}}}}'
             f'.streak{{animation:k .6s {EASE} both}}@keyframes k{{from{{transform:translateX(-80px);opacity:0}}}}')
    pw = width(pill, 'M', psize, 1) + psize*3.4; ph = psize*2.3; top = x*.75
    s.add('<g class="r" style="animation-delay:1.5s">')
    s.add(f'<rect x="{x}" y="{top}" width="{pw:.1f}" height="{ph}" rx="{ph/2}" fill="#fff" stroke="#000" stroke-width="3"/>')
    cx, cy = x+psize*1.3, top+ph/2
    s.add(f'<circle class="ping off" cx="{cx}" cy="{cy}" r="{psize*.36}" fill="{LIME}"/><circle cx="{cx}" cy="{cy}" r="{psize*.36}" fill="{LIME}" stroke="#000" stroke-width="2.5"/>')
    s.text(x+psize*2.3, top+ph/2+psize*.34, pill, 'M', psize, ls=1); s.add('</g>')
    y = top+ph+size*.98
    for i, l in enumerate(lines):
        last = i == len(lines)-1
        s.add(f'<g class="r" style="animation-delay:{1.6+i*.14:.2f}s">')
        s.text(x, y, l, 'D', size, ls=-1)
        if last:
            mx = x+width(l+' ', 'D', size, -1); mw = width('SHIPS.', 'D', size, -1)+size*.24
            s.add(f'<rect class="wipe" x="{mx:.1f}" y="{y-size*.8:.1f}" width="{mw:.1f}" height="{size*.92:.1f}" fill="{LIME}"/>')
            s.text(mx+size*.12, y, 'SHIPS.', 'D', size, ls=-1)
        s.add('</g>'); y += size*.96
    # same boot splash as the portfolio, leaving as a skewed wipe
    n = 'SHIVAGANESH'; ns = w*.105; nw = width(n, 'D', ns); sx = (w-nw)/2+ns*.45
    s.add(f'<g class="cover off"><path d="M-{h*.45} 0H{w+h*.45}L{w} {h}H-{h*.9}Z"/><path d="M-{h*.45-26} 0h-26l-{h*.45} {h}h26Z" fill="{LIME}"/><g class="streak"><path d="M{sx-ns*.85:.1f} {h/2-ns*.12:.1f}h{ns*.7:.1f}l-{ns*.1:.1f} {ns*.2:.1f}h-{ns*.7:.1f}Z" fill="{LIME}"/></g>')
    s.text(sx, h/2+ns*.33, n, 'D', ns, PAPER); s.add('</g>'); s.save(name)

STATS = [('TEAM', '12', 'people led at Next360'), ('MOBILE', '84', 'Expo screens built'), ('QUALITY', '2,600+', 'tests in six projects'), ('LAUNCH', '~30', 'early customers')]
def stats(name, w, cols):
    m = 24; gap = 26; cw = (w-2*m-(cols-1)*gap)/cols; ch = 190; rows = 4//cols; h = 2*m+rows*ch+(rows-1)*gap
    s = Svg(w, h, 'Led a team of 12 at Next360. 84 Expo screens. 2,600+ tests across six projects. About 30 early customers.'); s.paper()
    s.css = '.t{transform-box:fill-box;transform-origin:center;animation:t 6s ease-in-out infinite}@keyframes t{0%,100%{transform:rotate(-1.1deg)}50%{transform:rotate(1.1deg)}}'
    for i, (k, n, l) in enumerate(STATS):
        x = m+(i%cols)*(cw+gap); y = m+(i//cols)*(ch+gap)
        s.add(f'<g class="r" style="animation-delay:{.15+i*.12:.2f}s"><g class="t" style="animation-delay:-{i*1.5}s">'); s.card(x, y, cw, ch, LIME if i == 2 else '#fff')
        s.text(x+22, y+40, k, 'M', 18, ls=2); s.text(x+20, y+122, n, 'D', 92, ls=-1); s.text(x+22, y+162, l, 'B', 21); s.add('</g></g>')
    s.save(name)

def flow(name, wide):
    """One 6s loop: order placed, parcels reach the vendors together, then each delivery finishes on its own time."""
    w, h = (1200, 426) if wide else (600, 736)
    s = Svg(w, h, 'How a Next360 order works: one order is split per vendor, and each vendor has its own delivery and payout.'); s.paper()
    T = 'dur="6s" repeatCount="indefinite"'
    def anim(attr, frames, tag='animate'):
        ts, vs = zip(*frames)
        return f'<{tag} attributeName="{attr}" values="{";".join(map(str, vs))}" keyTimes="{";".join(map(str, ts))}" {T}/>'
    def glow(t0, t1): return anim('fill', [(0, '#fff'), (t0, '#fff'), (round(t0+.02, 3), LIME), (t1, LIME), (round(t1+.05, 3), '#fff'), (1, '#fff')])
    def node(x, y, bw, bh, label, subs, fill='#fff', a='', text_h=0):
        s.add(f'<rect x="{x+5}" y="{y+5}" width="{bw}" height="{bh}" rx="16"/><rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="16" fill="{fill}" stroke="#000" stroke-width="3">{a}</rect>')
        block = 26+27*len(subs); ty = y+((text_h or bh)-block)/2+25
        s.text(x+18, ty, label, 'D', 34)
        for k, t in enumerate(subs): s.text(x+19, ty+27+k*27, t, 'B', 19)
    def tick(cx, cy, t):
        fr = lambda a, b: [(0, a), (t, a), (round(t+.025, 3), b), (.93, b), (.97, a), (1, a)]
        s.add(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{LIME}" stroke="#000" stroke-width="3">{anim("fill", fr(PAPER2, LIME))}</circle>'
              f'<path d="M{cx-7} {cy+.5}l5 5.500 9-11" fill="none" stroke="#000" stroke-width="3.500" pathLength="1" stroke-dasharray="1 2">{anim("stroke-dashoffset", fr(1.05, 0))}</path>')
    def parcel(path, t0, t1):
        # hidden while parked: it starts and ends behind a card
        s.add(f'<g class="off"><g opacity="0"><rect x="-13" y="-13" width="26" height="26" rx="6" fill="{LIME}" stroke="#000" stroke-width="3"/><path d="M-13-3H13M0-13V-3" stroke="#000" stroke-width="2.500"/>'
              f'<animateMotion path="{path}" calcMode="spline" keyPoints="0;0;1;1" keyTimes="0;{t0};{t1};1" keySplines="0 0 1 1;.45 0 .25 1;0 0 1 1" {T}/>'
              f'<animate attributeName="opacity" calcMode="discrete" values="0;1;0" keyTimes="0;{t0};{t1}" {T}/></g></g>')
    if wide:
        a = (40, 163, 230, 100); V = [(430, 40+i*125, 270, 96) for i in range(3)]; D = [(860, 40+i*125, 300, 96) for i in range(3)]; ay = a[1]+50
        legs = [(f'M240 {ay}H290C360 {ay} 350 {v[1]+48} 420 {v[1]+48}H460', f'M670 {v[1]+48}H890') for v in V]
    else:
        a = (183, 28, 230, 100); V = [(16+i*194, 270, 176, 96) for i in range(3)]; D = [(16+i*194, 508, 176, 188) for i in range(3)]
        legs = [(f'M298 100V150C298 215 {v[0]+88} 195 {v[0]+88} 255V300', f'M{v[0]+88} 340V540') for v in V]
    for p1, p2 in legs: s.add(f'<path d="{p1}" fill="none" stroke="#000" stroke-width="3"/><path d="{p2}" fill="none" stroke="#000" stroke-width="3"/>')
    leave = [.40, .45, .50]
    for (p1, p2), t in zip(legs, leave): parcel(p1, .06, .28); parcel(p2, t, round(t+.2, 3))
    s.add(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;3 3;0 0;0 0" keyTimes="0;.03;.07;1" {T}/>'); node(*a, 'ONE ORDER', ['one checkout'], LIME); s.add('</g>')
    for i, (v, d, t) in enumerate(zip(V, D, leave)):
        node(*v, f'VENDOR {"ABC"[i]}', ['packs its part'], a=glow(.205, t))
        if wide: node(*d, 'OWN DELIVERY', ['own refund and payout']); tick(d[0]+d[2]-34, d[1]+34, round(t+.14, 3))
        else: node(*d, 'DELIVERY', ['own refund', 'own payout'], text_h=130); tick(d[0]+36, d[1]+d[3]-36, round(t+.14, 3))
    s.save(name)

# Product panels: each product is two 552x210 cards, side by side on desktop and stacked on phones.
LOOP = 7
def an(attr, *frames, tag='animate', extra=''):
    ts, vs = zip(*frames); sp = ';'.join(['.3 .6 .2 1']*(len(ts)-1))
    return f'<{tag} attributeName="{attr}" {extra} calcMode="spline" values="{";".join(map(str, vs))}" keyTimes="{";".join(map(str, ts))}" keySplines="{sp}" dur="{LOOP}s" repeatCount="indefinite"/>'
def move(*frames): return an('transform', *frames, tag='animateTransform', extra='type="translate"')
def on(t, a, b, d=.04): return [(0, a), (t, a), (round(t+d, 3), b), (.93, b), (.97, a), (1, a)]
def box(s, x, y, w, h, fill='#fff', r=10, a='', sw=3, more=''): s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="#000" stroke-width="{sw}" {more}>{a}</rect>')
def mark(s, cx, cy, t, r=16):
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{LIME}" stroke="#000" stroke-width="3">{an("fill", *on(t, PAPER2, LIME))}</circle>'
          f'<path d="M{cx-7} {cy+.5}l5 5.500 9-11" fill="none" stroke="#000" stroke-width="3.500" pathLength="1" stroke-dasharray="1 2">{an("stroke-dashoffset", *on(t, 1.05, 0))}</path>')

def expiry(s):
    s.text(22, 38, 'EARLIEST EXPIRY SELLS FIRST', 'M', 17, ls=.5)
    s.add('<rect x="418" y="66" width="112" height="116" rx="12" fill="none" stroke="#000" stroke-width="3" stroke-dasharray="8 7"/>'); s.text(447, 134, 'SOLD', 'D', 32)
    for x, m, to in ((22, 'JUN', 128), (150, 'MAR', 128), (278, 'JAN', 140)):
        jan = m == 'JAN'; t = .15 if jan else .36
        s.add(f'<g><g>{move((0, "0 0"), (t, "0 0"), (t+.14, f"{to} 0"), (.92, f"{to} 0"), (.921, "0 0"), (1, "0 0"))}{an("opacity", (0, 0), (.05, 1), (.88, 1), (.92, 0), (1, 0))}')
        box(s, x, 66, 112, 116, LIME if jan else '#fff', 12); s.text(x+20, 128, m, 'D', 46); s.text(x+21, 158, 'expiry', 'B', 19); s.add('</g></g>')
def ledger(s):
    s.text(22, 38, 'EVERY INVOICE BALANCES', 'M', 17, ls=.5); s.text(22, 100, 'DEBIT', 'D', 34); s.text(22, 166, 'CREDIT', 'D', 34)
    def bar(x, y, w, fill, label, t):
        box(s, x, y, w, 48, fill, 8, an('width', (0, 0), (t, 0), (t+.14, w), (.92, w), (.96, 0), (1, 0)))
        s.text(x+14, y+31, label, 'B', 20, extra='', fill=INK); s.b[-1] = s.b[-1].replace('</text>', an('opacity', *on(t+.1, 0, 1))+'</text>')
    bar(138, 64, 328, LIME, 'customer pays', .08); bar(138, 130, 238, '#fff', 'sales', .28); bar(376, 130, 90, PAPER2, 'GST', .42); mark(s, 506, 121, .6, 18)

def dedupe(s):
    s.text(22, 38, 'DUPLICATE STORIES REMOVED', 'M', 17, ls=.5)
    for i, (a, b) in enumerate((('STORY A', 'source 1'), ('STORY B', 'source 2'), ('STORY A', 'source 3'))):
        y = 56+i*46; dup = i == 2; t = .06+i*.09
        s.add(f'<g><g>{an("opacity", (0, 0), (t, 0), (t+.05, 1), (.92, 1), (.96, 0), (1, 0))}<g opacity="{.35 if dup else 1}">{an("opacity", *on(.46, 1, .35)) if dup else ""}')
        box(s, 22, y, 508, 38, '#fff', 9, an('fill', (0, '#fff'), (.34, '#fff'), (.38, LIME), (.5, LIME), (.56, '#fff'), (1, '#fff')) if a == 'STORY A' else '')
        s.text(38, y+28, a, 'D', 27); s.text(140, y+26, b, 'B', 19); s.add('</g>')
        if dup:
            s.add(f'<path d="M34 {y+19}H{38+width("STORY A", "D", 27)+6:.0f}" stroke="#000" stroke-width="4" pathLength="1" stroke-dasharray="1 2">{an("stroke-dashoffset", *on(.44, 1.05, 0))}</path><g>{an("opacity", *on(.48, 0, 1))}'); s.text(428, y+26, 'removed', 'B', 19); s.add('</g>')
        s.add('</g></g>')
def summary(s):
    s.text(22, 38, 'TAGGED, THEN SUMMARISED', 'M', 17, ls=.5)
    for x, l, t in ((22, 'District', .3), (152, 'Representative', .4)):
        w = width(l, 'B', 21)+36; s.add(f'<g>{an("opacity", *on(t, 0, 1))}<g>{move((0, "0 14"), (t, "0 14"), (t+.05, "0 0"), (1, "0 0"))}'); box(s, x, 56, round(w), 42, LIME, 21); s.text(x+18, 84, l, 'B', 21); s.add('</g></g>')
    for i, w in enumerate((508, 470, 300)):
        t = .52+i*.08; s.add(f'<rect x="22" y="{118+i*27}" width="{w}" height="13" rx="6.500">{an("width", (0, 0), (t, 0), (t+.09, w), (.93, w), (.97, 0), (1, 0))}</rect>')

def call(s):
    s.text(22, 38, 'A PATIENT CALLS', 'M', 17, ls=.5); hs = [18, 34, 58, 40, 70, 46, 26, 52, 74, 38, 60, 30, 48, 66, 36, 22, 54, 72, 44, 28, 50, 34, 20]
    for i, h in enumerate(hs):
        x = 28+i*22; a = max(8, h*.3)
        s.add(f'<rect x="{x}" y="{96-h/2}" width="11" height="{h}" rx="5.500"><animate attributeName="height" values="{h};{a};{h}" dur="{.9+(i%5)*.17:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{96-h/2};{96-a/2};{96-h/2}" dur="{.9+(i%5)*.17:.2f}s" repeatCount="indefinite"/></rect>')
    box(s, 22, 146, 508, 44, LIME, 22); t = 'fixed rules check it before the LLM'; s.text(276-width(t, 'B', 21)/2, 175, t, 'B', 21)
def routes(s):
    s.text(22, 38, 'THEN ONE OF THREE THINGS HAPPENS', 'M', 17, ls=.5)
    for i, (a, b) in enumerate((('EMERGENCY', 'fixed script, word for word'), ('KNOWN QUESTION', "the clinic's own answer"), ('NOT SURE', 'staff call back'))):
        y = 56+i*46; t = .06+i*.3; e = round(t+.24, 2)
        f = [(0, '#fff')]+([(t, '#fff')])+[(t+.03, LIME), (e, LIME), (round(e+.03, 2), '#fff')]+([(1, '#fff')])
        box(s, 22, y, 508, 38, '#fff', 9, an('fill', *f)); s.text(38, y+28, a, 'D', 27); s.text(256, y+26, b, 'B', 19)

def safe(s):
    s.text(22, 38, 'SAFE: FIXED AUTOMATICALLY', 'M', 17, ls=.5)
    for i, l in enumerate(('Missing alt text', 'Missing description')):
        y = 60+i*66; box(s, 22, y, 508, 54, '#fff', 11); s.text(42, y+35, l, 'B', 23); mark(s, 498, y+27, .12+i*.13)
def risky(s):
    s.text(22, 38, 'RISKY: WAITS FOR THE CLIENT', 'M', 17, ls=.5); box(s, 22, 60, 508, 54, '#fff', 11); s.text(42, 95, 'Change a page URL', 'B', 23); mark(s, 498, 87, .7)
    press = move((0, '0 0'), (.58, '0 0'), (.61, '4 4'), (.65, '0 0'), (1, '0 0'))
    s.add('<rect x="26" y="134" width="200" height="50" rx="25"/><g>'+press); box(s, 22, 130, 200, 50, LIME, 25); s.text(122-width('APPROVE', 'D', 30)/2, 166, 'APPROVE', 'D', 30); s.add('</g>')
    s.add(f'<g class="off"><g>{move((0, "330 4"), (.36, "330 4"), (.55, "196 0"), (.72, "196 0"), (.88, "330 4"), (1, "330 4"))}<path d="M0 156l0 34 8-7 6 13 8-4-6-12 11-1Z" fill="#fff" stroke="#000" stroke-width="3" stroke-linejoin="round"/></g></g>')

def timer(s):
    s.text(22, 38, 'THE SERVER HOLDS THE TIMER', 'M', 17, ls=.5)
    s.add(f'<circle cx="84" cy="124" r="56" fill="#fff" stroke="#000" stroke-width="3"/><path d="M84 124V80" stroke="#000" stroke-width="6" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" values="0 84 124;360 84 124" dur="{LOOP}s" repeatCount="indefinite"/></path><circle cx="84" cy="124" r="7" fill="{LIME}" stroke="#000" stroke-width="3"/>')
    for i in range(3):
        x = 172+i*124; t = .04+i*.3
        box(s, x, 78, 100, 92, '#fff', 12, an('fill', (0, '#fff'), (t, '#fff'), (t+.04, LIME), (.94, LIME), (.98, '#fff'), (1, '#fff')))
        s.text(x+16, 124, f'{i+1}', 'D', 44); s.text(x+16, 154, 'section', 'B', 18)
        if i < 2: s.add(f'<path d="M{x+106} 124h11m-5-6l6 6-6 6" fill="none" stroke="#000" stroke-width="3"/>')
def sandbox(s):
    s.text(22, 38, 'HIDDEN TESTS STAY ON THE SERVER', 'M', 17, ls=.5)
    s.add('<path d="M190 125H330" stroke="#000" stroke-width="3"/>')
    s.add(f'<g class="off"><g>{move((0, "150 0"), (.12, "150 0"), (.34, "350 0"), (1, "350 0"))}<rect x="-19" y="111" width="50" height="28" rx="7" fill="{LIME}" stroke="#000" stroke-width="3"/>'); s.text(-10, 131, 'code', 'B', 15); s.add('</g></g>')
    box(s, 22, 64, 170, 122, '#fff', 12); s.text(40, 104, 'BROWSER', 'D', 32)
    for i, w in enumerate((118, 84, 102)): s.add(f'<rect x="40" y="{120+i*18}" width="{w}" height="9" rx="4.500"/>')
    box(s, 320, 64, 210, 122, '#fff', 12); s.text(338, 104, 'SANDBOX', 'D', 32)
    for i in range(3): mark(s, 356+i*48, 148, .42+i*.1)

def product(name, alt, a, b):
    for phone in (0, 1):
        s = Svg(600 if phone else 1200, 498 if phone else 264, alt); s.paper()
        for i, f in enumerate((a, b)):
            x, y = (22, 24+i*234) if phone else (32+i*580, 24); s.add(f'<g transform="translate({x} {y})">'); s.card(0, 0, 552, 210); f(s); s.add('</g>')
        s.save(name+('-phone' if phone else ''))

def ticker(name, w):
    items = ['FASTAPI', 'NESTJS', 'NEXT.JS', 'REACT', 'EXPO', 'POSTGRESQL', 'PRISMA', 'REDIS', 'GEMINI', 'OPENAI', 'CLAUDE', 'PIPECAT', 'DOCKER']
    s = Svg(w, 96, 'Stack: '+', '.join(items)); s.add(f'<rect width="{w}" height="96"/>'); x = 24; one = []
    for t in items: one.append((x, t)); x += width(t, 'D', 50)+84
    total = x-24
    s.css = f'.m{{animation:m 26s linear infinite}}@keyframes m{{to{{transform:translateX(-{total:.1f}px)}}}}'; s.add('<g class="m">')
    for k in range(2):
        for ix, t in one:
            px = ix+k*total; s.text(px, 65, t, 'D', 50, PAPER); e = px+width(t, 'D', 50)+20
            s.add(f'<path d="M{e+8:.1f} 40h38l-8 15h-38Z" fill="{LIME}"/>')
    s.add('</g>'); s.save(name)

def button(name, label, fill):
    w0 = width(label, 'B', 24, .5); w = round(w0+110); s = Svg(w+8, 68, label)
    s.css = f'.z{{animation:z 5s {EASE} infinite}}@keyframes z{{0%,55%{{transform:translateX(-{w+60}px)}}75%,100%{{transform:translateX({w+60}px)}}}}'
    s.add(f'<clipPath id="c"><rect x="2" y="2" width="{w}" height="58" rx="29"/></clipPath><rect x="6" y="6" width="{w}" height="58" rx="29"/><rect x="2" y="2" width="{w}" height="58" rx="29" fill="{fill}"/>'
          f'<g clip-path="url(#c)"><path class="z off" d="M20 0h70l-26 64h-70Z" fill="{PAPER if fill == LIME else LIME}"/></g><rect x="2" y="2" width="{w}" height="58" rx="29" fill="none" stroke="#000" stroke-width="3"/>')
    s.text(28, 39, label, 'B', 24, ls=.5); cx = w-29
    s.add(f'<circle cx="{cx}" cy="31" r="21"/><path d="M{cx-7} 38l14-14m-11 0h11v11" fill="none" stroke="{LIME}" stroke-width="3.5"/>'); s.save(name)

def study(slug, title, sub):
    w, h = 580, 470; vx, vy, vw, vh = 14, 14, 544, 340
    img = subprocess.run(['magick', str(WORK/slug/'full.webp'), '-resize', '760x', '-quality', '62', 'webp:-'], capture_output=True, check=True).stdout
    iw, ih = map(int, subprocess.run(['magick', 'identify', '-format', '%w %h', 'webp:-'], input=img, capture_output=True, check=True).stdout.split())
    full = ih*vw/iw; move = full-vh; dur = max(14, move/90)
    s = Svg(w, h, f'{title}, {sub}: the full landing page scrolling')
    s.css = f'.s{{animation:s {dur:.0f}s ease-in-out infinite alternate}}@keyframes s{{0%,12%{{transform:none}}88%,100%{{transform:translateY(-{move:.0f}px)}}}}'
    s.card(vx-10, vy-10, 564, 452, '#fff', 18, 7)
    s.add(f'<clipPath id="c"><path d="M{vx-8.5} 340V22q0-16.500 16.500-16.500h528q16.500 0 16.500 16.500V340Z"/></clipPath><g clip-path="url(#c)"><g transform="translate({vx-8.5} 5.500) scale(1.0312)"><image class="s" width="{vw}" height="{full:.0f}" href="data:image/webp;base64,{base64.b64encode(img).decode()}"/></g></g><path d="M4 340H568" stroke="#000" stroke-width="3"/>')
    s.text(28, 398, title.upper(), 'D', 46); s.text(29, 430, sub, 'B', 22)
    s.add(f'<circle cx="524" cy="398" r="25" fill="{LIME}" stroke="#000" stroke-width="3"/><path d="M516 406l16-16m-12 0h12v12" fill="none" stroke="#000" stroke-width="3.500"/>'); s.save(slug)

for p in OUT.glob('*'): p.unlink()
PILL = 'CTO, NEXT360 / OPEN TO REMOTE ROLES'
hero('hero', 1200, 420, ['FULL-STACK & AI', 'ENGINEER WHO'], 126, 60, PILL, 21)
hero('hero-phone', 600, 420, ['FULL-STACK', '& AI ENGINEER', 'WHO'], 96, 34, PILL, 19)
stats('stats', 1200, 4); stats('stats-phone', 600, 2)
flow('flow', True); flow('flow-phone', False)
product('slixo', 'Slixo: the batch that expires first is sold first, and every invoice balances as debit and credit.', expiry, ledger)
product('nayak', 'Nayak: duplicate stories are removed, then each story is tagged to a district and representative and summarised.', dedupe, summary)
product('receptionist', 'AI phone receptionist: fixed rules check each call before the LLM. Emergencies get a fixed script, known questions get the clinic\u2019s own answer, anything else becomes a callback.', call, routes)
product('slickseo', 'SlickSEO: safe fixes are applied automatically. Risky changes wait until the client approves.', safe, risky)
product('exams', 'Proctored exams: the server holds the timer, sections only move forward, and code runs against hidden tests in a sandbox.', timer, sandbox)
ticker('stack', 1200); ticker('stack-phone', 600)
button('linkedin', 'LinkedIn', LIME); button('next360', 'next360.in', PAPER)
for a in [('arjun-photography', 'Arjun Studio', 'Product photographer'), ('aura-interiors', 'Aura Interiors', 'Interior design studio'), ('auracare-maternity', 'AuraCare', 'Maternity clinic'), ('astrix', 'Astrix', 'Space manufacturing')]: study(*a)
