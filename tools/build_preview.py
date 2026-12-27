#!/usr/bin/env python3
"""Final preview: mock GitHub profile page embedding the actual SVG sheets."""
import base64, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path.home() / 'workspace/your_files/github-design-blueprint-final-fa.html'

def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()

font = b64('/tmp/gd/asset0.woff2', 'font/woff2')
avatar = b64(ROOT / 'assets/avatar.png', 'image/png')
sheets = {f'{n}-{t}': b64(ROOT / f'assets/{n}-{t}.svg', 'image/svg+xml')
          for n in ('hero', 'system', 'notes') for t in ('dark', 'light')}

PRODUCTS = [
 ("P-01","HooshSchools","flagship / education","STATUS: PRE-PILOT",
  "Offline-first school platform — finance, deputies, and student records without handing school data to a cloud hostage model. TypeScript · React · Tauri."),
 ("P-02","CMS-Saeid","commerce / site builder","STATUS: LIVE DEMO",
  "A complete store builder for Persian merchants — storefront, admin, payments, SMS, themes, and an AI assistant in one system. Laravel · React · Inertia · Tailwind."),
 ("P-03","Trader Assistant","fintech / decision tool","STATUS: IN PROGRESS",
  "A trading workspace that replaces signal noise with structure: sessions clock, news, and risk context in one view. Mobile app · APIs · Trading UX."),
 ("P-04","Anonymous","privacy / Telegram","STATUS: LIVE",
  "Anonymous conversation without exposing identities to other users. Privacy-first by design — honestly not end-to-end encrypted. Telegram Bot · Mini App · TypeScript."),
 ("P-05","Engcraft","edtech / game","STATUS: LIVE",
  "Kids learn English faster when practice feels like play — a voxel learning game with quests, quizzes, and progression. TypeScript · Web game."),
 ("P-06","irForexNews","AI automation / news","STATUS: LIVE",
  "Live automation that turns forex news into fast, readable Persian briefings — pipeline, channel, and quiz bot. Telegram · AI pipeline."),
]
prod_html = ''.join(f'''
 <h3>{c} · {n} — {s} · <code>{st}</code></h3><p>{d}</p>''' for c, n, s, st, d in PRODUCTS)

