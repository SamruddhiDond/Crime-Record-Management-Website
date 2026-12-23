"""Validate all Django templates."""
import os
os.environ['DJANGO_SETTINGS_MODULE'] = 'smart_crime_system.settings'
import django
django.setup()
from django.template.loader import get_template

templates = [
    'registration/citizen_login.html',
    'registration/police_login.html',
    'registration/citizen_signup.html',
    'registration/police_signup.html',
    'dashboard/citizen_dashboard.html',
    'dashboard/police_dashboard.html',
    'dashboard/submit_report.html',
]

all_ok = True
for t in templates:
    try:
        get_template(t)
        print(f'OK: {t}')
    except Exception as e:
        print(f'ERROR: {t} -> {e}')
        all_ok = False

if all_ok:
    print('\nALL TEMPLATES VALID')
else:
    print('\nSOME TEMPLATES HAVE ERRORS')
