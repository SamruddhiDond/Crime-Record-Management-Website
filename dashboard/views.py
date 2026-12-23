from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError

from . import services, utils
from .models import UserProfile, CrimeReport, Notification

import folium
from folium.plugins import HeatMap
import networkx as nx
import json
import re


# ─────────────────────────────────────────────────────────────────────────────
# LANDING PAGE (pre-login role selector)
# ─────────────────────────────────────────────────────────────────────────────
def landing(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    return render(request, 'landing.html')


# ─────────────────────────────────────────────────────────────────────────────
# CITIZEN LOGIN / SIGNUP
# ─────────────────────────────────────────────────────────────────────────────
@require_http_methods(["GET", "POST"])
def citizen_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Check if this is actually a citizen
            try:
                profile = user.profile
                if profile.role == 'police':
                    messages.error(request, 'Police officers must use the Police Login portal.')
                    return render(request, 'registration/citizen_login.html')
            except UserProfile.DoesNotExist:
                pass
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('dashboard:index')
        else:
            messages.error(request, 'Invalid username or password. Please try again.')

    return render(request, 'registration/citizen_login.html')


def citizen_signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        phone = request.POST.get('phone', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        # Validation
        if not all([first_name, email, username, password1, password2]):
            messages.error(request, 'All required fields must be filled in.')
            return render(request, 'registration/citizen_signup.html')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'registration/citizen_signup.html')

        if len(password1) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return render(request, 'registration/citizen_signup.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'This username is already taken.')
            return render(request, 'registration/citizen_signup.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'registration/citizen_signup.html')

        try:
            user = User.objects.create_user(
                username=username, email=email, password=password1,
                first_name=first_name, last_name=last_name
            )
            UserProfile.objects.create(user=user, role='citizen', phone=phone)
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('dashboard:citizen_login')
        except IntegrityError:
            messages.error(request, 'An error occurred. Please try again.')

    return render(request, 'registration/citizen_signup.html')


# ─────────────────────────────────────────────────────────────────────────────
# POLICE LOGIN / SIGNUP
# ─────────────────────────────────────────────────────────────────────────────
@require_http_methods(["GET", "POST"])
def police_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')

    if request.method == 'POST':
        police_id = request.POST.get('police_id', '').strip()
        password = request.POST.get('password', '').strip()

        # Find user by police_id
        try:
            profile = UserProfile.objects.get(police_id=police_id, role='police')
            user = authenticate(request, username=profile.user.username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome, Officer {user.first_name or user.username}!')
                return redirect('dashboard:index')
            else:
                messages.error(request, 'Invalid Police ID or password.')
        except UserProfile.DoesNotExist:
            messages.error(request, 'No officer found with this Police ID.')

    return render(request, 'registration/police_login.html')


def police_signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        police_id = request.POST.get('police_id', '').strip()
        badge_number = request.POST.get('badge_number', '').strip()
        department = request.POST.get('department', '').strip()
        username = request.POST.get('username', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if not all([first_name, police_id, username, password1, password2]):
            messages.error(request, 'All required fields must be filled in.')
            return render(request, 'registration/police_signup.html')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'registration/police_signup.html')

        if len(password1) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return render(request, 'registration/police_signup.html')

        if UserProfile.objects.filter(police_id=police_id).exists():
            messages.error(request, 'This Police ID is already registered.')
            return render(request, 'registration/police_signup.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'This username is already taken.')
            return render(request, 'registration/police_signup.html')

        try:
            user = User.objects.create_user(
                username=username, password=password1,
                first_name=first_name, last_name=last_name
            )
            UserProfile.objects.create(
                user=user, role='police', police_id=police_id
            )
            messages.success(request, 'Officer account created. Please log in with your Police ID.')
            return redirect('dashboard:police_login')
        except IntegrityError:
            messages.error(request, 'An error occurred. Please try again.')

    return render(request, 'registration/police_signup.html')


# ─────────────────────────────────────────────────────────────────────────────
# LEGACY LOGIN/SIGNUP (kept for backward compat)
# ─────────────────────────────────────────────────────────────────────────────
@require_http_methods(["GET", "POST"])
def login_view(request):
    return redirect('dashboard:landing')


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('dashboard:landing')


def signup(request):
    return redirect('dashboard:landing')


# ─────────────────────────────────────────────────────────────────────────────
# FORGOT PASSWORD (simple)
# ─────────────────────────────────────────────────────────────────────────────
def forgot_password(request):
    return render(request, 'registration/forgot_password.html')


# ─────────────────────────────────────────────────────────────────────────────
# DASHBOARD (role-aware)
# ─────────────────────────────────────────────────────────────────────────────
@login_required
def index(request):
    try:
        profile = request.user.profile
        user_role = profile.role
    except UserProfile.DoesNotExist:
        user_role = 'citizen'

    try:
        df = services.load_dataset()
    except FileNotFoundError as e:
        messages.error(request, str(e))
        df = None

    total_crimes = len(df) if df is not None else 0
    total_cities = df['City'].nunique() if df is not None else 0
    top_city = None
    if df is not None and not df.empty:
        top_city = df['City'].value_counts().idxmax()

    if user_role == 'police':
        reports = CrimeReport.objects.all().order_by('-created_at')[:20]
        pending_count = CrimeReport.objects.filter(status='pending').count()
        context = {
            'total_crimes': total_crimes,
            'total_cities': total_cities,
            'top_city': top_city,
            'user_role': user_role,
            'reports': reports,
            'pending_count': pending_count,
        }
        return render(request, 'dashboard/police_dashboard.html', context)
    else:
        my_reports = CrimeReport.objects.filter(reporter=request.user).order_by('-created_at')
        my_pending_count = my_reports.filter(status='pending').count()
        notifications = Notification.objects.filter(recipient=request.user, is_read=False)[:10]
        context = {
            'total_crimes': total_crimes,
            'total_cities': total_cities,
            'top_city': top_city,
            'user_role': user_role,
            'my_reports': my_reports,
            'my_pending_count': my_pending_count,
            'notifications': notifications,
        }
        return render(request, 'dashboard/citizen_dashboard.html', context)


# ─────────────────────────────────────────────────────────────────────────────
# CITIZEN: SUBMIT CRIME REPORT
# ─────────────────────────────────────────────────────────────────────────────
@login_required
@require_http_methods(["GET", "POST"])
def submit_report(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        crime_type = request.POST.get('crime_type', 'other')
        description = request.POST.get('description', '').strip()
        location = request.POST.get('location', '').strip()
        city = request.POST.get('city', '').strip()
        date_of_incident = request.POST.get('date_of_incident', '')

        if not all([title, description, location, city, date_of_incident]):
            messages.error(request, 'All fields are required.')
        else:
            report = CrimeReport.objects.create(
                reporter=request.user,
                title=title,
                crime_type=crime_type,
                description=description,
                location=location,
                city=city,
                date_of_incident=date_of_incident,
            )
            messages.success(request, f'Report submitted! Your reference number: {report.reference_number}')
            return redirect('dashboard:index')

    crime_types = CrimeReport.CRIME_TYPES
    return render(request, 'dashboard/submit_report.html', {'crime_types': crime_types})


# ─────────────────────────────────────────────────────────────────────────────
# POLICE: UPDATE REPORT STATUS
# ─────────────────────────────────────────────────────────────────────────────
@login_required
def update_report(request, report_id):
    try:
        profile = request.user.profile
        if profile.role != 'police':
            messages.error(request, 'Access denied.')
            return redirect('dashboard:index')
    except UserProfile.DoesNotExist:
        messages.error(request, 'Access denied.')
        return redirect('dashboard:index')

    report = get_object_or_404(CrimeReport, id=report_id)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        officer_notes = request.POST.get('officer_notes', '')
        if new_status in dict(CrimeReport.STATUS_CHOICES):
            old_status = report.status
            report.status = new_status
            report.officer_notes = officer_notes
            report.assigned_officer = request.user
            report.save()
            # Notify citizen if status changed
            if new_status != old_status and report.reporter:
                status_labels = {
                    'under_review': 'Under Review',
                    'investigating': 'Investigating',
                    'resolved': 'Resolved ✅',
                    'closed': 'Closed 🔒',
                    'pending': 'Pending',
                }
                label = status_labels.get(new_status, new_status)
                note_part = f' Officer note: "{officer_notes}"' if officer_notes.strip() else ''
                Notification.objects.create(
                    recipient=report.reporter,
                    report=report,
                    message=f'Your case #{report.reference_number} — "{report.title}" status changed to {label}.{note_part}',
                )
            messages.success(request, f'Report #{report.reference_number} updated to: {report.get_status_display()}')
        return redirect('dashboard:index')

    return render(request, 'dashboard/update_report.html', {
        'report': report,
        'status_choices': CrimeReport.STATUS_CHOICES,
    })


# ─────────────────────────────────────────────────────────────────────────────
# EXISTING VIEWS (from original code)
# ─────────────────────────────────────────────────────────────────────────────
@login_required
def heatmap_view(request):
    try:
        df = services.load_dataset()
    except FileNotFoundError as e:
        messages.error(request, str(e))
        return render(request, 'dashboard/heatmap.html', {'map_html': ''})

    df = df.copy()
    df['Latitude'] = df['City'].map(lambda x: utils.map_city_to_coords(x)[0] if utils.map_city_to_coords(x) else None)
    df['Longitude'] = df['City'].map(lambda x: utils.map_city_to_coords(x)[1] if utils.map_city_to_coords(x) else None)
    df = df.dropna(subset=['Latitude', 'Longitude'])

    m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)
    heat_data = df[['Latitude', 'Longitude']].values.tolist()
    HeatMap(heat_data, radius=20, blur=25, max_zoom=10).add_to(m)

    map_html = m._repr_html_()
    return render(request, 'dashboard/heatmap.html', {'map_html': map_html})


@login_required
def prediction_view(request):
    try:
        df = services.extract_years()
    except FileNotFoundError as e:
        messages.error(request, str(e))
        return render(request, 'dashboard/prediction.html', {})

    cities = sorted(df['City'].dropna().unique().tolist())
    selected = request.GET.get('city') or (cities[0] if cities else None)
    chart_data = {'labels': [], 'values': []}
    if selected:
        city_data = df[df['City'] == selected]
        counts = city_data.groupby('Year').size().sort_index()
        chart_data['labels'] = counts.index.fillna('Unknown').astype(int).tolist()
        chart_data['values'] = counts.values.tolist()

    return render(request, 'dashboard/prediction.html', {'cities': cities, 'selected': selected, 'chart_data': chart_data})


@login_required
def patrol_view(request):
    try:
        df = services.load_dataset()
    except FileNotFoundError as e:
        messages.error(request, str(e))
        return render(request, 'dashboard/patrol.html', {})

    counts = df['City'].value_counts().head(6)
    cities = counts.index.tolist()

    G = nx.Graph()
    for city in cities:
        G.add_node(city, risk=int(counts[city]))
    for i in range(len(cities)):
        for j in range(i + 1, len(cities)):
            G.add_edge(cities[i], cities[j], weight=1)

    if cities:
        start = cities[0]
        path = list(nx.dfs_tree(G, start))
    else:
        path = []

    explanation = 'Patrol order is determined by taking the top cities by incident count and performing a DFS traversal of a complete graph constructed among them.'
    return render(request, 'dashboard/patrol.html', {'path': path, 'explanation': explanation, 'counts': counts.to_dict()})


@login_required
def ranking_view(request):
    try:
        df = services.load_dataset()
    except FileNotFoundError as e:
        messages.error(request, str(e))
        return render(request, 'dashboard/ranking.html', {'page_obj': None})

    ranking = df['City'].value_counts().reset_index()
    ranking.columns = ['City', 'Crime_Count']
    paginator = Paginator(ranking.to_dict('records'), 25)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'dashboard/ranking.html', {'page_obj': page_obj})


# ─────────────────────────────────────────────────────────────────────────────
# CHATBOT HELPER
# ─────────────────────────────────────────────────────────────────────────────
def _bot_reply(msg):
    """
    Smart rule-based reply engine.
    Handles crime-system topics AND general questions.
    Always returns a meaningful response — never a dead end.
    """
    # ── Greetings ─────────────────────────────────────────────────────────────
    if re.search(r'\b(hi|hello|hey|howdy|namaste|greetings|good morning|good evening|good afternoon)\b', msg):
        return (
            "Hello! 👮 I'm **CrimeBot AI** — your Smart Crime System assistant.\n\n"
            "I can answer questions about crime stats, cities, heatmaps, patrol, predictions, and more.\n"
            "Ask me anything — or type **help** for a full list of topics!"
        )

    # ── Help ──────────────────────────────────────────────────────────────────
    if re.search(r'\b(help|commands|topics|what can you do|capabilities|options)\b', msg):
        return (
            "Here's what I can help with:\n"
            "• 📊 Crime statistics & totals\n"
            "• 🏙️ Top 5 risky cities\n"
            "• 🟢 Safest / low-crime cities\n"
            "• 🗺️ Crime heatmap info\n"
            "• 📈 Crime predictions & trends\n"
            "• 🚔 Patrol route optimization\n"
            "• 🏆 City risk rankings\n"
            "• 🔍 Crime types & categories\n"
            "• 📁 Dataset information\n"
            "• 🚨 Emergency contact numbers\n"
            "• 🧭 System navigation help\n\n"
            "Just ask naturally in plain English!"
        )

    # ── Crime statistics ───────────────────────────────────────────────────────
    if re.search(r'(crime stat|total crime|how many crime|crime count|crime incident|crime figure|crime number|statistics|incidents recorded|crime record)', msg):
        try:
            df = services.load_dataset()
            total = len(df)
            top_city = df['City'].value_counts().idxmax()
            cities = df['City'].nunique()
            return (
                f"📊 **Current Crime Statistics:**\n"
                f"• Total Incidents: **{total:,}**\n"
                f"• Cities Monitored: **{cities}**\n"
                f"• Highest Risk City: **{top_city}**\n\n"
                f"Visit the [Dashboard](/dashboard/) for full charts."
            )
        except Exception:
            return "I couldn't load crime data right now. Please check system status."

    # ── Safe / low-crime cities ───────────────────────────────────────────────
    if re.search(r'(safe city|safest city|which city is safe|low crime city|least crime|peaceful city|best city to live|good city|less crime)', msg):
        try:
            df = services.load_dataset()
            bottom5 = df['City'].value_counts().tail(5)
            lines = [f"{i+1}. **{city}** — {count:,} incidents" for i, (city, count) in enumerate(bottom5.items())]
            return (
                "🟢 **Cities with Lowest Recorded Incidents:**\n"
                + "\n".join(lines)
                + "\n\n⚠️ Lower numbers may reflect lower reporting rates. Always verify with local authorities.\n"
                + "View full list at [Risk Ranking](/ranking/)."
            )
        except Exception:
            return "Unable to retrieve data right now. Try [Risk Ranking](/ranking/)."

    # ── Top risky cities ──────────────────────────────────────────────────────
    if re.search(r'(top city|risky city|most dangerous city|highest crime city|worst city|crime hotspot|dangerous city|which city has most crime|top 5 city)', msg):
        try:
            df = services.load_dataset()
            top5 = df['City'].value_counts().head(5)
            lines = [f"{i+1}. **{city}** — {count:,} incidents" for i, (city, count) in enumerate(top5.items())]
            return (
                "🏙️ **Top 5 Highest Risk Cities:**\n"
                + "\n".join(lines)
                + "\n\nView the full list at [Risk Ranking](/ranking/)."
            )
        except Exception:
            return "Unable to retrieve city rankings at this time."

    # ── Heatmap ───────────────────────────────────────────────────────────────
    if re.search(r'(heatmap|heat map|crime map|geographic|crime location|map of crime|where is crime|crime area|hotspot)', msg):
        return (
            "🗺️ **Crime Heatmap** shows geographic crime distribution across India.\n"
            "• 🔴 Red = high crime density\n"
            "• 🟡 Yellow = moderate density\n"
            "• 🟢 Green = lower density\n\n"
            "The map is interactive with zoom support.\n"
            "[Open Heatmap](/heatmap/)"
        )

    # ── Prediction / trend ────────────────────────────────────────────────────
    if re.search(r'(crime predict|crime forecast|crime trend|crime pattern|crime growth|yearly crime|crime by year|future crime|crime projection|crime analysis)', msg):
        return (
            "📈 **Crime Prediction** uses historical year-wise data.\n"
            "• Select any city to view yearly incident counts\n"
            "• Charts show crime distribution by year\n"
            "• Supports resource allocation and planning\n\n"
            "[Open Prediction](/prediction/)"
        )

    # ── Patrol routes ─────────────────────────────────────────────────────────
    if re.search(r'(patrol route|patrol schedule|patrol plan|police patrol|police route|best route|deployment route|optimized route|dfs route|patrol optimization)', msg):
        return (
            "🚔 **Patrol Route Optimizer** uses graph-based DFS algorithm.\n"
            "• Top 6 high-crime cities form a network\n"
            "• DFS generates the optimal patrol order\n"
            "• Ensures maximum area coverage with minimum travel\n\n"
            "[Open Patrol Planner](/patrol/)"
        )

    # ── Ranking ───────────────────────────────────────────────────────────────
    if re.search(r'(city ranking|risk ranking|city rank|risk rank|leaderboard|all cities|list of cities|full city list|cities by crime)', msg):
        try:
            df = services.load_dataset()
            total_cities = df['City'].nunique()
            return (
                f"🏆 **Risk Ranking** lists all **{total_cities}** cities sorted by crime incidents.\n"
                f"• Paginated view (25 cities per page)\n"
                f"• Updated in real-time from the dataset\n\n"
                f"[Open Risk Ranking](/ranking/)"
            )
        except Exception:
            return "🏆 View all cities at [Risk Ranking](/ranking/)."

    # ── Crime types ───────────────────────────────────────────────────────────
    if re.search(r'(crime type|type of crime|crime category|kinds of crime|what crimes|murder|theft|robbery|assault|burglary|fraud|kidnap|dacoity|extortion|arson)', msg):
        return (
            "🔍 **Crime Categories in the System:**\n"
            "• 🔪 **Violent** — murder, assault, robbery\n"
            "• 💰 **Property** — theft, burglary, dacoity\n"
            "• 💻 **Economic** — fraud, extortion\n"
            "• 👤 **Against persons** — kidnapping, trafficking\n\n"
            "The dataset includes reported crimes from major Indian cities."
        )

    # ── Dataset info ──────────────────────────────────────────────────────────
    if re.search(r'(dataset|data source|where is data|data from|data size|how many records|csv file|crime data file|india crime data)', msg):
        try:
            df = services.load_dataset()
            return (
                f"📁 **Dataset Information:**\n"
                f"• Source: Indian Crime Statistics Dataset\n"
                f"• Total Records: **{len(df):,}**\n"
                f"• Cities Covered: **{df['City'].nunique()}**\n"
                f"• Format: CSV — loaded in real-time"
            )
        except Exception:
            return "📁 The system uses the Indian Crime Statistics CSV dataset."

    # ── Dashboard ─────────────────────────────────────────────────────────────
    if re.search(r'(dashboard|home page|main page|overview|system overview|landing page)', msg):
        return (
            "🏠 **Dashboard** is the main hub showing:\n"
            "• Total recorded crime incidents\n"
            "• Highest risk city\n"
            "• Number of monitored cities\n"
            "• Quick access to all features\n\n"
            "[Go to Dashboard](/)"
        )

    # ── Login/Logout/Signup ───────────────────────────────────────────────────
    if re.search(r'\b(login|log in|sign in|cant login|cannot login)\b', msg):
        return "🔐 Visit the [Login Page](/login/) to sign in with your credentials."
    if re.search(r'\b(logout|log out|sign out)\b', msg):
        return "👋 Click your **username** in the top-right corner → select **Logout**."
    if re.search(r'\b(signup|sign up|register|create account|new account)\b', msg):
        return "📝 Visit the [Sign Up Page](/signup/) to create a new department account."

    # ── Emergency numbers ─────────────────────────────────────────────────────
    if re.search(r'(emergency|police number|helpline|sos|ambulance|fire brigade|national emergency|distress call|100|108|112)', msg):
        return (
            "🚨 **Emergency Numbers (India):**\n"
            "• Police: **100**\n"
            "• Ambulance: **108**\n"
            "• Fire Brigade: **101**\n"
            "• Women Helpline: **1091**\n"
            "• Child Helpline: **1098**\n"
            "• National Emergency: **112**"
        )

    # ── About the system ──────────────────────────────────────────────────────
    if re.search(r'(about this system|what is smart crime|what is this app|what is this system|about the project|project info|system info|built with|tech stack)', msg):
        return (
            "🛡️ **Smart Crime System** — Government-grade crime analytics platform.\n\n"
            "Features:\n"
            "• 📊 Real-time crime statistics\n"
            "• 🗺️ Interactive crime heatmap\n"
            "• 📈 Year-wise trend predictions\n"
            "• 🚔 AI patrol route optimizer (DFS)\n"
            "• 🏆 City risk rankings\n\n"
            "**Stack:** Django · Python · Folium · NetworkX · Chart.js"
        )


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

    # ── Navigation ────────────────────────────────────────────────────────────
    if re.search(r'(how to navigate|how to use|navigate to|where to find|how do i access|system pages|menu options)', msg):
        return (
            "🧭 **System Navigation:**\n"
            "• 🏠 [Dashboard](/) — Home & overview\n"
            "• 🗺️ [Heatmap](/heatmap/) — Geographic view\n"
            "• 📈 [Prediction](/prediction/) — Trend graphs\n"
            "• 🚔 [Patrol](/patrol/) — Route optimizer\n"
            "• 🏆 [Ranking](/ranking/) — City risk list"
        )

    # ── General knowledge: Capitals ───────────────────────────────────────────
    if re.search(r'capital of', msg):
        capitals = {
            'india': 'New Delhi', 'france': 'Paris', 'usa': 'Washington D.C.',
            'uk': 'London', 'japan': 'Tokyo', 'china': 'Beijing',
            'australia': 'Canberra', 'germany': 'Berlin', 'russia': 'Moscow',
            'canada': 'Ottawa', 'brazil': 'Brasília', 'italy': 'Rome',
            'spain': 'Madrid', 'pakistan': 'Islamabad', 'bangladesh': 'Dhaka',
        }
        for country, capital in capitals.items():
            if country in msg:
                return f"🌍 The capital of **{country.title()}** is **{capital}**."
        return "🌍 I know capitals of many countries! Try asking: 'Capital of India' or 'Capital of France'."

    # ── General: Time / Date ──────────────────────────────────────────────────
    if re.search(r"(what time|current time|what date|today's date|what day)", msg):
        from datetime import datetime
        now = datetime.now()
        return f"🕐 Current date and time: **{now.strftime('%d %B %Y, %I:%M %p')}** (server time)"

    # ── General: Science trivia ───────────────────────────────────────────────
    if re.search(r'(who invented|who discovered|what is gravity|speed of light|water formula|boiling point|planet)', msg):
        trivia = {
            'telephone': ('telephone', 'Alexander Graham Bell', '1876'),
            'electricity': ('electricity', 'Benjamin Franklin', '1752'),
            'gravity': ('gravity', 'Isaac Newton', '1687'),
            'internet': ('internet', 'Tim Berners-Lee', '1989'),
            'computer': ('computer', 'Charles Babbage', '1822'),
            'airplane': ('airplane', 'Wright Brothers', '1903'),
        }
        for key, (thing, person, year) in trivia.items():
            if key in msg:
                return f"💡 **{thing.title()}** was invented by **{person}** around **{year}**."
        if 'gravity' in msg:
            return "💡 **Gravity** is a fundamental force described by Isaac Newton in 1687 and later by Einstein's General Relativity in 1915."
        if 'speed of light' in msg:
            return "💡 The **speed of light** is approximately **299,792,458 m/s** (about 3×10⁸ m/s) in a vacuum."
        if 'water' in msg:
            return "💡 The chemical formula for **water** is **H₂O** (2 hydrogen atoms + 1 oxygen atom)."

    # ── Appreciation / thanks ─────────────────────────────────────────────────
    if re.search(r'\b(thank you|thanks|thank|great|awesome|good job|well done|nice|helpful|excellent|brilliant|amazing|cool|superb)\b', msg):
        return "You're welcome! 🫡 Anything else I can help with?"

    # ── Goodbye ───────────────────────────────────────────────────────────────
    if re.search(r'\b(bye|goodbye|see you|take care|farewell|good night|goodnight|cya)\b', msg):
        return "Goodbye! 👮 Stay safe and vigilant. 🚔"

    # ── How are you ───────────────────────────────────────────────────────────
    if re.search(r"(how are you|how do you do|are you ok|you good|how's it going)", msg):
        return "I'm fully operational and ready to assist! 🤖 Ask me anything about crime analytics or the system."

    # ── Who are you ───────────────────────────────────────────────────────────
    if re.search(r'(who are you|what are you|are you a bot|are you ai|are you human|your name)', msg):
        return (
            "I'm **CrimeBot AI** 🤖 — the intelligent assistant for the Smart Crime System.\n\n"
            "I'm a rule-based AI specialized in crime analytics for Indian cities.\n"
            "I can answer questions about crime data, city safety, patrol routes, and more!\n"
            "Type **help** to see everything I can do."
        )

    # ── Smart universal fallback ──────────────────────────────────────────────
    try:
        df = services.load_dataset()
        total = len(df)
        top_city = df['City'].value_counts().idxmax()
        safe_city = df['City'].value_counts().idxmin()
        cities = df['City'].nunique()
        return (
            f"🤖 I may not have a specific answer for that, but here's what I know:\n\n"
            f"📊 **Live Crime Summary:**\n"
            f"• Total records: **{total:,}**\n"
            f"• Cities monitored: **{cities}**\n"
            f"• Most incidents: **{top_city}**\n"
            f"• Fewest incidents: **{safe_city}**\n\n"
            f"💬 Try asking: *crime stats, safe cities, top risky cities, heatmap, patrol, predictions, emergency numbers*"
        )
    except Exception:
        return (
            "🤖 I'm **CrimeBot AI** — your crime analytics assistant!\n\n"
            "I can help with:\n"
            "• Crime statistics & city safety\n"
            "• Heatmaps, predictions, patrol routes\n"
            "• Emergency numbers & system navigation\n\n"
            "Type **help** for the complete list!"
        )


# ─────────────────────────────────────────────────────────────────────────────
# CHATBOT API VIEW
# ─────────────────────────────────────────────────────────────────────────────
@csrf_exempt
@login_required
def chatbot_api(request):
    """CrimeBot AI — Smart chatbot API endpoint."""
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        data = json.loads(request.body)
        msg = data.get('message', '').strip().lower()
    except (json.JSONDecodeError, AttributeError):
        return JsonResponse({'reply': "I couldn't understand that. Please try again."})

    if not msg:
        return JsonResponse({'reply': "Please type a message and I'll do my best to help! 😊"})

    reply = _bot_reply(msg)
    return JsonResponse({'reply': reply})


# ─────────────────────────────────────────────────────────────────────────────
# NOTIFICATIONS
# ─────────────────────────────────────────────────────────────────────────────
@login_required
def mark_notifications_read(request):
    """Mark all notifications as read for the current user."""
    Notification.objects.filter(recipient=request.user, is_read=False).update(is_read=True)
    return JsonResponse({'status': 'ok'})


# ─────────────────────────────────────────────────────────────────────────────
# NEARBY POLICE STATIONS
# ─────────────────────────────────────────────────────────────────────────────
from .views_data import POLICE_STATIONS, CITY_ALIASES

@login_required
def nearby_stations(request):
    """Show police stations near citizen's reported crime areas only."""
    # Get cities from user's own crime reports
    my_reports = CrimeReport.objects.filter(reporter=request.user).values_list('city', flat=True)
    report_cities_raw = list(set(my_reports))

    # Map report city names to station database keys
    all_station_cities = sorted(POLICE_STATIONS.keys())
    filter_cities = set()  # citizen's station-mapped cities (for chips + results)
    for rc in report_cities_raw:
        normalized = rc.strip().lower()
        mapped = CITY_ALIASES.get(normalized, rc.strip().title())
        if mapped in POLICE_STATIONS:
            filter_cities.add(mapped)
    filter_cities = sorted(filter_cities)

    # If citizen has no reports yet, show ALL cities (fallback)
    chips = filter_cities if filter_cities else all_station_cities

    selected_city = request.GET.get('city', '').strip()

    # Build stations to display
    if selected_city and selected_city in POLICE_STATIONS:
        # Specific city requested via filter chip
        stations_by_city = {selected_city: POLICE_STATIONS[selected_city]}
    elif chips:
        # Show only stations from the citizen's reported cities
        stations_by_city = {city: POLICE_STATIONS[city] for city in chips if city in POLICE_STATIONS}
    else:
        stations_by_city = {c: POLICE_STATIONS[c] for c in all_station_cities}

    return render(request, 'dashboard/nearby_stations.html', {
        'stations_by_city': stations_by_city,
        'cities': chips,               # Only citizen's cities for filter chips
        'selected_city': selected_city or None,
        'report_cities': report_cities_raw,
        'has_reports': bool(filter_cities),
    })
