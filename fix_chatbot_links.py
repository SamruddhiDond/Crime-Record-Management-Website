"""Fix chatbot link rendering in base.html and add stations link to citizen sidebar."""
import re

# ── Fix base.html chatbot addMessage to render markdown links ──────────────
base_path = 'dashboard/templates/base.html'
with open(base_path, 'r', encoding='utf-8') as f:
    base = f.read()

# Find the addMessage function and add markdown link parser
old_add_msg = "div.innerHTML = String(text).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>').replace(/\\n/g,'<br>');"
new_add_msg = r"""var safe = String(text).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
        safe = safe.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" class="chat-link" onclick="if(!$2.startsWith(\'http\')){event.preventDefault();window.location.href=\'$2\';}">$1</a>');
        safe = safe.replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');
        safe = safe.replace(/\n/g,'<br>');
        div.innerHTML = safe;"""

if old_add_msg in base:
    base = base.replace(old_add_msg, new_add_msg)
    print('Fixed chatbot link rendering in addMessage')
else:
    print('WARNING: addMessage pattern not found, searching...')
    idx = base.find("div.innerHTML = String(text)")
    if idx >= 0:
        print(repr(base[idx:idx+200]))
    else:
        print('div.innerHTML pattern not found at all')

# Add chat-link style to the existing chatbot CSS
old_style_end = "#chatbot-send:disabled{opacity:.5;}"
new_style_end = "#chatbot-send:disabled{opacity:.5;}\n    .chat-link{color:#d4af37;text-decoration:underline;cursor:pointer;}"
if old_style_end in base:
    base = base.replace(old_style_end, new_style_end)
    print('Added chat-link style')

with open(base_path, 'w', encoding='utf-8') as f:
    f.write(base)
print('base.html updated')

# ── Update citizen_dashboard.html sidebar to include Police Stations link ───
dash_path = 'dashboard/templates/dashboard/citizen_dashboard.html'
with open(dash_path, 'r', encoding='utf-8') as f:
    dash = f.read()

old_sidebar_nav = '''      <a class="sidebar-link" href="{% url 'dashboard:submit_report' %}"><i class="fas fa-plus-circle"></i><span> Submit Report</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:heatmap' %}"><i class="fas fa-map-marked-alt"></i><span> Crime Heatmap</span></a>'''
new_sidebar_nav = '''      <a class="sidebar-link" href="{% url 'dashboard:submit_report' %}"><i class="fas fa-plus-circle"></i><span> Submit Report</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:nearby_stations' %}"><i class="fas fa-building"></i><span> Police Stations</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:heatmap' %}"><i class="fas fa-map-marked-alt"></i><span> Crime Heatmap</span></a>'''

if old_sidebar_nav in dash:
    dash = dash.replace(old_sidebar_nav, new_sidebar_nav)
    print('Added Police Stations to citizen sidebar')
else:
    print('WARNING: citizen sidebar pattern not found')

# Also add "Nearby Police Stations" quick link in the Explore panel
old_last_link = '''            <a href="{% url 'dashboard:ranking' %}" class="quick-link" style="border-bottom:none;">
              <span class="ql-icon" style="background:#fefce8;color:#8b6914;">&#127942;</span>
              <div><div class="ql-name">City Ranking</div><div class="ql-desc">Risk by city</div></div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>'''
new_last_link = '''            <a href="{% url 'dashboard:ranking' %}" class="quick-link">
              <span class="ql-icon" style="background:#fefce8;color:#8b6914;">&#127942;</span>
              <div><div class="ql-name">City Ranking</div><div class="ql-desc">Risk by city</div></div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
            <a href="{% url 'dashboard:nearby_stations' %}" class="quick-link" style="border-bottom:none;">
              <span class="ql-icon" style="background:#e0f0ff;color:#1a3d5c;">&#127970;</span>
              <div><div class="ql-name">Police Stations</div><div class="ql-desc">Nearby stations</div></div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>'''
if old_last_link in dash:
    dash = dash.replace(old_last_link, new_last_link)
    print('Added Police Stations to Explore panel')

with open(dash_path, 'w', encoding='utf-8') as f:
    f.write(dash)
print('citizen_dashboard.html updated')
print('Done.')
