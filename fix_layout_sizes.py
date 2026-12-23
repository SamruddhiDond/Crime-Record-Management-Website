"""Fix landing.html layout sizing for standard 1024-1280px viewport screens."""

with open('dashboard/templates/landing.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ── FIXES ──────────────────────────────────────────────────────────────────

# 1. Hero padding: 4rem 5rem → 2rem 3rem (too much padding on 1048px)
html = html.replace(
    '.hero{min-height:calc(100vh - 81px);display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:3rem;padding:4rem 5rem;position:relative;overflow:hidden;}',
    '.hero{min-height:calc(100vh - 81px);display:grid;grid-template-columns:1.1fr .95fr;align-items:center;gap:2rem;padding:2rem 3rem;position:relative;overflow:hidden;}'
)

# 2. Hero title size: 3.2rem → 2.5rem to fit 1048px
html = html.replace(
    '.hero-title{font-size:3.2rem;font-weight:900;line-height:1.1;margin-bottom:1.2rem;}',
    '.hero-title{font-size:2.5rem;font-weight:900;line-height:1.1;margin-bottom:1rem;}'
)

# 3. Hero desc: shrink max-width
html = html.replace(
    '.hero-desc{font-size:1rem;color:rgba(255,255,255,.6);line-height:1.7;max-width:480px;margin-bottom:2rem;}',
    '.hero-desc{font-size:.9rem;color:rgba(255,255,255,.6);line-height:1.6;max-width:430px;margin-bottom:1.4rem;}'
)

# 4. Stats bar: reduce padding
html = html.replace(
    '.stats-bar{background:linear-gradient(90deg,#0a1828,#0f2538,#0a1828);border-top:1px solid rgba(212,175,55,.2);border-bottom:1px solid rgba(212,175,55,.2);padding:1.5rem 5rem;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;}',
    '.stats-bar{background:linear-gradient(90deg,#0a1828,#0f2538,#0a1828);border-top:1px solid rgba(212,175,55,.2);border-bottom:1px solid rgba(212,175,55,.2);padding:1rem 3rem;display:grid;grid-template-columns:repeat(4,1fr);gap:.5rem;}'
)

# 5. Stat num: shrink
html = html.replace(
    '.stat-num{font-size:2rem;font-weight:900;color:#d4af37;line-height:1;}',
    '.stat-num{font-size:1.6rem;font-weight:900;color:#d4af37;line-height:1;}'
)

# 6. Features section: reduce padding from 5rem to 3rem
html = html.replace(
    '.features-section{padding:5rem 5rem;background:linear-gradient(180deg,#0d1f2d 0%,#0a1624 100%);}',
    '.features-section{padding:3.5rem 3rem;background:linear-gradient(180deg,#0d1f2d 0%,#0a1624 100%);}'
)
html = html.replace(
    '.how-section{padding:5rem 5rem;background:#0a1828;}',
    '.how-section{padding:3.5rem 3rem;background:#0a1828;}'
)

# 7. Footer: reduce padding
html = html.replace(
    '.site-footer{background:#060f18;border-top:1px solid rgba(255,255,255,.07);padding:3rem 5rem 1.5rem;}',
    '.site-footer{background:#060f18;border-top:1px solid rgba(255,255,255,.07);padding:2.5rem 3rem 1.5rem;}'
)

# 8. Section title: shrink
html = html.replace(
    '.section-title{font-size:2rem;font-weight:800;color:#fff;margin-bottom:.65rem;}',
    '.section-title{font-size:1.7rem;font-weight:800;color:#fff;margin-bottom:.55rem;}'
)

# 9. Access card padding
html = html.replace(
    '.access-card{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:1.4rem;transition:all .25s;backdrop-filter:blur(6px);}',
    '.access-card{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:14px;padding:1.1rem;transition:all .25s;backdrop-filter:blur(6px);}'
)

# 10. Hero buttons: slightly smaller
html = html.replace(
    '.hero-btn-primary{background:linear-gradient(135deg,#d4af37,#8b6914);color:#0d1f2d;border-radius:10px;padding:.8rem 1.8rem;font-size:.95rem;font-weight:800;text-decoration:none;display:flex;align-items:center;gap:.55rem;transition:all .25s;box-shadow:0 8px 24px rgba(212,175,55,.25);}',
    '.hero-btn-primary{background:linear-gradient(135deg,#d4af37,#8b6914);color:#0d1f2d;border-radius:9px;padding:.65rem 1.4rem;font-size:.88rem;font-weight:800;text-decoration:none;display:flex;align-items:center;gap:.5rem;transition:all .25s;box-shadow:0 6px 18px rgba(212,175,55,.25);}'
)
html = html.replace(
    '.hero-btn-secondary{border:2px solid rgba(255,255,255,.2);color:rgba(255,255,255,.85);border-radius:10px;padding:.78rem 1.6rem;font-size:.95rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.55rem;transition:all .25s;background:rgba(255,255,255,.04);}',
    '.hero-btn-secondary{border:2px solid rgba(255,255,255,.2);color:rgba(255,255,255,.85);border-radius:9px;padding:.63rem 1.3rem;font-size:.88rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.5rem;transition:all .25s;background:rgba(255,255,255,.04);}'
)

# 11. Better 1024px breakpoint (less drastic)
html = html.replace(
    '@media(max-width:1024px){\n    .hero{grid-template-columns:1fr;padding:3rem 2rem;min-height:auto;gap:2rem;}',
    '@media(max-width:900px){\n    .hero{grid-template-columns:1fr;padding:2rem 1.5rem;min-height:auto;gap:1.5rem;}'
)
html = html.replace(
    'features-section,.how-section{padding:3rem 2rem;}',
    'features-section,.how-section{padding:2.5rem 1.5rem;}'
)

with open('dashboard/templates/landing.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'landing.html patched - {len(html)} chars')
print('Fixes applied: hero padding, font sizes, stats bar, section padding, access cards, responsive breakpoint')
