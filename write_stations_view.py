"""Add nearby_stations view and chatbot station reply to views.py, and update urls.py."""

import os

# ── POLICE STATIONS DATA ─────────────────────────────────────────────────────
POLICE_STATIONS = {
    'Delhi': [
        {'name': 'Connaught Place Police Station', 'type': 'City Police', 'address': 'Connaught Place, New Delhi - 110001', 'phone': '011-23341666', 'incharge': 'Inspector Ramesh Kumar', 'active': True},
        {'name': 'Karol Bagh Police Station', 'type': 'City Police', 'address': 'Karol Bagh, New Delhi - 110005', 'phone': '011-25731234', 'incharge': 'Inspector Sanjay Sharma', 'active': True},
        {'name': 'Lajpat Nagar Police Station', 'type': 'City Police', 'address': 'Lajpat Nagar III, New Delhi - 110024', 'phone': '011-26823456', 'incharge': 'Inspector Preeti Singh', 'active': True},
        {'name': 'Chandni Chowk Police Station', 'type': 'City Police', 'address': 'Chandni Chowk, Old Delhi - 110006', 'phone': '011-23916789', 'incharge': 'Inspector Manoj Verma', 'active': True},
    ],
    'Mumbai': [
        {'name': 'Colaba Police Station', 'type': 'Metropolitan Police', 'address': 'Colaba Causeway, Mumbai - 400005', 'phone': '022-22021234', 'incharge': 'Inspector Vijay Patil', 'active': True},
        {'name': 'Andheri Police Station', 'type': 'Metropolitan Police', 'address': 'Andheri West, Mumbai - 400053', 'phone': '022-26208765', 'incharge': 'Inspector Rekha Desai', 'active': True},
        {'name': 'Bandra Police Station', 'type': 'Metropolitan Police', 'address': 'Hill Road, Bandra West, Mumbai - 400050', 'phone': '022-26407890', 'incharge': 'Inspector Rajesh Nair', 'active': True},
        {'name': 'Dharavi Police Station', 'type': 'Metropolitan Police', 'address': 'Dharavi Road, Mumbai - 400017', 'phone': '022-24014567', 'incharge': 'Inspector Suresh More', 'active': False},
    ],
    'Bengaluru': [
        {'name': 'MG Road Police Station', 'type': 'City Police', 'address': 'M.G. Road, Bengaluru - 560001', 'phone': '080-22251234', 'incharge': 'Inspector Anand Kumar', 'active': True},
        {'name': 'Indiranagar Police Station', 'type': 'City Police', 'address': '100 Feet Road, Indiranagar - 560038', 'phone': '080-25257890', 'incharge': 'Inspector Kavitha Reddy', 'active': True},
        {'name': 'Whitefield Police Station', 'type': 'City Police', 'address': 'Whitefield Main Road - 560066', 'phone': '080-28450123', 'incharge': 'Inspector Sunil Gowda', 'active': True},
    ],
    'Chennai': [
        {'name': 'Egmore Police Station', 'type': 'Metropolitan Police', 'address': 'Egmore, Chennai - 600008', 'phone': '044-28191234', 'incharge': 'Inspector Murugan S.', 'active': True},
        {'name': 'T. Nagar Police Station', 'type': 'Metropolitan Police', 'address': 'T. Nagar, Chennai - 600017', 'phone': '044-24340567', 'incharge': 'Inspector Priya Rajan', 'active': True},
        {'name': 'Anna Nagar Police Station', 'type': 'Metropolitan Police', 'address': 'Anna Nagar West, Chennai - 600040', 'phone': '044-26261234', 'incharge': 'Inspector Karthik R.', 'active': False},
    ],
    'Kolkata': [
        {'name': 'Lalbazar Police HQ', 'type': 'Headquarters', 'address': 'Lalbazar Street, Kolkata - 700001', 'phone': '033-22141234', 'incharge': 'Inspector Debasis Roy', 'active': True},
        {'name': 'Park Street Police Station', 'type': 'City Police', 'address': 'Park Street, Kolkata - 700016', 'phone': '033-22297890', 'incharge': 'Inspector Amit Sen', 'active': True},
        {'name': 'Salt Lake Police Station', 'type': 'City Police', 'address': 'Sector V, Salt Lake - 700091', 'phone': '033-23590123', 'incharge': 'Inspector Rima Das', 'active': True},
    ],
    'Hyderabad': [
        {'name': 'Abids Police Station', 'type': 'City Police', 'address': 'Abids, Hyderabad - 500001', 'phone': '040-23261234', 'incharge': 'Inspector Srinivas Reddy', 'active': True},
        {'name': 'Banjara Hills Police Station', 'type': 'City Police', 'address': 'Road No. 12, Banjara Hills - 500034', 'phone': '040-23356789', 'incharge': 'Inspector Lakshmi Devi', 'active': True},
        {'name': 'Cyberabad Police Station', 'type': 'Commissionerate', 'address': 'HUDA Techno Enclave, Hitec City - 500081', 'phone': '040-27851234', 'incharge': 'Inspector Pavan Kumar', 'active': True},
    ],
    'Pune': [
        {'name': 'Lashkar Police Station', 'type': 'City Police', 'address': 'Lashkar, Pune - 411001', 'phone': '020-26131234', 'incharge': 'Inspector Suhas Jadhav', 'active': True},
        {'name': 'Kothrud Police Station', 'type': 'City Police', 'address': 'Kothrud, Pune - 411038', 'phone': '020-25386789', 'incharge': 'Inspector Anita Kulkarni', 'active': False},
        {'name': 'Wakad Police Station', 'type': 'City Police', 'address': 'Wakad, Pimpri-Chinchwad - 411057', 'phone': '020-27451234', 'incharge': 'Inspector Rahul Bhosale', 'active': True},
    ],
    'Ahmedabad': [
        {'name': 'Navrangpura Police Station', 'type': 'City Police', 'address': 'Navrangpura, Ahmedabad - 380009', 'phone': '079-26441234', 'incharge': 'Inspector Harish Patel', 'active': True},
        {'name': 'Satellite Police Station', 'type': 'City Police', 'address': 'Satellite Road, Ahmedabad - 380015', 'phone': '079-26736789', 'incharge': 'Inspector Meera Shah', 'active': True},
    ],
    'Nashik': [
        {'name': 'Nashik Road Police Station', 'type': 'City Police', 'address': 'Nashik Road, Nashik - 422101', 'phone': '0253-2451234', 'incharge': 'Inspector Vinod Pawar', 'active': True},
        {'name': 'Gangapur Road Police Station', 'type': 'City Police', 'address': 'Gangapur Road, Nashik - 422013', 'phone': '0253-2231234', 'incharge': 'Inspector Pooja Shinde', 'active': False},
    ],
    'Jaipur': [
        {'name': 'Kotwali Police Station', 'type': 'City Police', 'address': 'Walled City, Jaipur - 302001', 'phone': '0141-2601234', 'incharge': 'Inspector Ram Singh', 'active': True},
        {'name': 'Vaishali Nagar Police Station', 'type': 'City Police', 'address': 'Vaishali Nagar, Jaipur - 302021', 'phone': '0141-2351234', 'incharge': 'Inspector Geeta Sharma', 'active': True},
    ],
    'Lucknow': [
        {'name': 'Hazratganj Police Station', 'type': 'City Police', 'address': 'Hazratganj, Lucknow - 226001', 'phone': '0522-2206234', 'incharge': 'Inspector Anil Yadav', 'active': True},
        {'name': 'Gomtinagar Police Station', 'type': 'City Police', 'address': 'Gomtinagar, Lucknow - 226010', 'phone': '0522-2721234', 'incharge': 'Inspector Sangeeta Mishra', 'active': True},
    ],
}

