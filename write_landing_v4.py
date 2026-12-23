"""Write final landing.html — clean full-width hero, side-by-side access cards, strict 3x3 features grid, proper navbar."""

HTML = r"""{% load static %}
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
  <title>Smart Crime System — National Crime Intelligence Portal</title>
  <meta name="description" content="India's AI-powered crime intelligence and analytics platform for citizens and law enforcement.">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
  <style>
  *,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
  html{scroll-behavior:smooth;font-size:16px;}
  body{font-family:'Inter',sans-serif;background:#0d1f2d;color:#fff;overflow-x:hidden;}
  a{text-decoration:none;}

  :root{
    --gold:#d4af37;--gold-dk:#8b6914;
    --navy:#0d1f2d;--mid:#1a3d5c;--blue:#4a7ba7;--lblue:#7cb8e8;
    --muted:rgba(255,255,255,.55);--border:rgba(255,255,255,.09);
    --r:10px;--r-lg:16px;
  }

  /* ── GOV BANNER ── */
  .gov-bar{
    background:#060f18;border-bottom:1px solid rgba(212,175,55,.18);
    padding:.32rem 2rem;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.6rem;
    font-size:.7rem;color:var(--muted);
    position:-webkit-sticky;position:sticky;top:0;z-index:1000;
  }
  .gov-bar img{height:22px;filter:brightness(0) invert(1);opacity:.7;}
  .gov-bar-title{font-weight:700;color:rgba(255,255,255,.88);}
  .gov-tag{
    margin-left:auto;background:rgba(212,175,55,.1);
    border:1px solid rgba(212,175,55,.28);color:var(--gold);
    border-radius:20px;padding:.16rem .6rem;font-size:.68rem;font-weight:700;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.28rem;
  }

  /* ── NAVBAR ── */
  .nav{
    background:rgba(13,31,45,.98);border-bottom:1px solid var(--border);
    position:-webkit-sticky;position:sticky;top:34px;z-index:999;
    padding:.65rem 2.5rem;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;
    -webkit-justify-content:space-between;justify-content:space-between;gap:1rem;
  }
  .nav-brand{display:-webkit-box;display:-webkit-flex;display:flex;-webkit-align-items:center;align-items:center;gap:.5rem;}
  .nav-ico{
    width:32px;height:32px;
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dk));
    background:linear-gradient(135deg,var(--gold),var(--gold-dk));
    border-radius:8px;display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    font-size:.8rem;color:var(--navy);flex-shrink:0;
  }
  .nav-name{font-size:.92rem;font-weight:800;color:#fff;}
  .nav-name span{color:var(--gold);}
  .nav-links{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.15rem;
  }
  .nav-link{
    color:rgba(255,255,255,.65);padding:.38rem .85rem;border-radius:8px;
    font-size:.78rem;font-weight:500;-webkit-transition:all .2s;transition:all .2s;
  }
  .nav-link:hover{color:#fff;background:rgba(255,255,255,.07);}
  .nav-ctas{display:-webkit-box;display:-webkit-flex;display:flex;-webkit-align-items:center;align-items:center;gap:.45rem;}
  .nbtn{
    border-radius:8px;padding:.38rem .85rem;font-size:.78rem;font-weight:700;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.32rem;
    -webkit-transition:all .2s;transition:all .2s;
  }
  .nbtn-outline{border:1.5px solid rgba(212,175,55,.4);color:var(--gold);background:transparent;}
  .nbtn-outline:hover{border-color:var(--gold);background:rgba(212,175,55,.08);color:var(--gold);}
  .nbtn-solid{
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dk));
    background:linear-gradient(135deg,var(--gold),var(--gold-dk));color:var(--navy);
  }
  .nbtn-solid:hover{opacity:.9;-webkit-transform:translateY(-1px);transform:translateY(-1px);color:var(--navy);}

  /* ── HERO ── */
  .hero{
    text-align:center;padding:clamp(2.5rem,6vh,4.5rem) clamp(1.5rem,5vw,5rem) clamp(1.5rem,4vh,3rem);
    position:relative;overflow:hidden;
  }
  .hero::before{
    content:'';position:absolute;inset:0;
    background:
      -webkit-radial-gradient(ellipse 70% 50% at 50% 0%,rgba(74,123,167,.14) 0%,transparent 70%),
      -webkit-radial-gradient(ellipse 40% 40% at 80% 20%,rgba(212,175,55,.06) 0%,transparent 60%);
    background:
      radial-gradient(ellipse 70% 50% at 50% 0%,rgba(74,123,167,.14) 0%,transparent 70%),
      radial-gradient(ellipse 40% 40% at 80% 20%,rgba(212,175,55,.06) 0%,transparent 60%);
    pointer-events:none;
  }
  .hero-eyebrow{
    display:-webkit-inline-box;display:-webkit-inline-flex;display:inline-flex;
    -webkit-align-items:center;align-items:center;gap:.38rem;
    background:rgba(212,175,55,.1);border:1px solid rgba(212,175,55,.22);
    border-radius:20px;padding:.22rem .8rem;font-size:.68rem;font-weight:700;
    color:var(--gold);margin-bottom:1rem;letter-spacing:.6px;text-transform:uppercase;
  }
  .hero-title{
    font-size:clamp(2rem,4.5vw,3rem);font-weight:900;line-height:1.08;
    margin-bottom:.8rem;letter-spacing:-.5px;position:relative;
  }
  .hero-accent{color:var(--gold);}
  .hero-desc{
    font-size:clamp(.85rem,1.2vw,.98rem);color:var(--muted);
    line-height:1.65;max-width:540px;margin:0 auto 1.75rem;
  }
  .hero-btns{
    display:-webkit-box;display:-webkit-flex;display:flex;gap:.7rem;
    -webkit-justify-content:center;justify-content:center;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;margin-bottom:1.25rem;
  }
  .hbtn-primary{
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dk));
    background:linear-gradient(135deg,var(--gold),var(--gold-dk));
    color:var(--navy);border-radius:var(--r);padding:.65rem 1.5rem;
    font-size:.9rem;font-weight:800;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.42rem;
    -webkit-box-shadow:0 6px 18px rgba(212,175,55,.2);box-shadow:0 6px 18px rgba(212,175,55,.2);
    -webkit-transition:all .2s;transition:all .2s;
  }
  .hbtn-primary:hover{-webkit-transform:translateY(-2px);transform:translateY(-2px);-webkit-box-shadow:0 10px 24px rgba(212,175,55,.32);box-shadow:0 10px 24px rgba(212,175,55,.32);color:var(--navy);}
  .hbtn-secondary{
    border:2px solid rgba(255,255,255,.18);color:rgba(255,255,255,.8);
    border-radius:var(--r);padding:.63rem 1.25rem;font-size:.9rem;font-weight:700;
    -webkit-transition:all .2s;transition:all .2s;background:rgba(255,255,255,.04);
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.42rem;
  }
  .hbtn-secondary:hover{border-color:rgba(255,255,255,.4);color:#fff;background:rgba(255,255,255,.08);}
  .trust-row{
    display:-webkit-box;display:-webkit-flex;display:flex;gap:1.2rem;
    -webkit-justify-content:center;justify-content:center;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;
  }
  .trust-chip{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.3rem;
    font-size:.72rem;color:rgba(255,255,255,.42);
  }
  .trust-chip i{color:#22c55e;font-size:.62rem;}

  /* ── ACCESS CARDS ── */
  .access-section{
    padding:0 clamp(1.5rem,5vw,4rem) clamp(1.5rem,3vh,2.5rem);
    display:-webkit-box;display:-webkit-flex;display:flex;
    gap:1.1rem;-webkit-justify-content:center;justify-content:center;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;
  }
  .access-card{
    background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);
    border-radius:var(--r-lg);padding:1.4rem 1.5rem;
    width:100%;max-width:420px;flex-shrink:0;
    -webkit-transition:all .22s;transition:all .22s;
  }
  .access-card.citizen:hover{border-color:rgba(74,123,167,.45);background:rgba(74,123,167,.06);}
  .access-card.police:hover{border-color:rgba(212,175,55,.45);background:rgba(212,175,55,.055);}
  .ac-head{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.85rem;margin-bottom:1rem;
  }
  .ac-avatar{
    width:48px;height:48px;border-radius:12px;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    font-size:1.15rem;flex-shrink:0;
  }
  .av-c{background:rgba(74,123,167,.18);color:var(--lblue);}
  .av-p{background:rgba(212,175,55,.12);color:var(--gold);}
  .ac-title{font-size:.97rem;font-weight:800;color:#fff;}
  .ac-sub{font-size:.72rem;color:var(--muted);margin:.05rem 0 0;}
  .ac-list{list-style:none;margin-bottom:1rem;}
  .ac-list li{
    font-size:.77rem;color:rgba(255,255,255,.58);padding:.17rem 0;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.4rem;
  }
  .ac-list li::before{content:'✓';color:#22c55e;font-weight:800;font-size:.65rem;}
  .ac-btns{display:-webkit-box;display:-webkit-flex;display:flex;gap:.5rem;}
  .ac-btn{
    -webkit-flex:1;flex:1;text-align:center;border-radius:var(--r);
    padding:.5rem .75rem;font-size:.78rem;font-weight:700;
    -webkit-transition:all .2s;transition:all .2s;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;gap:.3rem;
  }
  .c-login{background:-webkit-linear-gradient(135deg,#1a3d5c,#4a7ba7);background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:#fff;}
  .c-login:hover{opacity:.88;color:#fff;}
  .c-reg{border:1.5px solid #4a7ba7;color:var(--lblue);background:transparent;}
  .c-reg:hover{background:rgba(74,123,167,.14);color:var(--lblue);}
  .p-login{background:-webkit-linear-gradient(135deg,var(--gold-dk),var(--gold));background:linear-gradient(135deg,var(--gold-dk),var(--gold));color:var(--navy);}
  .p-login:hover{opacity:.9;color:var(--navy);}
  .p-reg{border:1.5px solid var(--gold);color:var(--gold);background:transparent;}
  .p-reg:hover{background:rgba(212,175,55,.1);color:var(--gold);}
  .ac-note{font-size:.66rem;color:rgba(255,255,255,.28);text-align:center;margin-top:.55rem;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;gap:.28rem;}

  /* ── STATS ── */
  .stats{
    background:linear-gradient(90deg,#060f18,#0a1828,#060f18);
    border-top:1px solid rgba(212,175,55,.15);border-bottom:1px solid rgba(212,175,55,.15);
    padding:clamp(.85rem,2vh,1.25rem) clamp(1.5rem,5vw,4rem);
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-justify-content:space-around;justify-content:space-around;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:.25rem;
  }
  .stat{text-align:center;padding:.65rem 1rem;}
  .stat-n{font-size:clamp(1.3rem,2.5vw,1.8rem);font-weight:900;color:var(--gold);line-height:1;}
  .stat-l{font-size:.68rem;color:var(--muted);margin-top:.28rem;text-transform:uppercase;letter-spacing:.5px;font-weight:600;}

  /* ── FEATURES ── */
  .features{padding:clamp(2.5rem,5vh,4rem) clamp(1.5rem,5vw,4rem);background:linear-gradient(180deg,#0d1f2d 0%,#0a1624 100%);}
  .sec-head{text-align:center;margin-bottom:clamp(1.5rem,3vh,2.25rem);}
  .sec-tag{
    display:-webkit-inline-box;display:-webkit-inline-flex;display:inline-flex;
    -webkit-align-items:center;align-items:center;gap:.32rem;
    background:rgba(74,123,167,.1);border:1px solid rgba(74,123,167,.22);
    border-radius:20px;padding:.18rem .72rem;font-size:.68rem;font-weight:700;
    color:var(--lblue);margin-bottom:.65rem;text-transform:uppercase;letter-spacing:.5px;
  }
  .sec-title{font-size:clamp(1.4rem,2.8vw,1.85rem);font-weight:800;color:#fff;margin-bottom:.45rem;}
  .sec-sub{font-size:.82rem;color:var(--muted);max-width:480px;margin:0 auto;line-height:1.6;}

  /* STRICT 3-COLUMN GRID */
  .feat-grid{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:1rem;
    max-width:960px;margin:0 auto;
  }
  .feat-card{
    background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.07);
    border-radius:var(--r);padding:1.25rem;
    width:calc(33.333% - .67rem);min-width:200px;
    -webkit-transition:all .22s;transition:all .22s;
    -webkit-box-sizing:border-box;box-sizing:border-box;
  }
  .feat-card:hover{border-color:rgba(74,123,167,.35);background:rgba(74,123,167,.055);-webkit-transform:translateY(-3px);transform:translateY(-3px);}
  .feat-ico{
    width:44px;height:44px;border-radius:10px;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    font-size:1.1rem;margin-bottom:.85rem;
  }
  .feat-name{font-size:.87rem;font-weight:700;color:#fff;margin-bottom:.32rem;}
  .feat-desc{font-size:.76rem;color:var(--muted);line-height:1.55;}

  /* ── HOW IT WORKS ── */
  .how{padding:clamp(2.5rem,5vh,4rem) clamp(1.5rem,5vw,4rem);background:#0a1828;}
  .steps{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-justify-content:center;justify-content:center;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:1.5rem 2.5rem;
    margin-top:clamp(.85rem,2vh,1.75rem);
  }
  .step{text-align:center;-webkit-flex:1 1 200px;flex:1 1 200px;max-width:240px;}
  .step-num{
    width:48px;height:48px;border-radius:50%;
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dk));
    background:linear-gradient(135deg,var(--gold),var(--gold-dk));
    color:var(--navy);font-size:1.1rem;font-weight:900;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    margin:0 auto .85rem;
  }
  .step-title{font-size:.88rem;font-weight:700;color:#fff;margin-bottom:.35rem;}
  .step-desc{font-size:.76rem;color:var(--muted);line-height:1.55;}

  /* ── FOOTER ── */
  .footer{
    background:#060f18;border-top:1px solid rgba(255,255,255,.06);
    padding:1rem clamp(1.5rem,5vw,4rem);
  }
  .footer-bottom{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;
    -webkit-justify-content:space-between;justify-content:space-between;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:.4rem;
    font-size:.68rem;color:rgba(255,255,255,.26);
  }

  /* ── RESPONSIVE ── */
  @media(max-width:900px){
    .nav-links{display:none;}
    .hero{padding:2.5rem 1.5rem 1.75rem;}
    .access-section{padding:0 1.5rem 1.75rem;}
    .features,.how{padding:2.5rem 1.5rem;}
    .feat-card{width:calc(50% - .5rem);}
    .gov-bar{padding:.3rem 1rem;}
  }
  @media(max-width:600px){
    .feat-card{width:100%;}
    .access-card{max-width:100%;}
    .hero-btns{-webkit-flex-direction:column;flex-direction:column;-webkit-align-items:center;align-items:center;}
    .trust-row{display:none;}
  }
  </style>
</head>
<body>

<!-- ── GOV BANNER ── -->
<div class="gov-bar">
  <img src="{% static 'images/police-badge.svg' %}" alt="Emblem">
  <span class="gov-bar-title">GOVERNMENT OF INDIA</span>
  <span>— Ministry of Home Affairs &nbsp;|&nbsp; National Crime Intelligence Portal</span>
  <div class="gov-tag"><i class="fas fa-lock"></i> Secure</div>
</div>

<!-- ── NAVBAR ── -->
<nav class="nav">
  <a href="/" class="nav-brand">
    <div class="nav-ico"><i class="fas fa-shield-alt"></i></div>
    <div class="nav-name">Smart <span>Crime</span> System</div>
  </a>
  <div class="nav-links">
    <a href="#access" class="nav-link">Portal Access</a>
    <a href="#features" class="nav-link">Features</a>
    <a href="#how" class="nav-link">How It Works</a>
  </div>
  <div class="nav-ctas">
    <a href="{% url 'dashboard:citizen_login' %}" class="nbtn nbtn-outline"><i class="fas fa-user"></i> Citizen</a>
    <a href="{% url 'dashboard:police_login' %}" class="nbtn nbtn-solid"><i class="fas fa-shield-alt"></i> Officer</a>
  </div>
</nav>

<!-- ── HERO (full-width centred) ── -->
<section class="hero">
  <div class="hero-eyebrow"><i class="fas fa-shield-alt"></i> National Crime Intelligence Grid</div>
  <h1 class="hero-title">Safer India,&nbsp; <span class="hero-accent">Smarter Policing</span></h1>
  <p class="hero-desc">India's AI-powered crime reporting, analysis and intelligence platform — bridging citizens and law enforcement for a safer tomorrow.</p>
  <div class="hero-btns">
    <a href="{% url 'dashboard:citizen_signup' %}" class="hbtn-primary"><i class="fas fa-user-plus"></i> Register as Citizen</a>
    <a href="#features" class="hbtn-secondary"><i class="fas fa-compass"></i> Explore Features</a>
  </div>
  <div class="trust-row">
    <span class="trust-chip"><i class="fas fa-check-circle"></i> Govt. Verified</span>
    <span class="trust-chip"><i class="fas fa-check-circle"></i> End-to-End Encrypted</span>
    <span class="trust-chip"><i class="fas fa-check-circle"></i> 40,000+ Incidents Tracked</span>
    <span class="trust-chip"><i class="fas fa-check-circle"></i> 24/7 Active</span>
  </div>
</section>

<!-- ── ACCESS CARDS (side by side below hero) ── -->
<div class="access-section" id="access">
  <!-- Citizen Card -->
  <div class="access-card citizen">
    <div class="ac-head">
      <div class="ac-avatar av-c"><i class="fas fa-user"></i></div>
      <div><div class="ac-title">Local Citizen Portal</div><div class="ac-sub">For residents &amp; the public</div></div>
    </div>
    <ul class="ac-list">
      <li>File crime reports online with evidence</li>
      <li>Track complaint status in real-time</li>
      <li>Get officer update notifications</li>
      <li>Find police stations near your report area</li>
    </ul>
    <div class="ac-btns">
      <a href="{% url 'dashboard:citizen_login' %}" class="ac-btn c-login"><i class="fas fa-sign-in-alt"></i> Sign In</a>
      <a href="{% url 'dashboard:citizen_signup' %}" class="ac-btn c-reg"><i class="fas fa-user-plus"></i> Register</a>
    </div>
  </div>

  <!-- Police Officer Card -->
  <div class="access-card police">
    <div class="ac-head">
      <div class="ac-avatar av-p"><i class="fas fa-user-shield"></i></div>
      <div><div class="ac-title">Police Officer Portal</div><div class="ac-sub">For authorized law enforcement</div></div>
    </div>
    <ul class="ac-list">
      <li>Manage &amp; update crime reports</li>
      <li>Access AI-powered crime predictions</li>
      <li>View patrol optimization routes</li>
      <li>Real-time analytics dashboard</li>
    </ul>
    <div class="ac-btns">
      <a href="{% url 'dashboard:police_login' %}" class="ac-btn p-login"><i class="fas fa-sign-in-alt"></i> Officer Login</a>
      <a href="{% url 'dashboard:police_signup' %}" class="ac-btn p-reg"><i class="fas fa-id-badge"></i> Register</a>
    </div>
    <div class="ac-note"><i class="fas fa-lock"></i> Pre-authorized officers only</div>
  </div>
</div>

<!-- ── STATS ── -->
<div class="stats">
  <div class="stat"><div class="stat-n">40,160+</div><div class="stat-l">Incidents Tracked</div></div>
  <div class="stat"><div class="stat-n">29</div><div class="stat-l">Cities Monitored</div></div>
  <div class="stat"><div class="stat-n">24/7</div><div class="stat-l">System Uptime</div></div>
  <div class="stat"><div class="stat-n">98%</div><div class="stat-l">Resolution Rate</div></div>
</div>

<!-- ── FEATURES (strict 3 × 2 grid) ── -->
<section class="features" id="features">
  <div class="sec-head">
    <div class="sec-tag"><i class="fas fa-star"></i> Platform Capabilities</div>
    <h2 class="sec-title">Everything You Need for Crime Intelligence</h2>
    <p class="sec-sub">Comprehensive tools for citizens and law enforcement — powered by AI and real-time data.</p>
  </div>
  <div class="feat-grid">
    <!-- Row 1 -->
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(239,68,68,.1);color:#ef4444;"><i class="fas fa-map-marked-alt"></i></div>
      <div class="feat-name">🗺️ Crime Heatmap</div>
      <div class="feat-desc">Interactive geographic visualization of crime hotspots across 29 monitored cities using Folium-powered maps.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(212,175,55,.1);color:var(--gold);"><i class="fas fa-chart-line"></i></div>
      <div class="feat-name">📈 Predictive Analysis</div>
      <div class="feat-desc">AI-driven year-over-year crime trend forecasting using historical data to help allocate resources proactively.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(74,123,167,.12);color:var(--lblue);"><i class="fas fa-route"></i></div>
      <div class="feat-name">🚔 Patrol Optimizer</div>
      <div class="feat-desc">Graph-based route optimization using NetworkX to calculate the most efficient patrol paths through high-risk zones.</div>
    </div>
    <!-- Row 2 -->
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(34,197,94,.09);color:#22c55e;"><i class="fas fa-bell"></i></div>
      <div class="feat-name">🔔 Real-time Notifications</div>
      <div class="feat-desc">Citizens receive instant updates when officers change report status with detailed investigation notes.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(168,85,247,.09);color:#a855f7;"><i class="fas fa-building"></i></div>
      <div class="feat-name">🏛️ Station Finder</div>
      <div class="feat-desc">Locate nearby police stations with contacts, SHO details, 24×7 status — filtered to your report area only.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(245,158,11,.09);color:#f59e0b;"><i class="fas fa-robot"></i></div>
      <div class="feat-name">🤖 CrimeBot AI</div>
      <div class="feat-desc">Intelligent chatbot providing crime statistics, city rankings, safety tips and 24/7 navigation assistance.</div>
    </div>
  </div>
</section>

<!-- ── HOW IT WORKS ── -->
<section class="how" id="how">
  <div class="sec-head">
    <div class="sec-tag"><i class="fas fa-list-ol"></i> Simple Steps</div>
    <h2 class="sec-title">How It Works</h2>
    <p class="sec-sub">Three easy steps to report a crime and get justice delivered.</p>
  </div>
  <div class="steps">
    <div class="step">
      <div class="step-num">1</div>
      <div class="step-title">Register &amp; Login</div>
      <div class="step-desc">Create your citizen account in under a minute. Your identity is kept completely confidential.</div>
    </div>
    <div class="step">
      <div class="step-num">2</div>
      <div class="step-title">Submit Your Report</div>
      <div class="step-desc">Fill in the crime details — type, location, date, description. Get a unique reference number instantly.</div>
    </div>
    <div class="step">
      <div class="step-num">3</div>
      <div class="step-title">Track &amp; Get Updates</div>
      <div class="step-desc">Track your case from the dashboard. Receive officer notifications at every step of the process.</div>
    </div>
  </div>
</section>

<!-- ── FOOTER ── -->
<footer class="footer">
  <div class="footer-bottom">
    <span>© 2026 Smart Crime System — Government of India. Ministry of Home Affairs.</span>
    <span>All activities are monitored and logged.</span>
  </div>
</footer>

</body>
</html>
"""

with open('dashboard/templates/landing.html', 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f'landing.html written — {len(HTML)} chars')
print('Layout: full-width centred hero → side-by-side access cards → stats → 3×2 feature grid → how it works → minimal footer')
