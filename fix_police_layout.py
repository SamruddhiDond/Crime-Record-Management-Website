"""Fix police_dashboard.html layout: replace height with min-height, sticky sidebar."""

with open('dashboard/templates/dashboard/police_dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix layout rule
old_layout = ".dash-layout{display:flex;height:calc(100vh - 105px);overflow:hidden;gap:0;}"
new_layout = ".dash-layout{display:flex;min-height:calc(100vh - 106px);}"

old_sidebar = ".dash-sidebar{width:220px;background:linear-gradient(180deg,#0d1f2d 0%,#1a3d5c 100%);flex-shrink:0;display:flex;flex-direction:column;overflow-y:auto;border-right:3px solid #d4af37;}"
new_sidebar = ".dash-sidebar{width:220px;background:linear-gradient(180deg,#0d1f2d,#1a3d5c);flex-shrink:0;display:flex;flex-direction:column;position:sticky;top:0;height:calc(100vh - 106px);overflow-y:auto;border-right:3px solid #d4af37;}"

old_main = ".dash-main{flex:1;overflow-y:auto;padding:1.2rem 1.4rem;background:#f0f4f8;display:flex;flex-direction:column;gap:1rem;}"
new_main = ".dash-main{flex:1;padding:1.1rem 1.3rem;background:#f0f4f8;display:flex;flex-direction:column;gap:.9rem;min-width:0;}"

fixes = {old_layout: new_layout, old_sidebar: new_sidebar, old_main: new_main}
applied = 0
for old, new in fixes.items():
    if old in text:
        text = text.replace(old, new)
        applied += 1
        print(f'Fixed: {old[:50]}...')
    else:
        print(f'NOT FOUND: {old[:50]}...')

with open('dashboard/templates/dashboard/police_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(text)
print(f'Done. Applied {applied} fixes.')
