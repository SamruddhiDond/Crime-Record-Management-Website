"""Write the nearby_stations.html template."""

TEMPLATE = r"""{% extends 'base.html' %}
{% load static %}
{% block content %}

<div class="dash-wrap">

  <!-- Sidebar (same as citizen) -->
  <aside class="dash-sidebar">
    <div class="sidebar-profile">
      <div class="sidebar-avatar"><i class="fas fa-user"></i></div>
      <div class="sidebar-name">{{ user.first_name|default:user.username }}</div>
      <div class="sidebar-role">Citizen</div>
    </div>
    <nav class="sidebar-nav">
      <a class="sidebar-link" href="{% url 'dashboard:index' %}"><i class="fas fa-th-large"></i><span> Dashboard</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:submit_report' %}"><i class="fas fa-plus-circle"></i><span> Submit Report</span></a>
      <a class="sidebar-link active" href="{% url 'dashboard:nearby_stations' %}"><i class="fas fa-building"></i><span> Police Stations</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:heatmap' %}"><i class="fas fa-map-marked-alt"></i><span> Crime Heatmap</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:prediction' %}"><i class="fas fa-chart-line"></i><span> Prediction</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:ranking' %}"><i class="fas fa-trophy"></i><span> Risk Ranking</span></a>
    </nav>
    <div class="sidebar-emergency">
      <div class="sidebar-emergency-title"><i class="fas fa-phone"></i> Emergency</div>
      <div class="sidebar-emergency-num">Police: <strong>100</strong></div>
      <div class="sidebar-emergency-num">Ambulance: <strong>108</strong></div>
      <div class="sidebar-emergency-num">National: <strong>112</strong></div>
    </div>
  </aside>

  <!-- Main -->
  <div class="dash-main">

    <!-- Header -->
    <div class="dash-header">
      <div>
        <h1 class="dash-title"><i class="fas fa-building" style="color:#1a3d5c;margin-right:.3rem;"></i>Nearby Police Stations</h1>
        <p class="dash-subtitle">Find police stations near your reported crime areas</p>
      </div>
      <div class="dash-header-right">
        <a href="{% url 'dashboard:index' %}" class="back-btn"><i class="fas fa-arrow-left"></i> Back to Dashboard</a>
      </div>
    </div>

    <!-- City Filter -->
    <div class="city-filter-bar">
      <span class="filter-label"><i class="fas fa-map-marker-alt"></i> Filter by city:</span>
      <div class="city-chips">
        <a href="{% url 'dashboard:nearby_stations' %}" class="city-chip {% if not selected_city %}active{% endif %}">All Cities</a>
        {% for city in cities %}
        <a href="?city={{ city }}" class="city-chip {% if city == selected_city %}active{% endif %}">{{ city }}</a>
        {% endfor %}
      </div>
    </div>

    <!-- Stations Grid -->
    {% if stations_by_city %}
    {% for city, stations in stations_by_city.items %}
    <div class="station-section">
      <div class="station-section-header">
        <i class="fas fa-map-pin"></i> {{ city }}
        <span class="station-count">{{ stations|length }} station{{ stations|length|pluralize }}</span>
      </div>
      <div class="stations-grid">
        {% for station in stations %}
        <div class="station-card">
          <div class="station-card-top">
            <div class="station-icon-wrap">
              <i class="fas fa-shield-alt"></i>
            </div>
            <div class="station-meta">
              <div class="station-name">{{ station.name }}</div>
              <div class="station-type">{{ station.type }}</div>
            </div>
          </div>
          <div class="station-info">
            <div class="station-info-row"><i class="fas fa-map-marker-alt"></i> {{ station.address }}</div>
            <div class="station-info-row"><i class="fas fa-phone"></i> {{ station.phone }}</div>
            {% if station.incharge %}
            <div class="station-info-row"><i class="fas fa-user-shield"></i> SHO: {{ station.incharge }}</div>
            {% endif %}
          </div>
          <div class="station-card-footer">
            <span class="station-status {% if station.active %}status-active{% else %}status-inactive{% endif %}">
              <span class="dot"></span>
              {% if station.active %}24x7 Active{% else %}Daytime Only{% endif %}
            </span>
            <a href="https://www.google.com/maps/search/{{ station.name }}+{{ city }}+police+station" target="_blank" class="station-map-btn">
              <i class="fas fa-map"></i> View Map
            </a>
          </div>
        </div>
        {% endfor %}
      </div>
    </div>
    {% endfor %}
    {% else %}
    <div class="empty-state">
      <i class="fas fa-search empty-icon"></i>
      <p>No stations found</p>
      <small>Try selecting a different city from your reports</small>
    </div>
    {% endif %}

  </div>
</div>

<style>
.dash-wrap{display:flex;min-height:calc(100vh - 106px);}
.dash-sidebar{width:220px;background:linear-gradient(180deg,#0d1f2d,#1a3d5c);flex-shrink:0;display:flex;flex-direction:column;position:sticky;top:0;height:calc(100vh - 106px);overflow-y:auto;}
.dash-main{flex:1;padding:1.1rem 1.3rem;background:#f0f4f8;display:flex;flex-direction:column;gap:.9rem;min-width:0;}
.sidebar-profile{padding:1.25rem 1rem .9rem;text-align:center;border-bottom:1px solid rgba(255,255,255,.1);}
.sidebar-avatar{width:52px;height:52px;border-radius:50%;background:rgba(74,123,167,.2);border:2.5px solid #4a7ba7;display:flex;align-items:center;justify-content:center;font-size:1.35rem;color:#4a7ba7;margin:0 auto .5rem;}
.sidebar-name{color:#fff;font-weight:700;font-size:.88rem;}
.sidebar-role{color:rgba(74,123,167,.85);font-size:.7rem;}
.sidebar-nav{padding:.65rem .55rem;flex:1;}
.sidebar-link{display:flex;align-items:center;gap:.6rem;padding:.6rem .8rem;border-radius:8px;color:rgba(255,255,255,.7);font-size:.81rem;font-weight:500;text-decoration:none;transition:all .2s;margin-bottom:.2rem;}
.sidebar-link:hover,.sidebar-link.active{background:rgba(74,123,167,.2);color:#7cb8e8;}
.sidebar-link i{width:16px;text-align:center;}
.sidebar-emergency{padding:.8rem 1rem;border-top:1px solid rgba(255,255,255,.1);font-size:.73rem;}
.sidebar-emergency-title{color:rgba(74,123,167,.9);font-weight:700;margin-bottom:.35rem;}
.sidebar-emergency-num{color:rgba(255,255,255,.6);margin-bottom:.15rem;}
.dash-header{display:flex;align-items:center;justify-content:space-between;}
.dash-title{font-size:1.3rem;font-weight:800;color:#0d1f2d;margin:0;}
.dash-subtitle{font-size:.76rem;color:#888;margin:.1rem 0 0;}
.dash-header-right{display:flex;align-items:center;gap:.65rem;}
.back-btn{background:#fff;border:1.5px solid #e2e8f0;color:#1a3d5c;border-radius:8px;padding:.42rem .9rem;font-size:.79rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.35rem;}
.back-btn:hover{border-color:#1a3d5c;color:#1a3d5c;}

/* City Filter Bar */
.city-filter-bar{background:#fff;border-radius:12px;padding:.75rem 1rem;display:flex;align-items:center;gap:.75rem;flex-wrap:wrap;box-shadow:0 2px 8px rgba(0,0,0,.06);}
.filter-label{font-size:.8rem;font-weight:700;color:#1a3d5c;white-space:nowrap;}
.city-chips{display:flex;flex-wrap:wrap;gap:.4rem;}
.city-chip{background:#f1f5f9;color:#475569;border-radius:20px;padding:.28rem .75rem;font-size:.75rem;font-weight:600;text-decoration:none;transition:all .18s;}
.city-chip:hover{background:#e2e8f0;color:#1a3d5c;}
.city-chip.active{background:#1a3d5c;color:#fff;}

/* Station Sections */
.station-section{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 2px 10px rgba(0,0,0,.06);}
.station-section-header{display:flex;align-items:center;gap:.55rem;padding:.85rem 1.1rem;background:linear-gradient(90deg,#0d1f2d,#1a3d5c);color:#fff;font-size:.9rem;font-weight:700;border-bottom:3px solid #d4af37;}
.station-section-header i{color:#d4af37;}
.station-count{margin-left:auto;background:rgba(212,175,55,.2);color:#d4af37;border-radius:20px;padding:.1rem .65rem;font-size:.72rem;font-weight:700;}
.stations-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:1px;background:#f1f5f9;}

/* Station Card */
.station-card{background:#fff;padding:1rem 1.1rem;display:flex;flex-direction:column;gap:.65rem;transition:box-shadow .2s;}
.station-card:hover{box-shadow:inset 0 0 0 1.5px #4a7ba7;}
.station-card-top{display:flex;align-items:flex-start;gap:.75rem;}
.station-icon-wrap{width:42px;height:42px;border-radius:10px;background:linear-gradient(135deg,#1a3d5c,#4a7ba7);display:flex;align-items:center;justify-content:center;font-size:1.1rem;color:#fff;flex-shrink:0;}
.station-name{font-size:.88rem;font-weight:700;color:#0d1f2d;}
.station-type{font-size:.7rem;color:#4a7ba7;margin-top:.1rem;font-weight:600;}
.station-info{display:flex;flex-direction:column;gap:.3rem;}
.station-info-row{display:flex;align-items:flex-start;gap:.5rem;font-size:.78rem;color:#555;}
.station-info-row i{color:#1a3d5c;font-size:.7rem;margin-top:.2rem;width:12px;flex-shrink:0;}
.station-card-footer{display:flex;align-items:center;justify-content:space-between;padding-top:.35rem;border-top:1px solid #f1f5f9;}
.station-status{display:flex;align-items:center;gap:.35rem;font-size:.72rem;font-weight:600;}
.status-active{color:#166534;}
.status-inactive{color:#92400e;}
.dot{width:7px;height:7px;border-radius:50%;background:currentColor;}
.station-map-btn{background:#e8f0fb;color:#1a3d5c;border-radius:6px;padding:.28rem .7rem;font-size:.73rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.3rem;transition:all .2s;}
.station-map-btn:hover{background:#1a3d5c;color:#fff;}

/* Empty State */
.empty-state{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:3rem;text-align:center;background:#fff;border-radius:14px;}
.empty-icon{font-size:2.5rem;color:#cbd5e0;margin-bottom:.75rem;}
.empty-state p{font-size:.88rem;font-weight:600;color:#aaa;margin:.2rem 0;}
.empty-state small{font-size:.75rem;color:#bbb;}

@media(max-width:720px){.dash-sidebar{display:none;}.stations-grid{grid-template-columns:1fr;}}
</style>

{% endblock %}
"""

with open('dashboard/templates/dashboard/nearby_stations.html', 'w', encoding='utf-8') as f:
    f.write(TEMPLATE)
print('nearby_stations.html written -', len(TEMPLATE), 'bytes')