# Aliases for city names that might appear in reports
CITY_ALIASES = {
    'bangalore': 'Bengaluru', 'bengaluru': 'Bengaluru', 'bengalore': 'Bengaluru',
    'bombay': 'Mumbai', 'calcutta': 'Kolkata', 'madras': 'Chennai',
    'hyderabad': 'Hyderabad', 'delhi': 'Delhi', 'new delhi': 'Delhi',
}

# ── VIEW CODE ────────────────────────────────────────────────────────────────
VIEW_CODE = '''

# ─────────────────────────────────────────────────────────────────────────────
# NEARBY POLICE STATIONS
# ─────────────────────────────────────────────────────────────────────────────
from .views_data import POLICE_STATIONS, CITY_ALIASES

@login_required
def nearby_stations(request):
    """Show police stations near citizen's reported crime areas."""
    # Get cities from user's reports
    my_reports = CrimeReport.objects.filter(reporter=request.user).values_list('city', flat=True)
    report_cities = list(set(my_reports))

    # Map report cities to station cities
    available_cities = set()
    for rc in report_cities:
        normalized = rc.strip().lower()
        mapped = CITY_ALIASES.get(normalized, rc.strip().title())
        if mapped in POLICE_STATIONS:
            available_cities.add(mapped)

    # Also add all cities if admin/no reports
    all_station_cities = sorted(POLICE_STATIONS.keys())
    cities = sorted(available_cities) if available_cities else all_station_cities

    selected_city = request.GET.get('city', '').strip()

    if selected_city and selected_city in POLICE_STATIONS:
        stations_by_city = {selected_city: POLICE_STATIONS[selected_city]}
    else:
        # Show stations for the user's report cities (or all if none)
        stations_by_city = {}
        for city in cities:
            if city in POLICE_STATIONS:
                stations_by_city[city] = POLICE_STATIONS[city]
        if not stations_by_city:
            stations_by_city = {c: POLICE_STATIONS[c] for c in all_station_cities}

    return render(request, 'dashboard/nearby_stations.html', {
        'stations_by_city': stations_by_city,
        'cities': all_station_cities,
        'selected_city': selected_city or None,
        'report_cities': report_cities,
    })
'''

