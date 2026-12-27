#!/usr/bin/env python3
"""Living Blueprint GitHub profile sheets — hand-made, Camo-safe SVG pairs.
No scripts, no external refs, no foreignObject. Animation: SMIL only.
Halftone portrait = vector dots from portrait luminance.
"""
import pathlib, html
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
PORTRAIT = pathlib.Path.home() / 'workspace/portfolio-site/assets/images/oil-painting-style-portrait-of-saeid-bagherian-w.webp'

SMILE = ('M28.47,25.06c1.09.67,4,.58,3.84-1.75S30.16,20.13,28.89,21C26.89,22.31,27.39,24.39,28.47,25.06Z'
 'M39.89,26.56c2.33.42,5.42-1.33,5.33-4.17S43.3,18,41,18.23c-2.83.33-4.75,2.41-4.41,4.33S37.56,26.14,39.89,26.56Z'
 'M50.56,31.73c-.25.08-9.5,3.91-14.34,4.58s-10.58-.92-14.5-2.92-7.91-7.58-7.91-7.58a25.91,25.91,0,0,1,2.25-1.33c.58-.25-.44-1.71-1-1.5-2.25.83-5.42,3-5.92,3.91S9.64,28,10.22,28s1.17-.84,1.5-1,2.42,3.08,5.92,8.5,4.75,7.25,8.33,9.33,7.84.67,12.42-2.17,12.67-9.16,13.25-9.5S50.81,31.64,50.56,31.73Z'
 'M51.85,27.48c-.44.12-1,1-.88,1.31a17.77,17.77,0,0,0,2.88,2.87c.37.13.81-.5,1.12-1S52.21,27.37,51.85,27.48Z')

PRODUCTS = [
 ("P-01","HooshSchools","FLAGSHIP / EDUCATION",
  ["Offline-first school platform — finance, deputies and",
   "student records without handing school data to a cloud",
   "hostage model."],
  "STATUS: PRE-PILOT  ·  TypeScript · React · Tauri"),
 ("P-02","CMS-Saeid","COMMERCE / SITE BUILDER",
  ["A complete store builder for Persian merchants —",
   "storefront, admin, payments, SMS, themes and an",
   "AI assistant in one system."],
  "STATUS: LIVE DEMO  ·  Laravel · React · Inertia · Tailwind"),
 ("P-03","Trader Assistant","FINTECH / DECISION TOOL",
  ["A trading workspace that replaces signal noise with",
   "structure: sessions clock, news and risk context in",
   "one view."],
  "STATUS: IN PROGRESS  ·  Mobile app · APIs · Trading UX"),
 ("P-04","Anonymous","PRIVACY / TELEGRAM",
  ["Anonymous conversation without exposing identities",
   "to other users. Privacy-first by design — honestly",
   "not end-to-end encrypted."],
  "STATUS: LIVE  ·  Telegram Bot · Mini App · TypeScript"),
 ("P-05","Engcraft","EDTECH / GAME",
  ["Kids learn English faster when practice feels like",
   "play — a voxel learning game with quests, quizzes",
   "and progression."],
  "STATUS: LIVE  ·  TypeScript · Web game"),
 ("P-06","irForexNews","AI AUTOMATION / NEWS",
  ["Live automation that turns forex news into fast,",
   "readable Persian briefings — pipeline, channel",
   "and quiz bot."],
  "STATUS: LIVE  ·  Telegram · AI pipeline"),
]

NOTES = [
 ("01","Proof before claims",["Live products, demos and honest",
   "status labels. Nothing here is","decorative data."]),
 ("02","Security from day one",["Privacy and data ownership are",
   "product features, not","afterthoughts."]),
 ("03","End to end",["Research, design, build, test,",
   "ship, maintain — one builder,","five disciplines."]),
 ("04","AI with a harness",["Agents inside gates, tests and",
   "documentation. Harness","engineering, not prompt luck."]),
 ("05","Product engineering",["Education platforms, commerce",
   "systems, trading tools and","AI-powered experiences."]),
 ("06","Full-stack architecture",["TypeScript, Laravel, React,",
   "Tauri, Telegram platforms —","chosen per problem."]),
]

