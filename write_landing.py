"""Write the redesigned landing.html — real-website look and feel."""

HTML = r"""{% load static %}
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Smart Crime System — National Crime Intelligence Portal</title>
  <meta name="description" content="India's premier AI-powered crime intelligence & analytics platform for citizens and law enforcement.">
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
  <style>
  *{margin:0;padding:0;box-sizing:border-box;}
  body{font-family:'Inter',sans-serif;background:#0d1f2d;color:#fff;overflow-x:hidden;}

  /* ── GOV BANNER ── */
  .gov-banner{background:#0a1828;border-bottom:1px solid rgba(212,175,55,.25);padding:.4rem 2rem;display:flex;align-items:center;gap:.75rem;font-size:.72rem;color:rgba(255,255,255,.65);position:sticky;top:0;z-index:1000;}
  .gov-banner img{height:28px;filter:brightness(0) invert(1);opacity:.8;}
  .gov-title{font-weight:700;color:rgba(255,255,255,.9);letter-spacing:.3px;}
  .gov-secure{margin-left:auto;background:rgba(212,175,55,.15);border:1px solid rgba(212,175,55,.35);color:#d4af37;border-radius:20px;padding:.2rem .75rem;font-size:.7rem;font-weight:700;display:flex;align-items:center;gap:.35rem;}

  /* ── NAVBAR ── */
  .site-nav{background:rgba(13,31,45,.95);backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.07);position:sticky;top:37px;z-index:999;padding:.85rem 2rem;display:flex;align-items:center;justify-content:space-between;}
  .nav-brand{display:flex;align-items:center;gap:.6rem;text-decoration:none;}
  .nav-brand-icon{width:36px;height:36px;background:linear-gradient(135deg,#d4af37,#8b6914);border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:.9rem;}
  .nav-brand-text{font-size:1.05rem;font-weight:800;color:#fff;}
  .nav-brand-text span{color:#d4af37;}
  .nav-links{display:flex;align-items:center;gap:.25rem;}
  .nav-link-item{color:rgba(255,255,255,.7);text-decoration:none;padding:.45rem .9rem;border-radius:8px;font-size:.83rem;font-weight:500;transition:all .2s;}
  .nav-link-item:hover{color:#fff;background:rgba(255,255,255,.08);}
  .nav-cta-row{display:flex;align-items:center;gap:.55rem;}
  .nav-btn{border-radius:8px;padding:.42rem 1rem;font-size:.8rem;font-weight:700;text-decoration:none;transition:all .22s;}
  .nav-btn-outline{border:1.5px solid rgba(212,175,55,.5);color:#d4af37;background:transparent;}
  .nav-btn-outline:hover{border-color:#d4af37;background:rgba(212,175,55,.1);color:#d4af37;}
  .nav-btn-solid{background:linear-gradient(135deg,#d4af37,#b8960a);color:#0d1f2d;}
  .nav-btn-solid:hover{transform:translateY(-1px);box-shadow:0 4px 16px rgba(212,175,55,.35);color:#0d1f2d;}

  /* ── HERO ── */
  .hero{min-height:calc(100vh - 81px);display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:3rem;padding:4rem 5rem;position:relative;overflow:hidden;}
  .hero::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse 70% 60% at 20% 50%,rgba(74,123,167,.18) 0%,transparent 65%),radial-gradient(ellipse 50% 50% at 80% 20%,rgba(212,175,55,.08) 0%,transparent 60%);pointer-events:none;}
  .hero-dots{position:absolute;right:0;top:0;width:45%;height:100%;background-image:radial-gradient(rgba(255,255,255,.06) 1px,transparent 1px);background-size:26px 26px;pointer-events:none;}

  .hero-eyebrow{display:inline-flex;align-items:center;gap:.5rem;background:rgba(212,175,55,.12);border:1px solid rgba(212,175,55,.25);border-radius:20px;padding:.3rem .9rem;font-size:.72rem;font-weight:700;color:#d4af37;margin-bottom:1.3rem;letter-spacing:.5px;text-transform:uppercase;}
  .hero-title{font-size:3.2rem;font-weight:900;line-height:1.1;margin-bottom:1.2rem;}
  .hero-title .accent{color:#d4af37;}
  .hero-title .line2{color:rgba(255,255,255,.7);font-weight:400;font-size:2rem;}
  .hero-desc{font-size:1rem;color:rgba(255,255,255,.6);line-height:1.7;max-width:480px;margin-bottom:2rem;}
  .hero-cta-row{display:flex;gap:.85rem;align-items:center;flex-wrap:wrap;}
  .hero-btn-primary{background:linear-gradient(135deg,#d4af37,#8b6914);color:#0d1f2d;border-radius:10px;padding:.8rem 1.8rem;font-size:.95rem;font-weight:800;text-decoration:none;display:flex;align-items:center;gap:.55rem;transition:all .25s;box-shadow:0 8px 24px rgba(212,175,55,.25);}
  .hero-btn-primary:hover{transform:translateY(-2px);box-shadow:0 12px 30px rgba(212,175,55,.4);color:#0d1f2d;}
  .hero-btn-secondary{border:2px solid rgba(255,255,255,.2);color:rgba(255,255,255,.85);border-radius:10px;padding:.78rem 1.6rem;font-size:.95rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:.55rem;transition:all .25s;background:rgba(255,255,255,.04);}
  .hero-btn-secondary:hover{border-color:rgba(255,255,255,.5);color:#fff;background:rgba(255,255,255,.09);}
  .hero-trust{display:flex;align-items:center;gap:.9rem;margin-top:1.5rem;flex-wrap:wrap;}
  .hero-trust-item{display:flex;align-items:center;gap:.35rem;font-size:.77rem;color:rgba(255,255,255,.5);}
  .hero-trust-item i{color:#22c55e;font-size:.7rem;}

  /* Access cards on right */
  .hero-right{display:flex;flex-direction:column;gap:1rem;}
  .access-card{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:1.4rem;transition:all .25s;backdrop-filter:blur(6px);}
  .access-card:hover{border-color:rgba(212,175,55,.4);background:rgba(212,175,55,.05);transform:translateX(4px);}
  .access-card.police-card:hover{border-color:rgba(212,175,55,.6);background:rgba(212,175,55,.06);}
  .access-card-header{display:flex;align-items:center;gap:.85rem;margin-bottom:1rem;}
  .access-avatar{width:48px;height:48px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.2rem;}
  .citizen-avatar{background:rgba(74,123,167,.2);color:#7cb8e8;}
  .police-avatar{background:rgba(212,175,55,.15);color:#d4af37;}
  .access-title{font-size:1rem;font-weight:800;color:#fff;}
  .access-desc{font-size:.77rem;color:rgba(255,255,255,.55);margin:.1rem 0 0;}
  .access-benefits{list-style:none;margin-bottom:1rem;}
  .access-benefits li{font-size:.78rem;color:rgba(255,255,255,.6);padding:.18rem 0;display:flex;align-items:center;gap:.5rem;}
  .access-benefits li::before{content:'✓';color:#22c55e;font-weight:800;font-size:.7rem;}
  .access-btn-row{display:flex;gap:.55rem;}
  .access-login-btn{flex:1;text-align:center;border-radius:8px;padding:.5rem .8rem;font-size:.8rem;font-weight:700;text-decoration:none;transition:all .22s;}
  .citizen-login{background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:#fff;}
  .citizen-login:hover{opacity:.9;color:#fff;}
  .citizen-reg{border:1.5px solid #4a7ba7;color:#7cb8e8;background:transparent;}
  .citizen-reg:hover{background:rgba(74,123,167,.15);color:#7cb8e8;}
  .police-login-btn{background:linear-gradient(135deg,#8b6914,#d4af37);color:#0d1f2d;}
  .police-login-btn:hover{opacity:.9;color:#0d1f2d;}
  .police-reg-btn{border:1.5px solid #d4af37;color:#d4af37;background:transparent;}
  .police-reg-btn:hover{background:rgba(212,175,55,.12);color:#d4af37;}
  .access-auth-note{font-size:.68rem;color:rgba(255,255,255,.3);text-align:center;margin-top:.65rem;display:flex;align-items:center;justify-content:center;gap:.35rem;}

  /* ── STATS BAR ── */
  .stats-bar{background:linear-gradient(90deg,#0a1828,#0f2538,#0a1828);border-top:1px solid rgba(212,175,55,.2);border-bottom:1px solid rgba(212,175,55,.2);padding:1.5rem 5rem;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;}
  .stat-item{text-align:center;padding:1rem;}
  .stat-num{font-size:2rem;font-weight:900;color:#d4af37;line-height:1;}
  .stat-lbl{font-size:.72rem;color:rgba(255,255,255,.5);margin-top:.35rem;text-transform:uppercase;letter-spacing:.6px;font-weight:600;}
  .stat-divider{border-left:1px solid rgba(255,255,255,.08);}

  /* ── FEATURES ── */
  .features-section{padding:5rem 5rem;background:linear-gradient(180deg,#0d1f2d 0%,#0a1624 100%);}
  .section-head{text-align:center;margin-bottom:3rem;}
  .section-tag{display:inline-flex;align-items:center;gap:.4rem;background:rgba(74,123,167,.12);border:1px solid rgba(74,123,167,.3);border-radius:20px;padding:.25rem .85rem;font-size:.72rem;font-weight:700;color:#7cb8e8;margin-bottom:.85rem;text-transform:uppercase;letter-spacing:.5px;}
  .section-title{font-size:2rem;font-weight:800;color:#fff;margin-bottom:.65rem;}
  .section-sub{font-size:.9rem;color:rgba(255,255,255,.5);max-width:520px;margin:0 auto;}
  .features-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem;}
  .feat-card{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08);border-radius:16px;padding:1.6rem;transition:all .25s;}
  .feat-card:hover{border-color:rgba(74,123,167,.4);background:rgba(74,123,167,.06);transform:translateY(-3px);box-shadow:0 12px 30px rgba(0,0,0,.25);}
  .feat-icon-wrap{width:50px;height:50px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.3rem;margin-bottom:1rem;}
  .feat-title{font-size:.92rem;font-weight:700;color:#fff;margin-bottom:.45rem;}
  .feat-desc{font-size:.8rem;color:rgba(255,255,255,.5);line-height:1.6;}

  /* ── HOW IT WORKS ── */
  .how-section{padding:5rem 5rem;background:#0a1828;}
  .steps-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;margin-top:3rem;}
  .step-card{text-align:center;padding:2rem 1.5rem;position:relative;}
  .step-card::after{content:'→';position:absolute;right:-1rem;top:2.5rem;color:rgba(212,175,55,.3);font-size:1.5rem;font-weight:300;}
  .step-card:last-child::after{display:none;}
  .step-num{width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,#d4af37,#8b6914);color:#0d1f2d;font-size:1.2rem;font-weight:900;display:flex;align-items:center;justify-content:center;margin:0 auto 1.1rem;}
  .step-title{font-size:.95rem;font-weight:700;color:#fff;margin-bottom:.5rem;}
  .step-desc{font-size:.8rem;color:rgba(255,255,255,.5);line-height:1.6;}

  /* ── ALERT TICKER ── */
  .alert-ticker{background:linear-gradient(90deg,#7f1d1d,#991b1b);border-top:1px solid rgba(255,100,100,.2);border-bottom:1px solid rgba(255,100,100,.2);padding:.5rem 0;overflow:hidden;}
  .ticker-inner{display:flex;gap:3rem;animation:ticker 25s linear infinite;white-space:nowrap;}
  .ticker-item{font-size:.76rem;color:rgba(255,220,220,.85);display:flex;align-items:center;gap:.45rem;flex-shrink:0;}
  .ticker-item i{color:#f87171;}
  @keyframes ticker{from{transform:translateX(0)}to{transform:translateX(-50%)}}

  /* ── FOOTER ── */
  .site-footer{background:#060f18;border-top:1px solid rgba(255,255,255,.07);padding:3rem 5rem 1.5rem;}
  .footer-grid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:2.5rem;margin-bottom:2rem;}
  .footer-brand{display:flex;align-items:center;gap:.6rem;margin-bottom:.85rem;}
  .footer-brand-icon{width:34px;height:34px;background:linear-gradient(135deg,#d4af37,#8b6914);border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:.85rem;}
  .footer-brand-name{font-size:.95rem;font-weight:800;color:#fff;}
  .footer-desc{font-size:.78rem;color:rgba(255,255,255,.4);line-height:1.7;max-width:260px;margin-bottom:1rem;}
  .footer-emergency{background:rgba(239,68,68,.08);border:1px solid rgba(239,68,68,.2);border-radius:8px;padding:.6rem .9rem;font-size:.75rem;color:#fca5a5;}
  .footer-emergency strong{display:block;color:#f87171;margin-bottom:.2rem;}
  .footer-col-title{font-size:.78rem;font-weight:700;color:#d4af37;text-transform:uppercase;letter-spacing:.8px;margin-bottom:.9rem;}
  .footer-links{list-style:none;}
  .footer-links li{margin-bottom:.4rem;}
  .footer-links a{font-size:.78rem;color:rgba(255,255,255,.45);text-decoration:none;transition:color .2s;}
  .footer-links a:hover{color:#d4af37;}
  .footer-bottom{border-top:1px solid rgba(255,255,255,.06);padding-top:1.2rem;display:flex;align-items:center;justify-content:space-between;font-size:.72rem;color:rgba(255,255,255,.3);}
  .footer-bottom-links{display:flex;gap:1.5rem;}
  .footer-bottom-links a{color:rgba(255,255,255,.3);text-decoration:none;}
  .footer-bottom-links a:hover{color:rgba(255,255,255,.6);}

  /* ── RESPONSIVE ── */
  @media(max-width:1024px){
    .hero{grid-template-columns:1fr;padding:3rem 2rem;min-height:auto;gap:2rem;}
    .hero-title{font-size:2.2rem;}
    .stats-bar{grid-template-columns:repeat(2,1fr);padding:1.5rem 2rem;}
    .features-grid{grid-template-columns:1fr 1fr;padding:3rem 2rem;}
    .features-section,.how-section{padding:3rem 2rem;}
    .footer-grid{grid-template-columns:1fr 1fr;padding:0;}
    .site-footer{padding:2rem 2rem 1rem;}
    .site-nav{padding:.75rem 1.2rem;}
    .steps-grid{grid-template-columns:1fr;}
    .step-card::after{display:none;}
  }
  @media(max-width:640px){
    .hero-title{font-size:1.8rem;}
    .stats-bar{grid-template-columns:1fr 1fr;}
    .features-grid{grid-template-columns:1fr;}
    .nav-links{display:none;}
    .footer-grid{grid-template-columns:1fr;}
  }
  </style>
</head>
<body>

<!-- ── GOV BANNER ── -->
<div class="gov-banner">
  <img src="{% static 'images/police-badge.svg' %}" alt="Emblem">
  <div>
    <div class="gov-title">GOVERNMENT OF INDIA</div>
    <span>Ministry of Home Affairs — National Crime Intelligence Portal</span>
  </div>
  <div class="gov-secure"><i class="fas fa-lock"></i> Secure Portal</div>
</div>

<!-- ── NAVBAR ── -->
<nav class="site-nav">
  <a class="nav-brand" href="/">
    <div class="nav-brand-icon"><i class="fas fa-shield-alt" style="color:#0d1f2d;"></i></div>
    <div class="nav-brand-text">Smart <span>Crime</span> System</div>
  </a>
  <div class="nav-links">
    <a class="nav-link-item" href="#features">Features</a>
    <a class="nav-link-item" href="#how-it-works">How It Works</a>
    <a class="nav-link-item" href="{% url 'dashboard:heatmap' %}">Crime Map</a>
    <a class="nav-link-item" href="{% url 'dashboard:nearby_stations' %}">Police Stations</a>
  </div>
  <div class="nav-cta-row">
    <a class="nav-btn nav-btn-outline" href="{% url 'dashboard:citizen_login' %}"><i class="fas fa-user"></i> Citizen Login</a>
    <a class="nav-btn nav-btn-solid" href="{% url 'dashboard:police_login' %}"><i class="fas fa-shield-alt"></i> Officer Login</a>
  </div>
</nav>

<!-- ── ALERT TICKER ── -->
<div class="alert-ticker">
  <div class="ticker-inner">
    <span class="ticker-item"><i class="fas fa-exclamation-circle"></i> Helpline: 112 — Available 24/7 across India</span>
    <span class="ticker-item"><i class="fas fa-shield-alt"></i> All reports are encrypted and confidential</span>
    <span class="ticker-item"><i class="fas fa-bell"></i> Citizens can now track report status in real-time</span>
    <span class="ticker-item"><i class="fas fa-map-marker-alt"></i> 29 cities covered under the national intelligence grid</span>
    <span class="ticker-item"><i class="fas fa-robot"></i> AI-powered crime prediction updated daily</span>
    <!-- duplicate for seamless loop -->
    <span class="ticker-item"><i class="fas fa-exclamation-circle"></i> Helpline: 112 — Available 24/7 across India</span>
    <span class="ticker-item"><i class="fas fa-shield-alt"></i> All reports are encrypted and confidential</span>
    <span class="ticker-item"><i class="fas fa-bell"></i> Citizens can now track report status in real-time</span>
    <span class="ticker-item"><i class="fas fa-map-marker-alt"></i> 29 cities covered under the national intelligence grid</span>
    <span class="ticker-item"><i class="fas fa-robot"></i> AI-powered crime prediction updated daily</span>
  </div>
</div>

<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-dots"></div>
  <div class="hero-left">
    <div class="hero-eyebrow"><i class="fas fa-shield-alt"></i> National Crime Intelligence Grid</div>
    <h1 class="hero-title">
      Safer India,<br>
      <span class="accent">Smarter Policing</span>
    </h1>
    <p class="hero-desc">India's AI-powered crime reporting, analysis & intelligence platform — bridging citizens and law enforcement for a safer tomorrow.</p>
    <div class="hero-cta-row">
      <a href="{% url 'dashboard:citizen_signup' %}" class="hero-btn-primary"><i class="fas fa-user-plus"></i> Register as Citizen</a>
      <a href="{% url 'dashboard:heatmap' %}" class="hero-btn-secondary"><i class="fas fa-map-marked-alt"></i> View Crime Map</a>
    </div>
    <div class="hero-trust">
      <span class="hero-trust-item"><i class="fas fa-check-circle"></i> Govt. Verified</span>
      <span class="hero-trust-item"><i class="fas fa-check-circle"></i> End-to-End Encrypted</span>
      <span class="hero-trust-item"><i class="fas fa-check-circle"></i> 40,000+ Incidents Tracked</span>
      <span class="hero-trust-item"><i class="fas fa-check-circle"></i> 24/7 Active</span>
    </div>
  </div>

  <!-- Access cards -->
  <div class="hero-right">
    <div class="access-card">
      <div class="access-card-header">
        <div class="access-avatar citizen-avatar"><i class="fas fa-user"></i></div>
        <div>
          <div class="access-title">Local Citizen Portal</div>
          <div class="access-desc">For residents & the public</div>
        </div>
      </div>
      <ul class="access-benefits">
        <li>File crime reports online with evidence</li>
        <li>Track complaint status in real-time</li>
        <li>Get officer update notifications</li>
        <li>Find nearby police stations</li>
      </ul>
      <div class="access-btn-row">
        <a href="{% url 'dashboard:citizen_login' %}" class="access-login-btn citizen-login"><i class="fas fa-sign-in-alt"></i> Sign In</a>
        <a href="{% url 'dashboard:citizen_signup' %}" class="access-login-btn citizen-reg"><i class="fas fa-user-plus"></i> Register</a>
      </div>
    </div>

    <div class="access-card police-card">
      <div class="access-card-header">
        <div class="access-avatar police-avatar"><i class="fas fa-user-shield"></i></div>
        <div>
          <div class="access-title">Police Officer Portal</div>
          <div class="access-desc">For authorized law enforcement</div>
        </div>
      </div>
      <ul class="access-benefits">
        <li>Manage & update crime reports</li>
        <li>Access AI-powered crime predictions</li>
        <li>View patrol optimization routes</li>
        <li>Real-time analytics dashboard</li>
      </ul>
      <div class="access-btn-row">
        <a href="{% url 'dashboard:police_login' %}" class="access-login-btn police-login-btn"><i class="fas fa-sign-in-alt"></i> Officer Login</a>
        <a href="{% url 'dashboard:police_signup' %}" class="access-login-btn police-reg-btn"><i class="fas fa-id-badge"></i> Register</a>
      </div>
      <div class="access-auth-note"><i class="fas fa-lock"></i> Pre-authorized officers only</div>
    </div>
  </div>
</section>

<!-- ── STATS ── -->
<div class="stats-bar">
  <div class="stat-item">
    <div class="stat-num" id="stat-incidents">40,160</div>
    <div class="stat-lbl">Incidents Tracked</div>
  </div>
  <div class="stat-item stat-divider">
    <div class="stat-num">29</div>
    <div class="stat-lbl">Cities Monitored</div>
  </div>
  <div class="stat-item stat-divider">
    <div class="stat-num">24/7</div>
    <div class="stat-lbl">System Uptime</div>
  </div>
  <div class="stat-item stat-divider">
    <div class="stat-num">98%</div>
    <div class="stat-lbl">Report Resolution Rate</div>
  </div>
</div>

<!-- ── FEATURES ── -->
<section class="features-section" id="features">
  <div class="section-head">
    <div class="section-tag"><i class="fas fa-star"></i> Platform Capabilities</div>
    <h2 class="section-title">Everything You Need for Crime Intelligence</h2>
    <p class="section-sub">Comprehensive tools for both citizens and law enforcement, powered by AI and real-time data.</p>
  </div>
  <div class="features-grid">
    <div class="feat-card">
      <div class="feat-icon-wrap" style="background:rgba(239,68,68,.12);color:#ef4444;">
        <i class="fas fa-map-marked-alt"></i>
      </div>
      <div class="feat-title">🗺️ Crime Heatmap</div>
      <div class="feat-desc">Interactive geographic visualization of crime hotspots across all 29 monitored cities using Folium-powered maps.</div>
    </div>
    <div class="feat-card">
      <div class="feat-icon-wrap" style="background:rgba(139,105,20,.12);color:#d4af37;">
        <i class="fas fa-chart-line"></i>
      </div>
      <div class="feat-title">📈 Predictive Analysis</div>
      <div class="feat-desc">AI-driven year-over-year crime trend forecasting using historical data to help officers allocate resources proactively.</div>
    </div>
    <div class="feat-card">
      <div class="feat-icon-wrap" style="background:rgba(74,123,167,.12);color:#7cb8e8;">
        <i class="fas fa-route"></i>
      </div>
      <div class="feat-title">🚔 Patrol Optimizer</div>
      <div class="feat-desc">Graph-based route optimization using NetworkX to calculate the most efficient patrol paths through high-risk zones.</div>
    </div>
    <div class="feat-card">
      <div class="feat-icon-wrap" style="background:rgba(34,197,94,.1);color:#22c55e;">
        <i class="fas fa-bell"></i>
      </div>
      <div class="feat-title">🔔 Real-time Notifications</div>
      <div class="feat-desc">Citizens receive instant updates when officers change their report status, with detailed notes from the investigating officer.</div>
    </div>
    <div class="feat-card">
      <div class="feat-icon-wrap" style="background:rgba(168,85,247,.1);color:#a855f7;">
        <i class="fas fa-building"></i>
      </div>
      <div class="feat-title">🏛️ Station Finder</div>
      <div class="feat-desc">Locate nearby police stations with contact numbers, SHO details, 24×7 status, and Google Maps integration.</div>
    </div>
    <div class="feat-card">
      <div class="feat-icon-wrap" style="background:rgba(245,158,11,.1);color:#f59e0b;">
        <i class="fas fa-robot"></i>
      </div>
      <div class="feat-title">🤖 CrimeBot AI</div>
      <div class="feat-desc">Intelligent chatbot providing crime statistics, city rankings, safety tips, and navigation to system features 24/7.</div>
    </div>
  </div>
</section>

<!-- ── HOW IT WORKS ── -->
<section class="how-section" id="how-it-works">
  <div class="section-head">
    <div class="section-tag"><i class="fas fa-list-ol"></i> Simple Process</div>
    <h2 class="section-title">How It Works</h2>
    <p class="section-sub">Three simple steps to report a crime and get justice.</p>
  </div>
  <div class="steps-grid">
    <div class="step-card">
      <div class="step-num">1</div>
      <div class="step-title">Register & Login</div>
      <div class="step-desc">Create your citizen account in under a minute. Your identity is kept completely confidential and secure.</div>
    </div>
    <div class="step-card">
      <div class="step-num">2</div>
      <div class="step-title">Submit Your Report</div>
      <div class="step-desc">Fill in the crime details — type, location, date, description. You'll get a unique reference number instantly.</div>
    </div>
    <div class="step-card">
      <div class="step-num">3</div>
      <div class="step-title">Track & Get Updates</div>
      <div class="step-desc">Track your case from your dashboard. Officers update the status and you receive notifications at every step.</div>
    </div>
  </div>
</section>

<!-- ── FOOTER ── -->
<footer class="site-footer">
  <div class="footer-grid">
    <div>
      <div class="footer-brand">
        <div class="footer-brand-icon"><i class="fas fa-shield-alt" style="color:#0d1f2d;"></i></div>
        <div class="footer-brand-name">Smart Crime System</div>
      </div>
      <p class="footer-desc">India's National Crime Intelligence & Analytics Platform — powered by AI, secured by the Government of India.</p>
      <div class="footer-emergency">
        <strong><i class="fas fa-phone-alt"></i> Emergency Numbers</strong>
        Police: 100 &nbsp;|&nbsp; Ambulance: 108 &nbsp;|&nbsp; National: 112
      </div>
    </div>
    <div>
      <div class="footer-col-title">Quick Access</div>
      <ul class="footer-links">
        <li><a href="{% url 'dashboard:citizen_login' %}"><i class="fas fa-angle-right"></i> Citizen Login</a></li>
        <li><a href="{% url 'dashboard:citizen_signup' %}"><i class="fas fa-angle-right"></i> Register as Citizen</a></li>
        <li><a href="{% url 'dashboard:police_login' %}"><i class="fas fa-angle-right"></i> Officer Login</a></li>
        <li><a href="{% url 'dashboard:nearby_stations' %}"><i class="fas fa-angle-right"></i> Police Stations</a></li>
      </ul>
    </div>
    <div>
      <div class="footer-col-title">Analytics</div>
      <ul class="footer-links">
        <li><a href="{% url 'dashboard:heatmap' %}"><i class="fas fa-angle-right"></i> Crime Heatmap</a></li>
        <li><a href="{% url 'dashboard:prediction' %}"><i class="fas fa-angle-right"></i> Crime Prediction</a></li>
        <li><a href="{% url 'dashboard:ranking' %}"><i class="fas fa-angle-right"></i> City Risk Ranking</a></li>
        <li><a href="{% url 'dashboard:patrol' %}"><i class="fas fa-angle-right"></i> Patrol Optimizer</a></li>
      </ul>
    </div>
    <div>
      <div class="footer-col-title">Security</div>
      <ul class="footer-links">
        <li><a href="#"><i class="fas fa-angle-right"></i> Privacy Policy</a></li>
        <li><a href="#"><i class="fas fa-angle-right"></i> Terms of Use</a></li>
        <li><a href="#"><i class="fas fa-angle-right"></i> Data Protection</a></li>
        <li><a href="#"><i class="fas fa-angle-right"></i> Report Abuse</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div>© 2026 Smart Crime System — Government of India. Ministry of Home Affairs.</div>
    <div class="footer-bottom-links">
      <a href="#">Accessibility</a>
      <a href="#">Sitemap</a>
      <a href="#">Help</a>
    </div>
  </div>
</footer>

</body>
</html>
"""

with open('dashboard/templates/landing.html', 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f'landing.html written - {len(HTML)} chars')
