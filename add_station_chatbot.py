"""Add police station chatbot reply to views.py _bot_reply function."""

views_path = 'dashboard/views.py'
with open(views_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Add police station reply just before the navigation section
station_reply = r"""
    # ── Nearby Police Stations ────────────────────────────────────────────────────
    if re.search(r'(police station|nearest police|nearby station|local police|thana|find police|station near|where is police|police office)', msg):
        return (
            "🏛️ **Nearby Police Stations** — Find the closest station to your area.\n\n"
            "The system shows stations near your reported crime areas with:\n"
            "• 📍 Station name & address\n"
            "• ☎️ Direct phone numbers\n"
            "• 👮 SHO (Station House Officer) name\n"
            "• 🟢 24x7 availability status\n"
            "• 🗺️ Google Maps link\n\n"
            "[Open Police Stations](/stations/)"
        )

"""

insert_before = '    # ── Navigation ────────────────────────────────────────────────────────────'
if station_reply.strip() not in text:
    if insert_before in text:
        text = text.replace(insert_before, station_reply + insert_before)
        with open(views_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print('Station chatbot reply added to views.py')
    else:
        print('WARNING: navigation section not found')
else:
    print('Station reply already exists')

# Also fix the dashboard chatbot link from (/) to (/dashboard/)
text = text.replace(
    '"Visit the [Dashboard](/) for full charts."',
    '"Visit the [Dashboard](/dashboard/) for full charts."'
)
# Fix ranking link
text = text.replace("f\"[Open Risk Ranking](/ranking/).\"\n", "f\"[Open Risk Ranking](/ranking/)\"\n")

with open(views_path, 'w', encoding='utf-8') as f:
    f.write(text)
print('views.py updated')
print('Done.')