THEMES = {
 'dark':  dict(bg1='#0d2c4e', bg2='#0a2440', ink='#dceefb', dim='#8fb8d8',
               line='#3d6d99', grid='rgba(140,190,230,0.13)', signal='#f0a13c',
               dot='#bfe2f5'),
 'light': dict(bg1='#f6f1e3', bg2='#efe7d3', ink='#123a5f', dim='#4d7396',
               line='#7d9dbd', grid='rgba(18,58,95,0.12)', signal='#c1440e',
               dot='#123a5f'),
}
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"

def esc(s): return html.escape(s, quote=True)

def halftone_dots(theme, x0, y0, w):
    """Vector dots. Light sheet: ink ∝ darkness. Dark sheet: pale ∝ lightness."""
    im = Image.open(PORTRAIT).convert('RGB')
    # same crop family as approved preview (517x920 -> 70,55,485,560), scaled to 720x1280
    crop = im.crop((97, 77, 675, 780))
    cols = 72
    rows = int(cols * crop.size[1] / crop.size[0])
    g = crop.convert('L').resize((cols, rows), Image.LANCZOS)
    g = ImageOps.autocontrast(g, cutoff=1)
    px = g.load()
    cell = w / cols
    parts = []
    for yy in range(rows):
        for xx in range(cols):
            lum = px[xx, yy] / 255.0
            v = lum if theme == 'dark' else 1 - lum
            r = (v ** 0.9) * cell * 0.54
            if r < 0.32:
                continue
            cx = x0 + xx * cell + cell / 2
            cy = y0 + yy * cell + cell / 2
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}"/>')
    return ''.join(parts), rows * cell

def sheet_open(t, w, h, title, desc):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">
<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>
<style>
 text{{font-family:{MONO};fill:{t['ink']}}}
 .dim{{fill:{t['dim']}}} .sig{{fill:{t['signal']}}}
 .sans{{font-family:{SANS}}}
 @media (prefers-reduced-motion: reduce){{ .anim{{display:none}} }}
</style>
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/>
 </linearGradient>
 <pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse">
  <path d="M22 0H0V22" fill="none" stroke="{t['grid']}" stroke-width="1"/>
 </pattern>
 <pattern id="grid2" width="110" height="110" patternUnits="userSpaceOnUse">
  <path d="M110 0H0V110" fill="none" stroke="{t['grid']}" stroke-width="1.4"/>
 </pattern>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<rect width="{w}" height="{h}" fill="url(#grid)"/>
<rect width="{w}" height="{h}" fill="url(#grid2)"/>
<rect x="14" y="14" width="{w-28}" height="{h-28}" fill="none" stroke="{t['line']}" stroke-width="1.6"/>
<rect x="20" y="20" width="{w-40}" height="{h-40}" fill="none" stroke="{t['line']}" stroke-width="0.6" opacity="0.55"/>
<g stroke="{t['dim']}" stroke-width="1.6" fill="none">
 <path d="M4 26V4h22"/><path d="M{w-26} 4h22v22"/><path d="M{w-4} {h-26}v22h-22"/><path d="M26 {h-4}H4v-22"/>
</g>'''

def strip(t, sheet_no, label):
    return f'''
<text x="44" y="52" font-size="14" letter-spacing="1.5" class="dim">DWG NO. <tspan fill="{t['ink']}" font-weight="700">SB-GH-01</tspan></text>
<text x="430" y="52" font-size="13" letter-spacing="1.5" text-anchor="middle" class="dim">{label}</text>
<text x="796" y="52" font-size="13" letter-spacing="1.5" text-anchor="end" class="dim">REV D · SHEET {sheet_no} / 03</text>
<line x1="36" y1="66" x2="804" y2="66" stroke="{t['line']}"/>'''

def hero(theme):
    t = THEMES[theme]; W, H = 840, 800
    dots, ph = halftone_dots(theme, 552, 118, 240)
    nodes = ''
    for i in range(6):
        x = 168 + i * 100
        nodes += (f'<rect x="{x-5}" y="655" width="10" height="10" fill="{t["bg1"]}" stroke="{t["ink"]}" stroke-width="1.6"/>'
                  f'<text x="{x}" y="642" font-size="13" text-anchor="middle" class="dim">P-0{i+1}</text>')
    return sheet_open(t, W, H, 'Saeid Bagherian — Product Builder and AI Engineer',
        'Living Blueprint sheet 1: identity, halftone portrait, signal path from idea to income through six products.') + strip(t, '01', 'PROFILE — ARRANGEMENT') + f'''
