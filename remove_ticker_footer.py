"""Remove ticker bar and footer brand block from landing.html."""
import re

with open('dashboard/templates/landing.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Remove the entire ticker div block
ticker_start = html.find('<!-- ─── TICKER ─── -->')
ticker_end = html.find('\n\n<!-- ─── HERO ─── -->')
if ticker_start >= 0 and ticker_end >= 0:
    html = html[:ticker_start] + '\n<!-- ─── HERO ─── -->' + html[ticker_end + len('\n\n<!-- ─── HERO ─── -->'):]
    print('Ticker block removed')
else:
    # Fallback: find by div class
    html = re.sub(r'\n<!-- ─── TICKER ─── -->\n<div class="ticker"[^>]*>.*?</div>\n', '\n', html, flags=re.DOTALL)
    print('Ticker fallback removed')

# 2. Remove footer-inner div (brand name + description + emergency)
# Keep only footer-bottom
fi_start = html.find('<div class="footer-inner">')
fi_end = html.find('</div>', fi_start)
# find closing tag properly (nested divs)
if fi_start >= 0:
    depth = 0
    pos = fi_start
    while pos < len(html):
        if html[pos:pos+4] == '<div':
            depth += 1
        elif html[pos:pos+6] == '</div>':
            depth -= 1
            if depth == 0:
                fi_close = pos + 6
                break
        pos += 1
    # Remove from fi_start to fi_close including trailing newline
    html = html[:fi_start] + html[fi_close:].lstrip('\n')
    print('Footer brand inner block removed')

# 3. Remove ticker CSS from <style> block
html = re.sub(
    r'  /\* ─── TICKER ─── \*\/\n  \.ticker\{[^}]+\}\n  \.ticker-track\{[^}]+\}\n  \.ticker-item\{[^}]+\}\n  \.ticker-item i\{[^}]+\}\n  @-webkit-keyframes ticker\{[^}]+\}\n  @keyframes ticker\{[^}]+\}\n',
    '',
    html
)
print('Ticker CSS removed')

with open('dashboard/templates/landing.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Done. landing.html = {len(html)} chars')
