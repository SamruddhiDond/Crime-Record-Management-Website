"""Fix password reset pages: 30min timeout, single back button, no dual login."""

files = {
    'dashboard/templates/registration/password_reset_done.html': [
        ('valid for <strong>24 hours</strong>', 'valid for <strong>30 minutes</strong>'),
    ],
    'dashboard/templates/registration/password_reset_confirm.html': [
        ('Links expire after 24 hours', 'Links expire after 30 minutes'),
    ],
    'dashboard/templates/registration/password_reset_complete.html': [
        (
            '<div style="display:flex;gap:.65rem;"><a href="/citizen/login/" class="btn btn-primary" style="text-decoration:none;"><i class="fas fa-user"></i> Citizen Login</a><a href="/police/login/" class="btn btn-gold" style="text-decoration:none;"><i class="fas fa-shield-alt"></i> Officer Login</a></div>',
            '<a href="/" class="btn btn-primary" style="text-decoration:none;"><i class="fas fa-home"></i> Back to Home</a>'
        ),
    ],
}

for path, replacements in files.items():
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    for old, new in replacements:
        if old in html:
            html = html.replace(old, new)
            print(f'OK: {path}')
        else:
            print(f'NOT FOUND in {path}: {old[:40]}')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)

# Also set PASSWORD_RESET_TIMEOUT in settings.py (1800 seconds = 30 min)
with open('smart_crime_system/settings.py', 'r', encoding='utf-8') as f:
    s = f.read()
if 'PASSWORD_RESET_TIMEOUT' not in s:
    s += '\n# Reset link valid for 30 minutes\nPASSWORD_RESET_TIMEOUT = 1800\n'
    with open('smart_crime_system/settings.py', 'w', encoding='utf-8') as f:
        f.write(s)
    print('Added PASSWORD_RESET_TIMEOUT = 1800 to settings.py')
else:
    print('PASSWORD_RESET_TIMEOUT already set')

print('All done.')
