"""
Fix the chatbot link rendering in base.html safely.
Replace the broken regex-based replace with a clean helper function approach.
"""

with open('dashboard/templates/base.html', 'r', encoding='utf-8') as f:
    txt = f.read()

# Find and replace the broken addMessage + safe.replace code
# Strategy: find the entire addMessage-like code block and replace with clean version

# Look for the problematic section
old_patterns = [
    # Pattern from fix_chatbot_links.py that was inserted
    "var safe = String(text).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');\n        safe = safe.replace(/\\[([^\\]]+)\\]\\(([^)]+)\\)/g, '<a href=\"$2\" class=\"chat-link\" onclick=\"if(!$2.startsWith(\\'http\\')){event.preventDefault();window.location.href=\\'$2\\';}\">$1</a>');\n        safe = safe.replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>');\n        safe = safe.replace(/\\n/g,'<br>');\n        div.innerHTML = safe;",
]

# Also look for original pattern we were replacing
original_innerHTML = "div.innerHTML = String(text).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>').replace(/\\n/g,'<br>');"

# Clean replacement that avoids Django template syntax issues by not using single quotes inside template
CLEAN_ADDMSG = """var safe=String(text).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
        safe=safe.replace(/\\[([^\\]]+)\\]\\(([^)]+)\\)/g,function(m,lbl,url){return '<a href="'+url+'" class="chat-link">'+lbl+'</a>';});
        safe=safe.replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>');
        safe=safe.replace(/\\n/g,'<br>');
        div.innerHTML=safe;"""

replaced = False
for old in old_patterns:
    if old in txt:
        txt = txt.replace(old, CLEAN_ADDMSG)
        replaced = True
        print('Replaced broken pattern')
        break

if not replaced:
    # Try the original innerHTML pattern
    if original_innerHTML in txt:
        txt = txt.replace(original_innerHTML, CLEAN_ADDMSG)
        replaced = True
        print('Replaced original innerHTML pattern')

if not replaced:
    # Find it by searching for the safe= pattern and replacing the whole block
    idx = txt.find('safe = safe.replace(/\\[')
    if idx < 0:
        idx = txt.find("safe.replace(/\\[")
    if idx >= 0:
        # Find start of the statement (var safe =)
        block_start = txt.rfind('var safe', 0, idx)
        if block_start < 0:
            block_start = txt.rfind('var safe=', 0, idx)
        # Find end (div.innerHTML = safe;)
        block_end = txt.find('div.innerHTML', idx)
        if block_end >= 0:
            block_end = txt.find(';', block_end) + 1
            old_block = txt[block_start:block_end]
            print('Found block to replace:', repr(old_block[:100]))
            txt = txt[:block_start] + CLEAN_ADDMSG + txt[block_end:]
            replaced = True
            print('Replaced via block search')

if not replaced:
    # Last resort: patch the original innerHTMl
    import re
    # Find div.innerHTML = ... pattern in addMsg context
    pattern = r"div\.innerHTML\s*=\s*String\(text\)[^;]+;"
    match = re.search(pattern, txt)
    if match:
        txt = txt[:match.start()] + CLEAN_ADDMSG + txt[match.end():]
        replaced = True
        print('Replaced via regex search')

if not replaced:
    print('ERROR: Could not find pattern to replace!')
    # Show context around div.innerHTML
    idx = txt.find('div.innerHTML')
    if idx >= 0:
        print('div.innerHTML context:', repr(txt[idx-50:idx+200]))
else:
    with open('dashboard/templates/base.html', 'w', encoding='utf-8') as f:
        f.write(txt)
    print('base.html saved successfully')

# Also add the chat-link CSS if not present
with open('dashboard/templates/base.html', 'r', encoding='utf-8') as f:
    txt2 = f.read()
if 'chat-link' not in txt2:
    target = '#chatbot-send:disabled{opacity:.5;}'
    if target in txt2:
        txt2 = txt2.replace(target, target + '\n    .chat-link{color:#d4af37;text-decoration:underline;cursor:pointer;}')
        with open('dashboard/templates/base.html', 'w', encoding='utf-8') as f:
            f.write(txt2)
        print('Added chat-link CSS')
    else:
        print('chat-link CSS target not found')
else:
    print('chat-link CSS already present')