<text x="48" y="112" font-size="15" letter-spacing="4" class="dim">GENERAL ARRANGEMENT — THE BUILDER</text>
<text x="46" y="182" font-size="66" font-weight="800" class="sans" letter-spacing="1">SAEID</text>
<text x="46" y="248" font-size="66" font-weight="800" class="sans" letter-spacing="1">BAGHERIAN</text>
<text x="48" y="292" font-size="20" letter-spacing="3">PRODUCT BUILDER <tspan class="sig">&amp;</tspan> AI ENGINEER</text>
<g stroke="{t['line']}"><line x1="48" y1="330" x2="196" y2="330"/><line x1="392" y1="330" x2="500" y2="330"/></g>
<path d="M48 330l12-4v8zM500 330l-12-4v8z" fill="{t['signal']}"/>
<text x="294" y="335" font-size="14" letter-spacing="3" text-anchor="middle" class="dim">FROM IDEA TO INCOME</text>
<text x="48" y="382" font-size="20">From idea to income — I design, build,</text>
<text x="48" y="412" font-size="20">and ship it. Real products end to end:</text>
<text x="48" y="452" font-size="19" class="dim">education platforms, commerce systems,</text>
<text x="48" y="480" font-size="19" class="dim">trading tools and AI-powered experiences.</text>
<text x="48" y="524" font-size="17" class="dim">سعید باقریان — از ایده تا درآمد</text>
<g font-size="13" letter-spacing="1.5" class="dim">
 <text x="48" y="576">DISCIPLINES</text><text x="222" y="576">SYSTEMS</text><text x="352" y="576">METHOD</text>
</g>
<g font-size="14.5" font-weight="700">
 <text x="48" y="600">05 — ONE BUILDER</text><text x="222" y="600">06 PRODUCTS</text><text x="352" y="600">PROOF BEFORE CLAIMS</text>
</g>
<rect x="540" y="100" width="264" height="{ph+58:.0f}" fill="none" stroke="{t['line']}" stroke-width="1.6"/>
<g fill="{t['dot']}">{dots}</g>
<g font-size="12">
 <circle cx="578" cy="100" r="13" fill="{t['bg1']}" stroke="{t['line']}" stroke-width="1.6"/>
 <circle cx="766" cy="100" r="13" fill="{t['bg1']}" stroke="{t['line']}" stroke-width="1.6"/>
 <text x="578" y="104" text-anchor="middle">A</text><text x="766" y="104" text-anchor="middle">A</text>
</g>
<text x="552" y="{118+ph+30:.0f}" font-size="12.5" letter-spacing="1.5" class="dim">FIG. 1 — THE BUILDER</text>
<text x="792" y="{118+ph+30:.0f}" font-size="12.5" letter-spacing="1.5" text-anchor="end" class="dim">HALFTONE · SEC A-A</text>
<text x="48" y="618" font-size="13" letter-spacing="3" class="dim">SIGNAL PATH — SIX PRODUCTS, ONE LINE</text>
<line x1="84" y1="660" x2="756" y2="660" stroke="{t['line']}" stroke-width="1.6"/>
<line class="anim" x1="84" y1="660" x2="756" y2="660" stroke="{t['signal']}" stroke-width="2.2" stroke-dasharray="6 10">
 <animate attributeName="stroke-dashoffset" from="32" to="0" dur="1.6s" repeatCount="indefinite"/>
</line>
<circle cx="84" cy="660" r="11" fill="none" stroke="{t['signal']}" stroke-width="2"/>
<circle cx="756" cy="660" r="11" fill="none" stroke="{t['signal']}" stroke-width="2"/>
<circle class="anim" r="4.5" fill="{t['signal']}">
 <animateMotion dur="7s" repeatCount="indefinite" path="M84 660 H756"/>