# ── Write views_data.py ──────────────────────────────────────────────────────
views_data_path = 'dashboard/views_data.py'
with open(views_data_path, 'w', encoding='utf-8') as f:
    f.write('"""Static data used by views — police station database."""\n\n')
    f.write('POLICE_STATIONS = ' + repr(POLICE_STATIONS) + '\n\n')
    f.write('CITY_ALIASES = ' + repr(CITY_ALIASES) + '\n')
print(f'views_data.py written - {os.path.getsize(views_data_path)} bytes')

# ── Append nearby_stations view to views.py ─────────────────────────────────
views_path = 'dashboard/views.py'
with open(views_path, 'r', encoding='utf-8') as f:
    views_content = f.read()

if 'def nearby_stations' not in views_content:
    with open(views_path, 'a', encoding='utf-8') as f:
        f.write(VIEW_CODE)
    print('nearby_stations view appended to views.py')
else:
    print('nearby_stations already in views.py - skipping')

# ── Add URL to urls.py ────────────────────────────────────────────────────────
urls_path = 'dashboard/urls.py'
with open(urls_path, 'r', encoding='utf-8') as f:
    urls = f.read()

if 'nearby_stations' not in urls:
    new_entry = "    path('stations/', views.nearby_stations, name='nearby_stations'),\n\n    # Notifications\n"
    urls = urls.replace('    # Notifications\n', new_entry)
    with open(urls_path, 'w', encoding='utf-8') as f:
        f.write(urls)
    print('nearby_stations URL added to urls.py')
else:
    print('nearby_stations URL already in urls.py')

print('Done.')
