"""Write the updated citizen_dashboard.html with notifications, accurate pending count, and fixed layout."""

CITIZEN_DASHBOARD = r"""{% extends 'base.html' %}
{% load static %}
{% block content %}

<div class="dash-wrap">

  <!-- Sidebar -->
  <aside class="dash-sidebar">
    <div class="sidebar-profile">
      <div class="sidebar-avatar"><i class="fas fa-user"></i></div>
      <div class="sidebar-name">{{ user.first_name|default:user.username }}</div>
      <div class="sidebar-role">Citizen</div>
    </div>
    <nav class="sidebar-nav">
      <a class="sidebar-link active" href="{% url 'dashboard:index' %}"><i class="fas fa-th-large"></i><span> Dashboard</span></a>
      <a class="sidebar-link" href="{% url 'dashboard:submit_report' %}"><i class="fas fa-plus-circle"></i><span> Submit Report</span></a>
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

    <!-- Notifications Banner -->
    {% if notifications %}
    <div class="notif-banner" id="notif-banner">
      <div class="notif-banner-header">
        <span class="notif-banner-title"><i class="fas fa-bell"></i> Case Updates ({{ notifications|length }} new)</span>
        <button class="notif-dismiss" onclick="dismissNotifs()" title="Mark all as read">
          <i class="fas fa-check-double"></i> Mark all read
        </button>
      </div>
      {% for notif in notifications %}
      <div class="notif-item notif-{{ notif.report.status }}">
        <i class="fas fa-shield-alt notif-icon"></i>
        <div class="notif-text">{{ notif.message }}</div>
        <div class="notif-time">{{ notif.created_at|timesince }} ago</div>
      </div>
      {% endfor %}
    </div>
    {% endif %}

    <!-- Header -->
    <div class="dash-header">
      <div>
        <h1 class="dash-title">My Dashboard</h1>
        <p class="dash-subtitle">Track your reports and stay informed</p>
      </div>
      <div class="dash-header-right">
        <a href="{% url 'dashboard:submit_report' %}" class="submit-btn"><i class="fas fa-plus"></i> New Report</a>
        <div class="dash-date"><i class="fas fa-calendar-alt"></i> <span id="live-date"></span></div>
      </div>
    </div>

    <!-- Stats -->
    <div class="stat-grid">
      <div class="stat-card stat-blue">
        <div class="stat-icon"><i class="fas fa-file-alt"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ my_reports|length }}</div>
          <div class="stat-label">Total Reports</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-file-alt"></i></div>
      </div>
      <div class="stat-card stat-amber">
        <div class="stat-icon"><i class="fas fa-clock"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ my_pending_count }}</div>
          <div class="stat-label">Pending Cases</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-clock"></i></div>
      </div>
      <div class="stat-card stat-navy">
        <div class="stat-icon"><i class="fas fa-database"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ total_crimes|floatformat:"0" }}</div>
          <div class="stat-label">City Incidents</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-database"></i></div>
      </div>
      <div class="stat-card stat-green">
        <div class="stat-icon"><i class="fas fa-shield-alt"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ total_cities }}</div>
          <div class="stat-label">Cities Monitored</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-shield-alt"></i></div>
      </div>
    </div>

    <!-- Content Grid -->
    <div class="content-grid">

      <!-- My Reports -->
      <div class="panel">
        <div class="panel-header">
          <div class="panel-title"><i class="fas fa-clipboard-list"></i> My Crime Reports</div>
          <a href="{% url 'dashboard:submit_report' %}" class="panel-action-btn"><i class="fas fa-plus"></i> New</a>
        </div>

        {% if my_reports %}
        <div class="reports-list">
          {% for report in my_reports %}
          <div class="report-card {% if report.status == 'resolved' %}report-resolved{% elif report.status == 'closed' %}report-closed{% endif %}">
            <div class="report-card-top">
              <div>
                <div class="report-ref">#{{ report.reference_number }}</div>
                <div class="report-title">{{ report.title }}</div>
              </div>
              <span class="status-pill status-{{ report.status }}">
                {% if report.status == 'pending' %}&#9203; Pending
                {% elif report.status == 'under_review' %}&#128269; Under Review
                {% elif report.status == 'investigating' %}&#128660; Investigating
                {% elif report.status == 'resolved' %}&#9989; Resolved
                {% elif report.status == 'closed' %}&#128274; Closed
                {% else %}{{ report.get_status_display }}{% endif %}
              </span>
            </div>
            <div class="report-meta">
              <span><i class="fas fa-tag"></i> {{ report.get_crime_type_display }}</span>
              <span><i class="fas fa-map-marker-alt"></i> {{ report.city }}</span>
              <span><i class="fas fa-calendar"></i> {{ report.date_of_incident }}</span>
              <span><i class="fas fa-clock"></i> {{ report.created_at|date:"M d, Y" }}</span>
            </div>
            <div class="report-desc">{{ report.description|truncatechars:110 }}</div>
            {% if report.officer_notes %}
            <div class="officer-note">
              <i class="fas fa-user-shield"></i>
              <div><strong>Officer Update:</strong> {{ report.officer_notes }}</div>
            </div>
            {% endif %}
            {% if report.assigned_officer %}
            <div class="assigned-badge">
              <i class="fas fa-badge"></i> Assigned to Officer {{ report.assigned_officer.get_full_name|default:report.assigned_officer.username }}
            </div>
            {% endif %}
          </div>
          {% endfor %}
        </div>
        {% else %}
        <div class="empty-state">
          <i class="fas fa-file-plus empty-icon"></i>
          <p>No reports yet</p>
          <small>File your first crime report</small>
          <a href="{% url 'dashboard:submit_report' %}" class="empty-btn"><i class="fas fa-plus"></i> Submit a Report</a>
        </div>
        {% endif %}
      </div>

      <!-- Right Column -->
      <div class="side-col">

        <!-- High Risk Area Alert -->
        <div class="alert-card">
          <div class="alert-icon"><i class="fas fa-map-pin"></i></div>
          <div>
            <div class="alert-label">High Risk Area</div>
            <div class="alert-city">{{ top_city|default:"Loading..." }}</div>
            <div class="alert-sub">Stay alert in this region</div>
          </div>
        </div>

        <!-- Safety Tips -->
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title"><i class="fas fa-lightbulb"></i> Safety Tips</div>
          </div>
          <div class="tips-list">
            <div class="tip-item"><span class="tip-num">1</span><span>Report suspicious activity immediately</span></div>
            <div class="tip-item"><span class="tip-num">2</span><span>Keep your reference number for tracking</span></div>
            <div class="tip-item"><span class="tip-num">3</span><span>Avoid high-crime zones after dark</span></div>
            <div class="tip-item"><span class="tip-num">4</span><span>Save 112 as emergency in your contacts</span></div>
            <div class="tip-item"><span class="tip-num">5</span><span>Check the heatmap for local risk zones</span></div>
          </div>
        </div>

        <!-- Explore -->
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title"><i class="fas fa-chart-bar"></i> Explore</div>
          </div>
          <div class="quick-links">
            <a href="{% url 'dashboard:heatmap' %}" class="quick-link">
              <span class="ql-icon" style="background:#fff0f0;color:#ef4444;">&#128293;</span>
              <div><div class="ql-name">Crime Heatmap</div><div class="ql-desc">Geographic view</div></div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
            <a href="{% url 'dashboard:prediction' %}" class="quick-link">
              <span class="ql-icon" style="background:#e8f4fd;color:#1a3d5c;">&#128200;</span>
              <div><div class="ql-name">Crime Trends</div><div class="ql-desc">Year-wise prediction</div></div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
            <a href="{% url 'dashboard:ranking' %}" class="quick-link" style="border-bottom:none;">
              <span class="ql-icon" style="background:#fefce8;color:#8b6914;">&#127942;</span>
              <div><div class="ql-name">City Ranking</div><div class="ql-desc">Risk by city</div></div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
          </div>
        </div>

      </div>
    </div>
  </div>
</div>

<style>
/* ── Layout: full page flex, no fixed height ── */
.dash-wrap{display:flex;min-height:calc(100vh - 106px);}
.dash-sidebar{width:220px;background:linear-gradient(180deg,#0d1f2d,#1a3d5c);flex-shrink:0;display:flex;flex-direction:column;position:sticky;top:0;height:calc(100vh - 106px);overflow-y:auto;}
.dash-main{flex:1;padding:1.1rem 1.3rem;background:#f0f4f8;display:flex;flex-direction:column;gap:.9rem;min-width:0;}

/* ── Sidebar ── */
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

/* ── Notification Banner ── */
.notif-banner{background:#fff;border:1.5px solid #fbbf24;border-radius:12px;overflow:hidden;box-shadow:0 2px 12px rgba(251,191,36,.2);}
.notif-banner-header{display:flex;align-items:center;justify-content:space-between;padding:.65rem 1rem;background:linear-gradient(90deg,#92400e,#d97706);color:#fff;}
.notif-banner-title{font-size:.82rem;font-weight:700;display:flex;align-items:center;gap:.4rem;}
.notif-dismiss{background:rgba(255,255,255,.2);border:1px solid rgba(255,255,255,.4);color:#fff;border-radius:6px;padding:.25rem .65rem;font-size:.73rem;cursor:pointer;display:flex;align-items:center;gap:.3rem;}
.notif-dismiss:hover{background:rgba(255,255,255,.35);}
.notif-item{display:flex;align-items:flex-start;gap:.65rem;padding:.6rem 1rem;border-bottom:1px solid #fef3c7;}
.notif-item:last-child{border-bottom:none;}
.notif-icon{font-size:.9rem;color:#d97706;margin-top:.1rem;flex-shrink:0;}
.notif-text{font-size:.8rem;color:#374151;flex:1;line-height:1.4;}
.notif-time{font-size:.68rem;color:#9ca3af;white-space:nowrap;margin-top:.05rem;}
.notif-resolved .notif-icon{color:#22c55e;}
.notif-closed .notif-icon{color:#6b7280;}
.notif-investigating .notif-icon{color:#f97316;}
.notif-under_review .notif-icon{color:#3b82f6;}

/* ── Header ── */
.dash-header{display:flex;align-items:center;justify-content:space-between;}
.dash-title{font-size:1.3rem;font-weight:800;color:#0d1f2d;margin:0;}
.dash-subtitle{font-size:.76rem;color:#888;margin:.1rem 0 0;}
.dash-header-right{display:flex;align-items:center;gap:.65rem;}
.submit-btn{background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:#fff;border-radius:8px;padding:.42rem .9rem;font-size:.79rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.35rem;white-space:nowrap;}
.submit-btn:hover{opacity:.9;color:#fff;}
.dash-date{background:#fff;border:1px solid #e2e8f0;border-radius:8px;padding:.32rem .75rem;font-size:.76rem;color:#666;display:flex;align-items:center;gap:.35rem;white-space:nowrap;}

/* ── Stat Cards ── */
.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:.8rem;}
.stat-card{border-radius:13px;padding:1rem 1.1rem;display:flex;align-items:center;gap:.8rem;position:relative;overflow:hidden;box-shadow:0 3px 12px rgba(0,0,0,.1);}
.stat-blue{background:linear-gradient(135deg,#1a3d5c,#2d6a9f);color:#fff;}
.stat-amber{background:linear-gradient(135deg,#d97706,#f59e0b);color:#fff;}
.stat-navy{background:linear-gradient(135deg,#0f172a,#1e3a5f);color:#fff;}
.stat-green{background:linear-gradient(135deg,#166534,#22c55e);color:#fff;}
.stat-icon{width:42px;height:42px;border-radius:9px;background:rgba(255,255,255,.2);display:flex;align-items:center;justify-content:center;font-size:1.15rem;flex-shrink:0;}
.stat-num{font-size:1.45rem;font-weight:800;line-height:1;}
.stat-label{font-size:.65rem;opacity:.85;margin-top:.2rem;font-weight:600;letter-spacing:.4px;text-transform:uppercase;}
.stat-bg-icon{position:absolute;right:-8px;bottom:-8px;font-size:3.5rem;opacity:.08;}

/* ── Content Grid ── */
.content-grid{display:grid;grid-template-columns:1fr 256px;gap:.85rem;}

/* ── Panel ── */
.panel{background:#fff;border-radius:13px;box-shadow:0 2px 10px rgba(0,0,0,.06);overflow:hidden;}
.panel-header{display:flex;align-items:center;justify-content:space-between;padding:.8rem 1rem;border-bottom:1px solid #f1f5f9;}
.panel-title{display:flex;align-items:center;gap:.45rem;font-size:.82rem;font-weight:700;color:#0d1f2d;}
.panel-title i{color:#1a3d5c;}
.panel-action-btn{background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:#fff;border:none;border-radius:6px;padding:.28rem .65rem;font-size:.73rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.3rem;}
.panel-action-btn:hover{opacity:.9;color:#fff;}

/* ── Reports ── */
.reports-list{padding:.55rem;display:flex;flex-direction:column;gap:.55rem;}
.report-card{border:1.5px solid #e8edf5;border-radius:10px;padding:.8rem;transition:all .2s;}
.report-card:hover{border-color:#4a7ba7;box-shadow:0 2px 8px rgba(74,123,167,.15);}
.report-resolved{border-color:#bbf7d0;background:#f0fdf4;}
.report-closed{border-color:#e2e8f0;background:#f8fafc;}
.report-card-top{display:flex;align-items:flex-start;justify-content:space-between;gap:.5rem;margin-bottom:.35rem;}
.report-ref{font-size:.68rem;font-weight:700;color:#1a3d5c;font-family:monospace;}
.report-title{font-size:.86rem;font-weight:700;color:#0d1f2d;}
.status-pill{font-size:.67rem;font-weight:700;padding:.18rem .6rem;border-radius:20px;white-space:nowrap;flex-shrink:0;}
.status-pending{background:#fef9e7;color:#8b6914;}
.status-under_review{background:#e8f0fb;color:#1a3d5c;}
.status-investigating{background:#fdf4e7;color:#c05621;}
.status-resolved{background:#f0fdf4;color:#166534;}
.status-closed{background:#f1f5f9;color:#475569;}
.report-meta{display:flex;flex-wrap:wrap;gap:.45rem;margin:.25rem 0;}
.report-meta span{font-size:.68rem;color:#888;display:flex;align-items:center;gap:.2rem;}
.report-meta i{color:#1a3d5c;font-size:.62rem;}
.report-desc{font-size:.77rem;color:#666;line-height:1.5;margin:.2rem 0 .5rem;}
.officer-note{background:linear-gradient(90deg,#fffbeb,#fef3c7);border-left:3px solid #d97706;border-radius:0 6px 6px 0;padding:.45rem .65rem;font-size:.75rem;color:#78350f;display:flex;align-items:flex-start;gap:.4rem;margin-top:.35rem;}
.assigned-badge{font-size:.7rem;color:#4a7ba7;margin-top:.3rem;display:flex;align-items:center;gap:.35rem;}

/* ── Empty State ── */
.empty-state{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:2.5rem 1rem;text-align:center;}
.empty-icon{font-size:2.2rem;color:#cbd5e0;margin-bottom:.65rem;}
.empty-state p{font-size:.86rem;font-weight:600;color:#aaa;margin:.2rem 0;}
.empty-state small{font-size:.73rem;color:#bbb;}
.empty-btn{margin-top:.85rem;background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:#fff;border-radius:8px;padding:.42rem 1rem;font-size:.79rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.35rem;}
.empty-btn:hover{opacity:.9;color:#fff;}

/* ── Side Column ── */
.side-col{display:flex;flex-direction:column;gap:.85rem;}
.alert-card{background:linear-gradient(135deg,#7c3aed,#a855f7);border-radius:13px;padding:.95rem 1.1rem;display:flex;align-items:center;gap:.8rem;color:#fff;box-shadow:0 3px 14px rgba(124,58,237,.3);}
.alert-icon{width:40px;height:40px;border-radius:9px;background:rgba(255,255,255,.2);display:flex;align-items:center;justify-content:center;font-size:1.1rem;flex-shrink:0;}
.alert-label{font-size:.67rem;opacity:.8;text-transform:uppercase;letter-spacing:.4px;font-weight:600;}
.alert-city{font-size:1rem;font-weight:800;margin:.1rem 0;}
.alert-sub{font-size:.68rem;opacity:.75;}
.tips-list{padding:.55rem .95rem;}
.tip-item{display:flex;align-items:flex-start;gap:.6rem;padding:.4rem 0;border-bottom:1px solid #f8fafc;font-size:.77rem;color:#555;}
.tip-item:last-child{border-bottom:none;}
.tip-num{width:20px;height:20px;border-radius:50%;background:#e8f0fb;color:#1a3d5c;font-size:.62rem;font-weight:800;display:flex;align-items:center;justify-content:center;flex-shrink:0;}
.quick-links{padding:.35rem 0;}
.quick-link{display:flex;align-items:center;gap:.65rem;padding:.65rem .95rem;border-bottom:1px solid #f1f5f9;text-decoration:none;color:#0d1f2d;transition:background .18s;}
.quick-link:hover{background:#f8fafc;}
.ql-icon{width:34px;height:34px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:1rem;flex-shrink:0;}
.ql-name{font-size:.8rem;font-weight:700;}
.ql-desc{font-size:.68rem;color:#999;margin-top:.03rem;}
.ql-arrow{color:#ccc;font-size:.68rem;margin-left:auto;}

/* ── Responsive ── */
@media(max-width:1000px){
  .stat-grid{grid-template-columns:repeat(2,1fr);}
  .content-grid{grid-template-columns:1fr;}
  .side-col{display:grid;grid-template-columns:repeat(2,1fr);}
}
@media(max-width:720px){
  .dash-sidebar{display:none;}
  .side-col{display:flex;flex-direction:column;}
  .stat-grid{grid-template-columns:1fr 1fr;}
}
</style>

<script>
(function(){
  var el=document.getElementById('live-date');
  if(el){var n=new Date();el.textContent=n.toLocaleDateString('en-IN',{weekday:'short',day:'numeric',month:'short',year:'numeric'});}
})();

function dismissNotifs(){
  var url='{% url "dashboard:mark_notifications_read" %}';
  fetch(url,{method:'POST',headers:{'X-CSRFToken':getCsrf()}})
    .then(function(){
      var banner=document.getElementById('notif-banner');
      if(banner){banner.style.transition='opacity .4s';banner.style.opacity='0';setTimeout(function(){banner.remove();},400);}
    });
}
function getCsrf(){var m=document.cookie.match(/csrftoken=([^;]+)/);return m?m[1]:'';}
</script>

{% endblock %}
"""

with open('dashboard/templates/dashboard/citizen_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(CITIZEN_DASHBOARD)
print('citizen_dashboard.html written -', len(CITIZEN_DASHBOARD), 'bytes')