</circle>
{nodes}
<text x="84" y="694" font-size="15" font-weight="700" text-anchor="middle">IDEA</text>
<text x="756" y="694" font-size="15" font-weight="700" text-anchor="middle">INCOME</text>
<line x1="36" y1="726" x2="804" y2="726" stroke="{t['line']}"/>
<text x="44" y="754" font-size="13" letter-spacing="2" class="dim">SHEET 01 — IDENTITY</text>
<text x="796" y="754" font-size="13" letter-spacing="2" text-anchor="end" class="dim">NEXT: SYSTEM DIAGRAM →</text>
</svg>'''

def system(theme):
    t = THEMES[theme]; W, H = 840, 1210
    blocks = ''
    y = 168
    for code, name, sector, desc, annot in PRODUCTS:
        lines = ''.join(f'<text x="118" y="{y+66+i*27}" font-size="19">{esc(l)}</text>' for i, l in enumerate(desc))
        blocks += f'''
<rect x="64" y="{y+6}" width="12" height="12" fill="{t['bg1']}" stroke="{t['ink']}" stroke-width="1.8"/>
<text x="118" y="{y+18}" font-size="15" font-weight="700" class="sig">{code}</text>
<text x="176" y="{y+20}" font-size="29" font-weight="800" class="sans">{esc(name)}</text>
<text x="796" y="{y+18}" font-size="14" letter-spacing="2" text-anchor="end" class="dim">{sector}</text>
{lines}
<text x="118" y="{y+66+len(desc)*27+6}" font-size="15.5" letter-spacing="1" class="dim">{esc(annot)}</text>
<line x1="118" y1="{y+160}" x2="796" y2="{y+160}" stroke="{t['line']}" stroke-dasharray="2 5" opacity="0.7"/>'''
        y += 168
    return sheet_open(t, W, H, 'System diagram — six products on one signal path',
        'HooshSchools pre-pilot, CMS-Saeid live demo, Trader Assistant in progress, Anonymous live and honestly not end-to-end encrypted, Engcraft live, irForexNews live.') + strip(t, '02', 'SYSTEM DIAGRAM') + f'''
<text x="48" y="112" font-size="15" letter-spacing="4" class="dim">SYSTEM DIAGRAM — SIX PRODUCTS ON ONE SIGNAL PATH</text>
<text x="48" y="148" font-size="17" class="dim">Status is written on the drawing, not decorated. Read it as drawn.</text>
<line x1="70" y1="168" x2="70" y2="{y-20}" stroke="{t['line']}" stroke-width="1.8"/>
<rect class="anim" x="65.5" y="168" width="9" height="9" fill="{t['signal']}">
 <animate attributeName="y" values="168;{y-32};168" dur="12s" repeatCount="indefinite"/>
 <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.05;0.95;1" dur="12s" repeatCount="indefinite"/>
</rect>
{blocks}
<text x="44" y="{H-46}" font-size="13" letter-spacing="2" class="dim">SHEET 02 — SELECTED PRODUCTS</text>
<text x="796" y="{H-46}" font-size="13" letter-spacing="2" text-anchor="end" class="dim">NEXT: GENERAL NOTES →</text>
</svg>'''

def notes(theme):
    t = THEMES[theme]; W, H = 840, 960
    cells = ''
    for i, (no, title, desc) in enumerate(NOTES):
        x = 48 if i % 2 == 0 else 440
        y = 150 + (i // 2) * 128
        lines = ''.join(f'<text x="{x+44}" y="{y+34+j*24}" font-size="16.5" class="dim">{esc(l)}</text>' for j, l in enumerate(desc))
        cells += f'''
<text x="{x}" y="{y}" font-size="17" font-weight="700" class="sig">{no}</text>
<text x="{x+44}" y="{y}" font-size="20" font-weight="800" class="sans">{esc(title)}</text>
{lines}'''
    rev = [('A','Intake — goal, title, showcase and red lines locked','S.B.'),
           ('B','Three template concepts — rejected: vibe-coding feel','S.B.'),
           ('C','Special directions — blueprint sheet chosen','S.B.'),
           ('D','Living Blueprint package — sheets, README, setup plan','S.B.')]
    rows = ''
    for i, (r, d, by) in enumerate(rev):
        y = 596 + i * 34
        rows += f'''
