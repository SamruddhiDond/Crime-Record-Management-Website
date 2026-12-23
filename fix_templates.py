"""Fix == without spaces in Django templates."""
import re
import os

files_to_fix = [
    'dashboard/templates/dashboard/police_dashboard.html',
    'dashboard/templates/dashboard/citizen_dashboard.html',
    'dashboard/templates/dashboard/submit_report.html',
]

for path in files_to_fix:
    if not os.path.exists(path):
        print(f'SKIP (not found): {path}')
        continue
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    original = text
    # Fix: status=='x' -> status == 'x' (Django template needs spaces)
    text = text.replace("status=='pending'", "status == 'pending'")
    text = text.replace("status=='under_review'", "status == 'under_review'")
    text = text.replace("status=='investigating'", "status == 'investigating'")
    text = text.replace("status=='resolved'", "status == 'resolved'")
    text = text.replace("status=='closed'", "status == 'closed'")
    text = text.replace("status=='rejected'", "status == 'rejected'")
    if text != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f'FIXED: {path}')
    else:
        print(f'OK (no changes): {path}')

print('Done.')
