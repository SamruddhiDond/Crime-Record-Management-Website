"""Fix input-icon-wrap in all auth templates — remove absolutely-positioned inline icons that bleed into input fields."""
import re, os

TEMPLATES = [
    'dashboard/templates/registration/citizen_signup.html',
    'dashboard/templates/registration/citizen_login.html',
    'dashboard/templates/registration/police_login.html',
]

def unwrap_input_icons(html):
    """Replace <div class="input-icon-wrap"><i ...input-icon...></i><input .../></div> with just <input .../>.
    Also handles password wrap with toggle button -> convert to pw-wrap."""

    # Remove input-icon-wrap with just an icon + input (no button)
    # Pattern: <div class="input-icon-wrap">\n            <i class="... input-icon"></i>\n            <input .../>\n        </div>
    html = re.sub(
        r'<div class="input-icon-wrap">\s*<i class="[^"]*input-icon[^"]*"></i>\s*(<input [^>]+>)\s*</div>',
        r'\1',
        html,
        flags=re.DOTALL
    )

    # For password fields with input-icon-wrap: keep pw-wrap but remove the icon
    # Pattern: <div class="input-icon-wrap">\n   <i class="... input-icon..."></i>\n   <input password .../>\n   <button ...pw-toggle...>...</button>\n</div>
    html = re.sub(
        r'<div class="input-icon-wrap">\s*<i class="[^"]*input-icon[^"]*"></i>\s*(<input [^>]+>)\s*(<button [^>]*pw-toggle[^>]*>.*?</button>)\s*</div>',
        r'<div class="pw-wrap">\n                            \1\n                            \2\n                        </div>',
        html,
        flags=re.DOTALL
    )

    # Fix CSS: rename input-icon-wrap styles to pw-wrap, remove .input-icon rule
    html = re.sub(r'\.input-icon-wrap \{', '.pw-wrap {', html)
    html = re.sub(r'\.input-icon-wrap \.form-control \{', '.pw-wrap .form-control {', html)
    html = re.sub(r'\.input-icon-wrap \.form-control:focus \{', '.pw-wrap .form-control:focus {', html)
    # Remove padding-left: 33px from pw-wrap (was to clear the icon, no longer needed)
    html = re.sub(r'\s*padding-left: 33px;', '', html)
    # Remove .input-icon rule block
    html = re.sub(r'\s*\.input-icon \{[^}]+\}', '', html)

    return html

for path in TEMPLATES:
    if not os.path.exists(path):
        print(f'NOT FOUND: {path}')
        continue
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    fixed = unwrap_input_icons(html)

    if fixed != html:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(fixed)
        print(f'FIXED: {path}')
    else:
        print(f'NO CHANGE: {path}')

print('Done.')
