"""Add Forgot password? link to citizen and police login pages."""

files = [
    ('dashboard/templates/registration/citizen_login.html', '#1a3d5c'),
    ('dashboard/templates/registration/police_login.html', '#8b6914'),
]

FORGOT_LINK = (
    '<div style="text-align:center;margin:.65rem 0 .35rem;">'
    '<a href="/forgot-password/" style="font-size:.78rem;font-weight:600;color:{color};">'
    '<i class="fas fa-key" style="margin-right:.28rem;"></i>'
    'Forgot your password?'
    '</a></div>'
    '<div class="auth-divider"><span>OR</span></div>'
)

DIVIDER = '<div class="auth-divider"><span>OR</span></div>'

for path, color in files:
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    if 'forgot-password' not in html:
        link = FORGOT_LINK.replace('{color}', color)
        html = html.replace(DIVIDER, link, 1)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'FIXED: {path}')
    else:
        print(f'SKIP (already has link): {path}')

print('Done.')
