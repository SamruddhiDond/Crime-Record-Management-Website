"""Fix base.html and style.css for proper layout sizing across all authenticated pages."""

# ── 1. Change base.html: container → container-fluid for full-width dashboard layouts
with open('dashboard/templates/base.html', 'r', encoding='utf-8') as f:
    base = f.read()

# Make main use container-fluid instead of container so dashboards use full width
base = base.replace(
    '<main class="gov-main container">',
    '<main class="gov-main container-fluid px-3">'
)

with open('dashboard/templates/base.html', 'w', encoding='utf-8') as f:
    f.write(base)
print('base.html patched: container → container-fluid px-3')

# ── 2. Fix style.css: improve gov-main and dash-wrap sizing
with open('dashboard/static/css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Find and print current gov-main styles for reference
import re
gm = re.search(r'\.gov-main\s*\{[^}]+\}', css)
if gm:
    print('Current gov-main:', gm.group(0)[:200])
else:
    print('gov-main not found in style.css, will append')

# Add/override critical layout rules at end of style.css
EXTRA = """
/* ── LAYOUT SIZING FIXES ── */
.gov-main.container-fluid {
  padding-left: 0 !important;
  padding-right: 0 !important;
  max-width: 100% !important;
}

/* Dash layout: sidebar + main content */
.dash-wrap {
  display: flex !important;
  min-height: calc(100vh - 96px) !important;
  height: auto !important;
  overflow: visible !important;
}

.dash-sidebar {
  width: 220px !important;
  min-width: 200px !important;
  flex-shrink: 0 !important;
  position: sticky !important;
  top: 96px !important;
  height: calc(100vh - 96px) !important;
  overflow-y: auto !important;
}

.dash-main {
  flex: 1 !important;
  min-width: 0 !important;
  overflow-y: auto !important;
  padding: 1.5rem !important;
}

/* Station grid and filter chips */
.stations-grid {
  display: grid !important;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)) !important;
  gap: 1rem !important;
}

/* Better heights for auth pages */
.auth-layout {
  display: flex !important;
  min-height: calc(100vh - 96px) !important;
  height: auto !important;
  overflow: visible !important;
}

/* Responsive: stack sidebar on small screens */
@media (max-width: 900px) {
  .dash-wrap { flex-direction: column; }
  .dash-sidebar { width: 100% !important; position: static !important; height: auto !important; }
  .dash-main { padding: 1rem !important; }
}
"""

if EXTRA.strip() not in css:
    css += EXTRA

with open('dashboard/static/css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print(f'style.css updated - {len(css)} chars')
print('Added: gov-main container-fluid, dash sidebar sticky, station grid auto-fill, auth-layout min-height')
