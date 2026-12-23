"""Write a completely redesigned police_dashboard.html."""

POLICE_DASHBOARD = r"""{% extends 'base.html' %}
{% load static %}
{% block content %}

<div class="dash-layout">

  <!-- Sidebar -->
  <aside class="dash-sidebar">
    <div class="sidebar-profile">
      <div class="sidebar-avatar"><i class="fas fa-user-shield"></i></div>
      <div class="sidebar-name">{{ user.first_name|default:user.username }}</div>
      <div class="sidebar-role">Police Officer</div>
    </div>

    <nav class="sidebar-nav">
      <a class="sidebar-link active" href="{% url 'dashboard:index' %}">
        <i class="fas fa-th-large"></i> Dashboard
      </a>
      <a class="sidebar-link" href="{% url 'dashboard:heatmap' %}">
        <i class="fas fa-map-marked-alt"></i> Crime Heatmap
      </a>
      <a class="sidebar-link" href="{% url 'dashboard:prediction' %}">
        <i class="fas fa-chart-line"></i> Prediction
      </a>
      <a class="sidebar-link" href="{% url 'dashboard:patrol' %}">
        <i class="fas fa-route"></i> Patrol Routes
      </a>
      <a class="sidebar-link" href="{% url 'dashboard:ranking' %}">
        <i class="fas fa-trophy"></i> Risk Ranking
      </a>
    </nav>

    <div class="sidebar-emergency">
      <div class="sidebar-emergency-title"><i class="fas fa-phone"></i> Emergency</div>
      <div class="sidebar-emergency-num">Police: <strong>100</strong></div>
      <div class="sidebar-emergency-num">National: <strong>112</strong></div>
    </div>
  </aside>

  <!-- Main Content -->
  <div class="dash-main">

    <!-- Header -->
    <div class="dash-header">
      <div class="dash-header-left">
        <h1 class="dash-title">Intelligence Dashboard</h1>
        <p class="dash-subtitle">Crime reports, analytics & status management</p>
      </div>
      <div class="dash-header-right">
        {% if pending_count > 0 %}
        <div class="dash-badge-alert">
          <i class="fas fa-bell"></i> {{ pending_count }} Pending
        </div>
        {% endif %}
        <div class="dash-date">
          <i class="fas fa-calendar-alt"></i>
          <span id="live-date"></span>
        </div>
      </div>
    </div>

    <!-- Stat Cards -->
    <div class="stat-grid">
      <div class="stat-card stat-blue">
        <div class="stat-icon"><i class="fas fa-file-alt"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ reports|length }}</div>
          <div class="stat-label">Total Reports</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-file-alt"></i></div>
      </div>
      <div class="stat-card stat-amber">
        <div class="stat-icon"><i class="fas fa-clock"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ pending_count }}</div>
          <div class="stat-label">Pending Review</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-clock"></i></div>
      </div>
      <div class="stat-card stat-navy">
        <div class="stat-icon"><i class="fas fa-database"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ total_crimes|floatformat:"0" }}</div>
          <div class="stat-label">DB Incidents</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-database"></i></div>
      </div>
      <div class="stat-card stat-gold">
        <div class="stat-icon"><i class="fas fa-map-pin"></i></div>
        <div class="stat-info">
          <div class="stat-num">{{ top_city|default:"—" }}</div>
          <div class="stat-label">High Risk Area</div>
        </div>
        <div class="stat-bg-icon"><i class="fas fa-map-pin"></i></div>
      </div>
    </div>

    <!-- Content Grid -->
    <div class="content-grid">

      <!-- Reports Panel -->
      <div class="panel reports-panel">
        <div class="panel-header">
          <div class="panel-title">
            <i class="fas fa-clipboard-list"></i>
            Citizen Crime Reports
          </div>
          <span class="panel-badge">{{ reports|length }}</span>
        </div>

        {% if reports %}
        <div class="reports-list">
          {% for report in reports %}
          <div class="report-card">
            <div class="report-card-top">
              <div class="report-left">
                <span class="report-ref">#{{ report.reference_number }}</span>
                <span class="report-title">{{ report.title }}</span>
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
              <span><i class="fas fa-user"></i> {{ report.reporter.get_full_name|default:report.reporter.username }}</span>
              <span><i class="fas fa-tag"></i> {{ report.get_crime_type_display }}</span>
              <span><i class="fas fa-map-marker-alt"></i> {{ report.city }}</span>
              <span><i class="fas fa-calendar"></i> {{ report.date_of_incident }}</span>
            </div>

            <div class="report-desc">{{ report.description|truncatechars:100 }}</div>

            <form method="post" action="{% url 'dashboard:update_report' report.id %}" class="update-form">
              {% csrf_token %}
              <select name="status" class="update-select">
                <option value="pending" {% if report.status == 'pending' %}selected{% endif %}>&#9203; Pending</option>
                <option value="under_review" {% if report.status == 'under_review' %}selected{% endif %}>&#128269; Under Review</option>
                <option value="investigating" {% if report.status == 'investigating' %}selected{% endif %}>&#128660; Investigating</option>
                <option value="resolved" {% if report.status == 'resolved' %}selected{% endif %}>&#9989; Resolved</option>
                <option value="closed" {% if report.status == 'closed' %}selected{% endif %}>&#128274; Closed</option>
              </select>
              <input type="text" name="officer_notes" placeholder="Officer notes..." class="update-notes" value="{{ report.officer_notes|default:'' }}">
              <button type="submit" class="update-btn"><i class="fas fa-save"></i> Update</button>
            </form>
          </div>
          {% endfor %}
        </div>
        {% else %}
        <div class="empty-state">
          <i class="fas fa-inbox empty-icon"></i>
          <p>No citizen reports yet</p>
          <small>Submitted reports will appear here</small>
        </div>
        {% endif %}
      </div>

      <!-- Right Side -->
      <div class="side-panels">

        <!-- Quick Analytics -->
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title"><i class="fas fa-chart-bar"></i> Analytics</div>
          </div>
          <div class="quick-links">
            <a href="{% url 'dashboard:heatmap' %}" class="quick-link">
              <span class="ql-icon" style="background:#fff0f0;color:#ef4444;">&#128293;</span>
              <div>
                <div class="ql-name">Crime Heatmap</div>
                <div class="ql-desc">Geographic distribution</div>
              </div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
            <a href="{% url 'dashboard:prediction' %}" class="quick-link">
              <span class="ql-icon" style="background:#e8f4fd;color:#1a3d5c;">&#128200;</span>
              <div>
                <div class="ql-name">Prediction Graph</div>
                <div class="ql-desc">Year-wise trends</div>
              </div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
            <a href="{% url 'dashboard:patrol' %}" class="quick-link">
              <span class="ql-icon" style="background:#f0fdf4;color:#166534;">&#128660;</span>
              <div>
                <div class="ql-name">Patrol Routes</div>
                <div class="ql-desc">AI route optimizer</div>
              </div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
            <a href="{% url 'dashboard:ranking' %}" class="quick-link" style="border-bottom:none;">
              <span class="ql-icon" style="background:#fefce8;color:#8b6914;">&#127942;</span>
              <div>
                <div class="ql-name">Risk Ranking</div>
                <div class="ql-desc">City crime ranking</div>
              </div>
              <i class="fas fa-chevron-right ql-arrow"></i>
            </a>
          </div>
        </div>

        <!-- System Status -->
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title"><i class="fas fa-server"></i> System Status</div>
          </div>
          <div class="sys-list">
            <div class="sys-item">
              <span class="sys-dot dot-green"></span>
              <span>All Systems Online</span>
            </div>
            <div class="sys-item">
              <span class="sys-dot dot-blue"></span>
              <span>Dataset: {{ total_crimes }} records</span>
            </div>
            <div class="sys-item">
              <span class="sys-dot dot-gold"></span>
              <span>Cities: {{ total_cities }} monitored</span>
            </div>
            <div class="sys-item">
              <span class="sys-dot dot-green"></span>
              <span>CrimeBot AI: Online</span>
            </div>
          </div>
        </div>

      </div>
    </div>

  </div>
</div>

<style>
/* ── Layout ─────────────────────────────── */
.dash-layout{display:flex;height:calc(100vh - 105px);overflow:hidden;gap:0;}
.dash-sidebar{width:220px;background:linear-gradient(180deg,#0d1f2d 0%,#1a3d5c 100%);flex-shrink:0;display:flex;flex-direction:column;overflow-y:auto;border-right:3px solid #d4af37;}
.dash-main{flex:1;overflow-y:auto;padding:1.2rem 1.4rem;background:#f0f4f8;display:flex;flex-direction:column;gap:1rem;}

/* ── Sidebar ────────────────────────────── */
.sidebar-profile{padding:1.4rem 1rem 1rem;text-align:center;border-bottom:1px solid rgba(255,255,255,.1);}
.sidebar-avatar{width:54px;height:54px;border-radius:50%;background:rgba(212,175,55,.15);border:2.5px solid #d4af37;display:flex;align-items:center;justify-content:center;font-size:1.4rem;color:#d4af37;margin:0 auto .6rem;}
.sidebar-name{color:white;font-weight:700;font-size:.9rem;}
.sidebar-role{color:rgba(212,175,55,.85);font-size:.72rem;margin-top:.15rem;}
.sidebar-nav{padding:.75rem .6rem;flex:1;}
.sidebar-link{display:flex;align-items:center;gap:.65rem;padding:.65rem .85rem;border-radius:8px;color:rgba(255,255,255,.7);font-size:.82rem;font-weight:500;text-decoration:none;transition:all .2s;margin-bottom:.25rem;}
.sidebar-link:hover,.sidebar-link.active{background:rgba(212,175,55,.15);color:#d4af37;}
.sidebar-link i{width:16px;text-align:center;font-size:.85rem;}
.sidebar-emergency{padding:.85rem 1rem;border-top:1px solid rgba(255,255,255,.1);font-size:.75rem;}
.sidebar-emergency-title{color:rgba(212,175,55,.9);font-weight:700;margin-bottom:.4rem;}
.sidebar-emergency-num{color:rgba(255,255,255,.65);margin-bottom:.2rem;}

/* ── Header ─────────────────────────────── */
.dash-header{display:flex;align-items:center;justify-content:space-between;flex-shrink:0;}
.dash-title{font-size:1.35rem;font-weight:800;color:#0d1f2d;margin:0;}
.dash-subtitle{font-size:.78rem;color:#888;margin:.15rem 0 0;}
.dash-header-right{display:flex;align-items:center;gap:.75rem;}
.dash-badge-alert{background:#ef4444;color:white;padding:.35rem .9rem;border-radius:20px;font-size:.78rem;font-weight:700;display:flex;align-items:center;gap:.4rem;animation:pulse 2s infinite;}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.7}}
.dash-date{background:white;border:1px solid #e2e8f0;border-radius:8px;padding:.35rem .8rem;font-size:.78rem;color:#666;display:flex;align-items:center;gap:.4rem;}

/* ── Stat Cards ─────────────────────────── */
.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:.85rem;flex-shrink:0;}
.stat-card{border-radius:14px;padding:1.1rem 1.2rem;display:flex;align-items:center;gap:.9rem;position:relative;overflow:hidden;box-shadow:0 3px 14px rgba(0,0,0,.1);}
.stat-blue{background:linear-gradient(135deg,#1a3d5c 0%,#2d6a9f 100%);color:white;}
.stat-amber{background:linear-gradient(135deg,#d97706 0%,#f59e0b 100%);color:white;}
.stat-navy{background:linear-gradient(135deg,#0f172a 0%,#1e3a5f 100%);color:white;}
.stat-gold{background:linear-gradient(135deg,#92400e 0%,#d4af37 100%);color:white;}
.stat-icon{width:44px;height:44px;border-radius:10px;background:rgba(255,255,255,.2);display:flex;align-items:center;justify-content:center;font-size:1.2rem;flex-shrink:0;}
.stat-num{font-size:1.5rem;font-weight:800;line-height:1;max-width:120px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.stat-label{font-size:.68rem;opacity:.85;margin-top:.25rem;font-weight:600;letter-spacing:.4px;text-transform:uppercase;}
.stat-bg-icon{position:absolute;right:-10px;bottom:-10px;font-size:4rem;opacity:.08;}

/* ── Content Grid ───────────────────────── */
.content-grid{display:grid;grid-template-columns:1fr 260px;gap:.85rem;flex:1;min-height:0;}

/* ── Panels ─────────────────────────────── */
.panel{background:white;border-radius:14px;box-shadow:0 2px 10px rgba(0,0,0,.06);overflow:hidden;display:flex;flex-direction:column;}
.panel-header{display:flex;align-items:center;justify-content:space-between;padding:.85rem 1.1rem;border-bottom:1px solid #f1f5f9;flex-shrink:0;}
.panel-title{display:flex;align-items:center;gap:.5rem;font-size:.83rem;font-weight:700;color:#0d1f2d;}
.panel-title i{color:#1a3d5c;}
.panel-badge{background:#fdf8e1;color:#8b6914;border-radius:20px;padding:.1rem .65rem;font-size:.72rem;font-weight:700;}

/* ── Reports Panel ──────────────────────── */
.reports-panel{grid-row:span 2;}
.reports-list{overflow-y:auto;flex:1;padding:.6rem;display:flex;flex-direction:column;gap:.6rem;}
.report-card{border:1.5px solid #e8edf5;border-radius:10px;padding:.85rem;transition:border-color .2s;}
.report-card:hover{border-color:#d4af37;}
.report-card-top{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:.4rem;gap:.5rem;}
.report-left{display:flex;flex-direction:column;gap:.1rem;}
.report-ref{font-size:.7rem;font-weight:700;color:#1a3d5c;font-family:monospace;}
.report-title{font-size:.88rem;font-weight:700;color:#0d1f2d;}
.status-pill{font-size:.68rem;font-weight:700;padding:.2rem .65rem;border-radius:20px;white-space:nowrap;flex-shrink:0;}
.status-pending{background:#fef9e7;color:#8b6914;}
.status-under_review{background:#e8f0fb;color:#1a3d5c;}
.status-investigating{background:#fdf4e7;color:#c05621;}
.status-resolved{background:#f0fdf4;color:#166534;}
.status-closed{background:#f1f5f9;color:#475569;}
.report-meta{display:flex;flex-wrap:wrap;gap:.5rem;margin:.3rem 0;}
.report-meta span{font-size:.7rem;color:#888;display:flex;align-items:center;gap:.25rem;}
.report-meta i{color:#1a3d5c;font-size:.65rem;}
.report-desc{font-size:.78rem;color:#666;margin:.3rem 0 .65rem;line-height:1.5;}
.update-form{display:flex;gap:.45rem;flex-wrap:wrap;align-items:center;}
.update-select{border:1.5px solid #e2e8f0;border-radius:6px;padding:.3rem .55rem;font-size:.77rem;color:#0d1f2d;background:white;cursor:pointer;}
.update-select:focus{border-color:#d4af37;outline:none;}
.update-notes{flex:1;min-width:120px;border:1.5px solid #e2e8f0;border-radius:6px;padding:.3rem .55rem;font-size:.77rem;font-family:inherit;}
.update-notes:focus{border-color:#d4af37;outline:none;}
.update-btn{background:linear-gradient(90deg,#8b6914,#d4af37);color:white;border:none;border-radius:6px;padding:.3rem .75rem;font-size:.77rem;font-weight:700;cursor:pointer;display:flex;align-items:center;gap:.3rem;white-space:nowrap;}
.update-btn:hover{opacity:.9;}

/* ── Side Panels ────────────────────────── */
.side-panels{display:flex;flex-direction:column;gap:.85rem;overflow-y:auto;}

/* ── Quick Links ────────────────────────── */
.quick-links{padding:.4rem 0;}
.quick-link{display:flex;align-items:center;gap:.7rem;padding:.7rem 1.1rem;border-bottom:1px solid #f1f5f9;text-decoration:none;color:#0d1f2d;transition:background .2s;}
.quick-link:hover{background:#f8fafc;}
.ql-icon{width:36px;height:36px;border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:1.1rem;flex-shrink:0;}
.ql-name{font-size:.82rem;font-weight:700;}
.ql-desc{font-size:.7rem;color:#999;margin-top:.05rem;}
.ql-arrow{color:#ccc;font-size:.7rem;margin-left:auto;}

/* ── System Status ──────────────────────── */
.sys-list{padding:.75rem 1.1rem;}
.sys-item{display:flex;align-items:center;gap:.6rem;font-size:.8rem;color:#555;padding:.35rem 0;border-bottom:1px solid #f8fafc;}
.sys-item:last-child{border-bottom:none;}
.sys-dot{width:9px;height:9px;border-radius:50%;flex-shrink:0;}
.dot-green{background:#22c55e;box-shadow:0 0 5px #22c55e;}
.dot-blue{background:#3b82f6;}
.dot-gold{background:#d4af37;}

/* ── Empty State ────────────────────────── */
.empty-state{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:2.5rem;color:#bbb;text-align:center;flex:1;}
.empty-icon{font-size:2.5rem;margin-bottom:.75rem;opacity:.5;}
.empty-state p{margin:.25rem 0;font-size:.88rem;font-weight:600;color:#aaa;}
.empty-state small{font-size:.75rem;}

/* ── Responsive ─────────────────────────── */
@media(max-width:960px){
  .dash-sidebar{width:54px;}
  .sidebar-name,.sidebar-role,.sidebar-emergency,.sidebar-link span{display:none;}
  .stat-grid{grid-template-columns:repeat(2,1fr);}
  .content-grid{grid-template-columns:1fr;}
  .side-panels{display:grid;grid-template-columns:1fr 1fr;gap:.85rem;}
}
@media(max-width:600px){
  .stat-grid{grid-template-columns:1fr 1fr;}
  .side-panels{grid-template-columns:1fr;}
  .dash-sidebar{display:none;}
}
</style>

<script>
  (function() {
    var dateEl = document.getElementById('live-date');
    if (dateEl) {
      var now = new Date();
      dateEl.textContent = now.toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });
    }
  })();
</script>

{% endblock %}
"""

with open('dashboard/templates/dashboard/police_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(POLICE_DASHBOARD)
print('police_dashboard.html written -', len(POLICE_DASHBOARD), 'bytes')
