"""Fix split template tags and other issues in police_dashboard.html."""

path = 'dashboard/templates/dashboard/police_dashboard.html'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# Fix the split {{ reporter }} tag on lines 83-84
bad = ('                    <span><i class="fas fa-user"></i> '
       '{{ report.reporter.get_full_name|default:report.reporter.username\r\n'
       '                        }}</span>')
good = ('                    <span><i class="fas fa-user"></i> '
        '{{ report.reporter.get_full_name|default:report.reporter.username }}</span>')

if bad in text:
    text = text.replace(bad, good)
    print('Fixed split reporter tag (CRLF)')
else:
    # Try with LF only
    bad2 = ('                    <span><i class="fas fa-user"></i> '
            '{{ report.reporter.get_full_name|default:report.reporter.username\n'
            '                        }}</span>')
    if bad2 in text:
        text = text.replace(bad2, good)
        print('Fixed split reporter tag (LF)')
    else:
        print('Looking for the pattern...')
        idx = text.find('get_full_name|default')
        if idx >= 0:
            print(repr(text[idx:idx+100]))
        else:
            print('Pattern not found')

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
print('Done.')