<line x1="48" y1="{y-22}" x2="792" y2="{y-22}" stroke="{t['line']}" opacity="0.7"/>
<text x="64" y="{y}" font-size="16" font-weight="700">{r}</text>
<text x="130" y="{y}" font-size="16">{esc(d)}</text>
<text x="776" y="{y}" font-size="16" text-anchor="end">{by}</text>'''
    refs = [('REF-01 — WEBSITE','saead.ir'),('REF-02 — X','@Saeiid'),
            ('REF-03 — TELEGRAM','@asaead'),('REF-04 — INSTAGRAM','@DT.Saead')]
    refcells = ''
    for i, (label, handle) in enumerate(refs):
        x = 48 + i * 186
        refcells += f'''
<rect x="{x}" y="788" width="186" height="76" fill="none" stroke="{t['line']}"/>
<text x="{x+12}" y="814" font-size="11.5" letter-spacing="1" class="dim">{label}</text>
<text x="{x+12}" y="844" font-size="17" font-weight="700">{handle}</text>'''
    return sheet_open(t, W, H, 'General notes, revision table and title block',
        'Build principles, drawing revision history, contact references and maker mark.') + strip(t, '03', 'GENERAL NOTES') + f'''
<text x="48" y="112" font-size="15" letter-spacing="4" class="dim">GENERAL NOTES — HOW THIS BUILDER WORKS</text>
{cells}
<text x="48" y="552" font-size="15" letter-spacing="4" class="dim">REVISION TABLE</text>
<text x="64" y="574" font-size="12.5" letter-spacing="2" class="dim">REV</text>
<text x="130" y="574" font-size="12.5" letter-spacing="2" class="dim">DESCRIPTION</text>
<text x="776" y="574" font-size="12.5" letter-spacing="2" text-anchor="end" class="dim">BY</text>
{rows}
<line x1="48" y1="722" x2="792" y2="722" stroke="{t['line']}"/>
<rect x="48" y="736" width="196" height="52" fill="none" stroke="{t['line']}"/>
<text x="60" y="756" font-size="11.5" letter-spacing="1.5" class="dim">DRAWN BY</text>
<text x="60" y="778" font-size="16.5" font-weight="700">Saeid Bagherian</text>
<rect x="244" y="736" width="412" height="52" fill="none" stroke="{t['line']}"/>
<text x="256" y="756" font-size="11.5" letter-spacing="1.5" class="dim">TITLE</text>
<text x="256" y="778" font-size="16.5" font-weight="700">Product Builder &amp; AI Engineer</text>
<rect x="656" y="736" width="136" height="52" fill="none" stroke="{t['line']}"/>
<text x="724" y="756" font-size="11.5" letter-spacing="1.5" text-anchor="middle" class="dim">MAKER'S MARK</text>
<path d="{SMILE}" transform="translate(692 752) scale(1.05)" fill="{t['ink']}"/>
{refcells}
<text x="44" y="{H-40}" font-size="13" letter-spacing="2" class="dim">END OF DRAWING — SB-GH-01 REV D</text>
<text x="796" y="{H-40}" font-size="13" letter-spacing="2" text-anchor="end" class="dim">سعید باقریان</text>
</svg>'''

def avatar():
    im = Image.open(PORTRAIT).convert('RGB')  # 720x1280
    sq = im.crop((0, 30, 720, 750)).resize((600, 600), Image.LANCZOS)
    sq.save(ASSETS / 'avatar.png', optimize=True)

if __name__ == '__main__':
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in ('dark', 'light'):
        for name, fn in [('hero', hero), ('system', system), ('notes', notes)]:
            p = ASSETS / f'{name}-{theme}.svg'
            p.write_text(fn(theme), encoding='utf-8')
            print(p.name, p.stat().st_size)
    avatar()
    print('avatar.png', (ASSETS / 'avatar.png').stat().st_size)