html = f'''<!DOCTYPE html>
<html lang="fa" dir="rtl" data-theme="dark">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Living Blueprint — پیش‌نمایش نهایی پروفایل گیت‌هاب سعید باقریان</title>
<style>
@font-face{{font-family:Vazirmatn;src:url({font}) format('woff2');font-weight:100 900}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--bg:#101216;--ink:#ece9e2;--muted:#a7a49b;--rule:#33363e;--accent:#d8b25c;
 --gh-bg:#0d1117;--gh-panel:#0d1117;--gh-ink:#e6edf3;--gh-dim:#9198a1;--gh-line:#30363d;--gh-link:#4493f8;--gh-code:#151b23}}
html[data-theme=light]{{--bg:#f3f0e8;--ink:#1c1d20;--muted:#5d5a52;--rule:#cfc9ba;--accent:#9a7414;
 --gh-bg:#fff;--gh-panel:#fff;--gh-ink:#1f2328;--gh-dim:#59636e;--gh-line:#d1d9e0;--gh-link:#0969da;--gh-code:#eff1f3}}
body{{background:var(--bg);color:var(--ink);font-family:Vazirmatn,system-ui,sans-serif;line-height:1.9;font-size:16px}}
.wrap{{max-width:1180px;margin:0 auto;padding:28px 18px 70px}}
.kicker{{font-family:ui-monospace,Menlo,monospace;font-size:11px;letter-spacing:.22em;color:var(--muted);direction:ltr;text-align:right}}
h1.shell{{font-size:clamp(25px,4.6vw,38px);font-weight:800;line-height:1.5;margin:6px 0 4px}}
.lede{{color:var(--muted);max-width:52em}}
.bar{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;border-block:1px solid var(--rule);padding:10px 0;margin:20px 0}}
button.toggle{{background:none;border:1px solid var(--ink);color:var(--ink);font:inherit;font-size:14px;padding:4px 16px;cursor:pointer}}
button.toggle:hover{{background:var(--ink);color:var(--bg)}}
.steps{{border:1px solid var(--rule);padding:14px 20px;margin-bottom:26px}}
.steps h2{{font-size:16px;color:var(--accent)}}
.steps ol{{padding-inline-start:22px;color:var(--muted);font-size:14.5px}}
.steps b{{color:var(--ink)}}
/* GitHub mock */
.gh{{direction:ltr;background:var(--gh-bg);color:var(--gh-ink);border:1px solid var(--gh-line);
 font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;line-height:1.6}}
.gh-top{{display:flex;gap:18px;align-items:center;padding:12px 22px;border-bottom:1px solid var(--gh-line);font-size:14px;font-weight:600}}
.gh-top .mark{{flex:0 0 auto;width:32px;height:32px;border:2px solid var(--gh-ink);border-radius:50%;display:grid;place-items:center;font-size:15px}}
.gh-top span{{color:var(--gh-dim);font-weight:400}}
.gh-body{{display:grid;grid-template-columns:290px minmax(0,1fr);gap:34px;padding:28px 30px 40px;max-width:1120px;margin:0 auto}}
.side img{{width:100%;max-width:290px;border-radius:50%;border:1px solid var(--gh-line);display:block}}
.side h2{{font-size:25px;margin-top:16px;line-height:1.25}}
.side .login{{color:var(--gh-dim);font-size:19px;font-weight:300}}
.side .bio{{margin:14px 0;font-size:15px}}
.side ul{{list-style:none;font-size:14px;color:var(--gh-dim);display:grid;gap:6px}}
.side a{{color:var(--gh-link);text-decoration:none}}
.side .follow{{border:1px solid var(--gh-line);border-radius:6px;text-align:center;padding:5px;margin:12px 0;font-size:14px;font-weight:600}}
.readme{{border:1px solid var(--gh-line);border-radius:6px;padding:26px 30px;min-width:0}}
.readme .rhead{{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:var(--gh-dim);margin-bottom:16px}}
.readme img.sheet{{width:100%;height:auto;display:block;margin:14px 0}}
.readme h1{{font-size:27px;border-bottom:1px solid var(--gh-line);padding-bottom:10px;margin:18px 0 14px}}
.readme h2{{font-size:21px;border-bottom:1px solid var(--gh-line);padding-bottom:8px;margin:26px 0 12px}}
.readme h3{{font-size:16.5px;margin:18px 0 4px}}
.readme p{{margin:8px 0;font-size:15.5px}}
.readme code{{background:var(--gh-code);padding:2px 6px;border-radius:6px;font-size:12.5px;font-family:ui-monospace,Menlo,monospace}}
.readme a{{color:var(--gh-link);text-decoration:none}}
.readme details{{border:1px solid var(--gh-line);border-radius:6px;padding:12px 16px;margin:18px 0}}
.readme summary{{cursor:pointer;font-weight:600}}
.readme ol{{padding-inline-start:24px;margin:10px 0}}
.readme sub{{color:var(--gh-dim)}}
footer.shell{{margin-top:44px;border-top:3px solid var(--ink);padding-top:16px;color:var(--muted)}}
footer.shell b{{color:var(--ink)}}
@media(max-width:820px){{.gh-top{{gap:12px;padding:12px 16px;overflow:hidden;white-space:nowrap}}.gh-body{{grid-template-columns:minmax(0,1fr);padding:20px 16px 32px}}
 .side img{{max-width:150px}}.readme{{padding:18px 14px}}}}
</style></head>
<body><div class="wrap">
<header>
 <p class="kicker">GITHUB DESIGN · LIVING BLUEPRINT · REV D · FINAL PREVIEW</p>
 <h1 class="shell">پیش‌نمایش نهایی پروفایل گیت‌هاب — نقشه‌ی فنی زنده</h1>
 <p class="lede">این همان چیزی است که روی پروفایل واقعی دیده می‌شود: سایدبار هویت در چپ و README با سه شیت نقشه‌کشی SVG دست‌ساز. شیت‌ها فایل واقعی پکیج‌اند، نه تصویر نمایشی؛ پالس مسیر سیگنال حرکت می‌کند و با تغییر تم، نسخه‌ی دارک یا لایت هر شیت می‌آید. هنوز هیچ چیزی روی گیت‌هاب منتشر نشده است.</p>
 <div class="bar"><span>تم گیت‌هاب را عوض کن و هر دو حالت را ببین:</span>
 <button class="toggle" onclick="toggleTheme()">تم روشن / تیره</button></div>
 <div class="steps"><h2>قدم‌های انتشار — فقط بعد از «انجام بده»ی تو</h2>
 <ol>
  <li>ساخت ریپوی عمومی <b dir="ltr">saeead/saeead</b> و پوش README و شیت‌ها از مسیر PAT.</li>
  <li>تنظیم نام <b>Saeid Bagherian</b>، بایو، وب‌سایت و شبکه‌ها در پروفایل.</li>
  <li>آپلود آواتار پرتره‌ی هنری از تنظیمات پروفایل (قدم دستی).</li>
  <li>پین کردن ریپوهای واقعی غیرفورک و برداشتن فورک‌ها از برجسته‌ها.</li>
  <li>بررسی زنده در دارک و لایت و موبایل و کلیک هر چهار لینک.</li>
 </ol></div>
</header>

<div class="gh">
 <div class="gh-top"><span class="mark">S</span> saeead <span>Overview</span><span>Repositories</span><span>Projects</span><span>Stars</span></div>
 <div class="gh-body">
  <aside class="side">
   <img src="{avatar}" alt="Saeid Bagherian — artistic portrait">
   <h2>Saeid Bagherian</h2><p class="login">saeead</p>
   <p class="bio">Product Builder &amp; AI Engineer building real products end to end — education platforms, commerce systems, trading tools, and AI-powered experiences.</p>
   <div class="follow">Follow</div>
   <ul>
    <li><a href="https://saead.ir/">saead.ir</a></li>
    <li>X — <a href="https://x.com/Saeiid">@Saeiid</a></li>
    <li>Telegram — <a href="https://t.me/asaead">@asaead</a></li>
    <li>Instagram — <a href="https://instagram.com/DT.Saead">@DT.Saead</a></li>
   </ul>
  </aside>
  <main class="readme">
   <p class="rhead">saeead / README.md</p>
   <img class="sheet" data-sheet="hero" alt="Living Blueprint sheet 01 — identity and signal path">
   <h1>Saeid Bagherian — Product Builder &amp; AI Engineer</h1>
   <p>From idea to income — I design, build, and ship it. I build real products end to end: education platforms, commerce systems, trading tools, and AI-powered experiences. One builder, five disciplines — product research, design, software engineering, AI engineering, and harness engineering. Status is written on the drawing, not decorated: proof before claims, security from day one, documented from first commit to handoff.</p>
   <p>سعید باقریان — از ایده تا درآمد</p>
   <img class="sheet" data-sheet="system" alt="Living Blueprint sheet 02 — six products system diagram">
   <h2>Selected products — six systems on one signal path</h2>
   {prod_html}
   <details><summary>General notes — how this builder works</summary>
   <ol>
    <li><b>Proof before claims</b> — live products, demos, and honest status labels.</li>
    <li><b>Security from day one</b> — privacy and data ownership are product features.</li>
    <li><b>End to end</b> — research, design, build, test, ship, maintain.</li>
    <li><b>AI with a harness</b> — agents inside gates, tests, and documentation.</li>
    <li><b>Product engineering</b> — education, commerce, trading, AI experiences.</li>
    <li><b>Full-stack architecture</b> — chosen per problem, not per fashion.</li>
   </ol></details>
   <img class="sheet" data-sheet="notes" alt="Living Blueprint sheet 03 — notes, revision table, title block">
   <h2>References</h2>
   <p><a href="https://saead.ir/">Website — saead.ir</a> · <a href="https://x.com/Saeiid">X — @Saeiid</a> · <a href="https://t.me/asaead">Telegram — @asaead</a> · <a href="https://instagram.com/DT.Saead">Instagram — @DT.Saead</a></p>
   <p><sub>Drawing SB-GH-01 · Rev D · Living Blueprint — sheets are hand-made SVG in this repository; no third-party stats cards, no badges.</sub></p>
  </main>
 </div>
</div>

<footer class="shell"><b>قدم بعدی:</b> اگر این پیش‌نمایش را تأیید می‌کنی و می‌گویی «انجام بده»، ریپوی پروفایل ساخته و پکیج منتشر می‌شود؛ آپلود آواتار قدم دستی تنظیمات است. تا آن لحظه هیچ تغییری روی گیت‌هاب تو انجام نشده است.</footer>
</div>
<script>
const SHEETS = {sheets!r};
function applyTheme(t){{
  document.documentElement.dataset.theme = t;
  document.querySelectorAll('img[data-sheet]').forEach(img => {{
    img.src = SHEETS[img.dataset.sheet + '-' + t];
  }});
}}
function toggleTheme(){{
  applyTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark');
}}
applyTheme(location.hash === '#light' ? 'light' : 'dark');
</script>
</body></html>'''

OUT.write_text(html, encoding='utf-8')
print(OUT, OUT.stat().st_size)
