"""Rewrite landing.html — fully responsive, all Chrome versions, no broken links."""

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
  body{font-family:'Inter',sans-serif;background:#0d1f2d;color:#fff;overflow-x:hidden;min-height:100vh;}
  a{text-decoration:none;}

  /* ─── VARIABLES ─── */
  :root{
    --navy:#0d1f2d;
    --mid-navy:#1a3d5c;
    --blue:#4a7ba7;
    --light-blue:#7cb8e8;
    --gold:#d4af37;
    --gold-dark:#8b6914;
    --text-muted:rgba(255,255,255,.55);
    --border:rgba(255,255,255,.09);
    --font-xs:clamp(.65rem,.8vw,.75rem);
    --font-sm:clamp(.75rem,.9vw,.85rem);
    --font-md:clamp(.85rem,1vw,.95rem);
    --font-lg:clamp(1rem,1.2vw,1.1rem);
    --font-xl:clamp(1.5rem,2.5vw,2rem);
    --font-hero:clamp(1.8rem,3.5vw,2.8rem);
    --space-xs:.4rem;
    --space-sm:.75rem;
    --space-md:1.25rem;
    --space-lg:2rem;
    --space-xl:3.5rem;
    --radius-sm:8px;
    --radius:12px;
    --radius-lg:18px;
  }

  /* ─── GOV BANNER ─── */
  .gov-banner{
    background:#060f18;
    border-bottom:1px solid rgba(212,175,55,.2);
    padding:.35rem 2rem;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.65rem;
    font-size:var(--font-xs);color:var(--text-muted);
    position:-webkit-sticky;position:sticky;top:0;z-index:1000;
  }
  .gov-banner img{height:24px;filter:brightness(0) invert(1);opacity:.75;}
  .gov-title{font-weight:700;color:rgba(255,255,255,.88);letter-spacing:.3px;}
  .gov-secure{
    margin-left:auto;
    background:rgba(212,175,55,.12);
    border:1px solid rgba(212,175,55,.3);
    color:var(--gold);border-radius:20px;
    padding:.18rem .65rem;font-size:var(--font-xs);
    font-weight:700;display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.3rem;
  }

  /* ─── NAVBAR ─── */
  .nav{
    background:rgba(13,31,45,.97);
    border-bottom:1px solid var(--border);
    position:-webkit-sticky;position:sticky;top:37px;z-index:999;
    padding:.7rem 2.5rem;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;
    -webkit-justify-content:space-between;justify-content:space-between;
    gap:1rem;
  }
  .nav-brand{display:-webkit-box;display:-webkit-flex;display:flex;-webkit-align-items:center;align-items:center;gap:.55rem;}
  .nav-icon{
    width:34px;height:34px;
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dark));
    background:linear-gradient(135deg,var(--gold),var(--gold-dark));
    border-radius:var(--radius-sm);
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;
    -webkit-justify-content:center;justify-content:center;
    font-size:.85rem;color:var(--navy);flex-shrink:0;
  }
  .nav-name{font-size:var(--font-md);font-weight:800;color:#fff;}
  .nav-name span{color:var(--gold);}
  .nav-ctas{display:-webkit-box;display:-webkit-flex;display:flex;-webkit-align-items:center;align-items:center;gap:.5rem;}
  .nav-btn{
    border-radius:var(--radius-sm);padding:.4rem .95rem;
    font-size:var(--font-sm);font-weight:700;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.35rem;
    cursor:pointer;border:none;
    -webkit-transition:all .2s;transition:all .2s;
  }
  .nav-btn-outline{
    border:1.5px solid rgba(212,175,55,.45);
    color:var(--gold);background:transparent;
  }
  .nav-btn-outline:hover{border-color:var(--gold);background:rgba(212,175,55,.1);color:var(--gold);}
  .nav-btn-solid{
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dark));
    background:linear-gradient(135deg,var(--gold),var(--gold-dark));
    color:var(--navy);
  }
  .nav-btn-solid:hover{opacity:.92;-webkit-transform:translateY(-1px);transform:translateY(-1px);}

  /* ─── TICKER ─── */
  .ticker{
    background:-webkit-linear-gradient(90deg,#7f1d1d,#991b1b);
    background:linear-gradient(90deg,#7f1d1d,#991b1b);
    border-bottom:1px solid rgba(255,80,80,.2);
    padding:.38rem 0;overflow:hidden;
  }
  .ticker-track{
    display:-webkit-box;display:-webkit-flex;display:flex;gap:3rem;
    -webkit-animation:ticker 28s linear infinite;animation:ticker 28s linear infinite;
    white-space:nowrap;
  }
  .ticker-item{
    font-size:var(--font-xs);color:rgba(255,220,220,.85);
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.4rem;flex-shrink:0;
  }
  .ticker-item i{color:#f87171;font-size:.65rem;}
  @-webkit-keyframes ticker{from{-webkit-transform:translateX(0);transform:translateX(0)}to{-webkit-transform:translateX(-50%);transform:translateX(-50%)}}
  @keyframes ticker{from{transform:translateX(0)}to{transform:translateX(-50%)}}

  /* ─── HERO ─── */
  .hero{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;
    gap:2rem;
    padding:clamp(2rem,5vh,4rem) clamp(1.5rem,4vw,4rem);
    min-height:calc(100vh - 74px);
    position:relative;overflow:hidden;
  }
  .hero::before{
    content:'';position:absolute;inset:0;
    background:
      -webkit-radial-gradient(ellipse 65% 55% at 15% 50%, rgba(74,123,167,.15) 0%, transparent 65%),
      -webkit-radial-gradient(ellipse 45% 45% at 85% 15%, rgba(212,175,55,.07) 0%, transparent 60%);
    background:
      radial-gradient(ellipse 65% 55% at 15% 50%, rgba(74,123,167,.15) 0%, transparent 65%),
      radial-gradient(ellipse 45% 45% at 85% 15%, rgba(212,175,55,.07) 0%, transparent 60%);
    pointer-events:none;
  }
  .hero-dots{
    position:absolute;right:0;top:0;width:40%;height:100%;
    background-image:-webkit-radial-gradient(rgba(255,255,255,.05) 1px, transparent 1px);
    background-image:radial-gradient(rgba(255,255,255,.05) 1px, transparent 1px);
    background-size:24px 24px;pointer-events:none;
  }
  .hero-left{-webkit-flex:1.15;flex:1.15;position:relative;z-index:1;}
  .hero-right{-webkit-flex:.9;flex:.9;position:relative;z-index:1;display:-webkit-box;display:-webkit-flex;display:flex;-webkit-flex-direction:column;flex-direction:column;gap:.85rem;}

  .hero-eyebrow{
    display:-webkit-inline-box;display:-webkit-inline-flex;display:inline-flex;
    -webkit-align-items:center;align-items:center;gap:.4rem;
    background:rgba(212,175,55,.1);border:1px solid rgba(212,175,55,.22);
    border-radius:20px;padding:.25rem .8rem;
    font-size:var(--font-xs);font-weight:700;color:var(--gold);
    margin-bottom:var(--space-md);letter-spacing:.6px;text-transform:uppercase;
  }
  .hero-title{
    font-size:var(--font-hero);font-weight:900;line-height:1.08;
    margin-bottom:var(--space-sm);letter-spacing:-.5px;
  }
  .hero-accent{color:var(--gold);}
  .hero-desc{
    font-size:var(--font-md);color:var(--text-muted);
    line-height:1.65;max-width:460px;margin-bottom:var(--space-lg);
  }
  .hero-btns{
    display:-webkit-box;display:-webkit-flex;display:flex;
    gap:.75rem;-webkit-flex-wrap:wrap;flex-wrap:wrap;
    margin-bottom:var(--space-md);
  }
  .hero-btn-primary{
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dark));
    background:linear-gradient(135deg,var(--gold),var(--gold-dark));
    color:var(--navy);border-radius:var(--radius);
    padding:.65rem 1.5rem;font-size:var(--font-md);font-weight:800;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.45rem;
    -webkit-box-shadow:0 6px 20px rgba(212,175,55,.22);box-shadow:0 6px 20px rgba(212,175,55,.22);
    -webkit-transition:all .22s;transition:all .22s;
  }
  .hero-btn-primary:hover{-webkit-transform:translateY(-2px);transform:translateY(-2px);-webkit-box-shadow:0 10px 26px rgba(212,175,55,.35);box-shadow:0 10px 26px rgba(212,175,55,.35);color:var(--navy);}
  .hero-btn-secondary{
    border:2px solid rgba(255,255,255,.18);
    color:rgba(255,255,255,.8);border-radius:var(--radius);
    padding:.63rem 1.3rem;font-size:var(--font-md);font-weight:700;
    -webkit-transition:all .22s;transition:all .22s;background:rgba(255,255,255,.04);
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.45rem;
  }
  .hero-btn-secondary:hover{border-color:rgba(255,255,255,.45);color:#fff;background:rgba(255,255,255,.08);}
  .trust-row{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:1rem;-webkit-flex-wrap:wrap;flex-wrap:wrap;
  }
  .trust-item{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.3rem;
    font-size:var(--font-xs);color:rgba(255,255,255,.45);
  }
  .trust-item i{color:#22c55e;font-size:.65rem;}

  /* ─── ACCESS CARDS ─── */
  .access-card{
    background:rgba(255,255,255,.04);
    border:1px solid rgba(255,255,255,.1);
    border-radius:var(--radius-lg);padding:1.1rem 1.2rem;
    -webkit-transition:all .22s;transition:all .22s;
  }
  .access-card.citizen-card:hover{border-color:rgba(74,123,167,.45);background:rgba(74,123,167,.07);}
  .access-card.police-card:hover{border-color:rgba(212,175,55,.5);background:rgba(212,175,55,.06);}
  .card-head{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.75rem;margin-bottom:.85rem;
  }
  .card-avatar{
    width:44px;height:44px;border-radius:10px;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    font-size:1.1rem;flex-shrink:0;
  }
  .av-citizen{background:rgba(74,123,167,.18);color:var(--light-blue);}
  .av-police{background:rgba(212,175,55,.12);color:var(--gold);}
  .card-title{font-size:var(--font-md);font-weight:800;color:#fff;}
  .card-sub{font-size:var(--font-xs);color:var(--text-muted);margin:.06rem 0 0;}
  .card-benefits{list-style:none;margin-bottom:.85rem;}
  .card-benefits li{
    font-size:var(--font-xs);color:rgba(255,255,255,.58);
    padding:.15rem 0;display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;gap:.4rem;
  }
  .card-benefits li::before{content:'✓';color:#22c55e;font-weight:800;font-size:.65rem;}
  .card-btns{display:-webkit-box;display:-webkit-flex;display:flex;gap:.5rem;}
  .card-btn{
    -webkit-flex:1;flex:1;text-align:center;border-radius:var(--radius-sm);
    padding:.45rem .7rem;font-size:var(--font-xs);font-weight:700;
    -webkit-transition:all .2s;transition:all .2s;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;gap:.3rem;
  }
  .cb-login{background:-webkit-linear-gradient(135deg,#1a3d5c,#4a7ba7);background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:#fff;}
  .cb-login:hover{opacity:.88;color:#fff;}
  .cb-reg{border:1.5px solid #4a7ba7;color:var(--light-blue);background:transparent;}
  .cb-reg:hover{background:rgba(74,123,167,.15);color:var(--light-blue);}
  .pb-login{background:-webkit-linear-gradient(135deg,#8b6914,var(--gold));background:linear-gradient(135deg,#8b6914,var(--gold));color:var(--navy);}
  .pb-login:hover{opacity:.9;color:var(--navy);}
  .pb-reg{border:1.5px solid var(--gold);color:var(--gold);background:transparent;}
  .pb-reg:hover{background:rgba(212,175,55,.12);color:var(--gold);}
  .police-note{font-size:var(--font-xs);color:rgba(255,255,255,.3);text-align:center;margin-top:.5rem;display:-webkit-box;display:-webkit-flex;display:flex;-webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;gap:.3rem;}

  /* ─── STATS ─── */
  .stats{
    background:linear-gradient(90deg,#060f18,#0a1828,#060f18);
    border-top:1px solid rgba(212,175,55,.18);
    border-bottom:1px solid rgba(212,175,55,.18);
    padding:clamp(1rem,2vh,1.5rem) clamp(1.5rem,4vw,4rem);
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-justify-content:space-around;justify-content:space-around;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:.5rem;
  }
  .stat{text-align:center;padding:.75rem 1rem;}
  .stat-n{font-size:clamp(1.4rem,2.5vw,2rem);font-weight:900;color:var(--gold);line-height:1;}
  .stat-l{font-size:var(--font-xs);color:var(--text-muted);margin-top:.3rem;text-transform:uppercase;letter-spacing:.5px;font-weight:600;}

  /* ─── FEATURES ─── */
  .features{
    padding:clamp(2.5rem,5vh,4rem) clamp(1.5rem,4vw,4rem);
    background:linear-gradient(180deg,#0d1f2d 0%,#0a1624 100%);
  }
  .sec-head{text-align:center;margin-bottom:clamp(1.5rem,3vh,2.5rem);}
  .sec-tag{
    display:-webkit-inline-box;display:-webkit-inline-flex;display:inline-flex;
    -webkit-align-items:center;align-items:center;gap:.35rem;
    background:rgba(74,123,167,.1);border:1px solid rgba(74,123,167,.25);
    border-radius:20px;padding:.2rem .75rem;
    font-size:var(--font-xs);font-weight:700;color:var(--light-blue);
    margin-bottom:.7rem;text-transform:uppercase;letter-spacing:.5px;
  }
  .sec-title{font-size:var(--font-xl);font-weight:800;color:#fff;margin-bottom:.5rem;}
  .sec-sub{font-size:var(--font-sm);color:var(--text-muted);max-width:500px;margin:0 auto;line-height:1.6;}
  .feat-grid{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:1rem;
    -webkit-justify-content:center;justify-content:center;
  }
  .feat-card{
    background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.07);
    border-radius:var(--radius);padding:1.3rem;
    -webkit-flex:1 1 260px;flex:1 1 260px;max-width:340px;
    -webkit-transition:all .22s;transition:all .22s;
  }
  .feat-card:hover{border-color:rgba(74,123,167,.35);background:rgba(74,123,167,.06);-webkit-transform:translateY(-3px);transform:translateY(-3px);}
  .feat-ico{
    width:46px;height:46px;border-radius:10px;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    font-size:1.15rem;margin-bottom:.9rem;
  }
  .feat-name{font-size:var(--font-md);font-weight:700;color:#fff;margin-bottom:.35rem;}
  .feat-desc{font-size:var(--font-sm);color:var(--text-muted);line-height:1.55;}

  /* ─── HOW IT WORKS ─── */
  .how{
    padding:clamp(2.5rem,5vh,4rem) clamp(1.5rem,4vw,4rem);
    background:#0a1828;
  }
  .steps{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-justify-content:center;justify-content:center;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:1.5rem 2.5rem;
    margin-top:clamp(1rem,2vh,2rem);
  }
  .step{
    text-align:center;-webkit-flex:1 1 200px;flex:1 1 200px;max-width:260px;
  }
  .step-num{
    width:50px;height:50px;border-radius:50%;
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dark));
    background:linear-gradient(135deg,var(--gold),var(--gold-dark));
    color:var(--navy);font-size:1.15rem;font-weight:900;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    margin:0 auto .9rem;
  }
  .step-title{font-size:var(--font-md);font-weight:700;color:#fff;margin-bottom:.4rem;}
  .step-desc{font-size:var(--font-sm);color:var(--text-muted);line-height:1.55;}

  /* ─── FOOTER ─── */
  .footer{
    background:#060f18;
    border-top:1px solid rgba(255,255,255,.06);
    padding:1.75rem clamp(1.5rem,4vw,4rem) 1.2rem;
  }
  .footer-inner{
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:flex-start;align-items:flex-start;
    -webkit-justify-content:space-between;justify-content:space-between;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:1.25rem;
    margin-bottom:1.25rem;
  }
  .footer-brand{display:-webkit-box;display:-webkit-flex;display:flex;-webkit-align-items:center;align-items:center;gap:.5rem;margin-bottom:.5rem;}
  .footer-brand-ico{
    width:30px;height:30px;
    background:-webkit-linear-gradient(135deg,var(--gold),var(--gold-dark));
    background:linear-gradient(135deg,var(--gold),var(--gold-dark));
    border-radius:7px;display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;-webkit-justify-content:center;justify-content:center;
    font-size:.75rem;color:var(--navy);
  }
  .footer-brand-name{font-size:var(--font-md);font-weight:800;color:#fff;}
  .footer-desc{font-size:var(--font-xs);color:rgba(255,255,255,.38);line-height:1.65;max-width:240px;margin-bottom:.85rem;}
  .footer-emerg{
    background:rgba(239,68,68,.07);border:1px solid rgba(239,68,68,.18);
    border-radius:var(--radius-sm);padding:.5rem .75rem;font-size:var(--font-xs);color:#fca5a5;
  }
  .footer-emerg strong{display:block;color:#f87171;margin-bottom:.15rem;}
  .footer-bottom{
    border-top:1px solid rgba(255,255,255,.06);padding-top:1rem;
    display:-webkit-box;display:-webkit-flex;display:flex;
    -webkit-align-items:center;align-items:center;
    -webkit-justify-content:space-between;justify-content:space-between;
    -webkit-flex-wrap:wrap;flex-wrap:wrap;gap:.5rem;
    font-size:var(--font-xs);color:rgba(255,255,255,.28);
  }

  /* ─── RESPONSIVE ─── */
  @media(max-width:900px){
    .hero{-webkit-flex-direction:column;flex-direction:column;min-height:auto;padding:2rem 1.5rem;}
    .hero-left,.hero-right{-webkit-flex:none;flex:none;width:100%;}
    .hero-dots{display:none;}
    .nav{padding:.65rem 1.2rem;}
    .features,.how{padding:2.5rem 1.5rem;}
    .footer{padding:1.5rem 1.5rem 1rem;}
    .gov-banner{padding:.35rem 1rem;}
  }
  @media(max-width:600px){
    .hero-btns{-webkit-flex-direction:column;flex-direction:column;}
    .hero-btn-primary,.hero-btn-secondary{-webkit-justify-content:center;justify-content:center;}
    .trust-row{display:none;}
    .stats{-webkit-justify-content:flex-start;justify-content:flex-start;}
    .gov-banner span:not(.gov-title):not(.gov-secure){display:none;}
  }
  </style>
</head>
<body>

<!-- ─── GOV BANNER ─── -->
<div class="gov-banner">
  <img src="{% static 'images/police-badge.svg' %}" alt="Emblem">
  <div>
    <span class="gov-title">GOVERNMENT OF INDIA</span>
    <span style="margin-left:.4rem;">— Ministry of Home Affairs | National Crime Intelligence Portal</span>
  </div>
  <div class="gov-secure"><i class="fas fa-lock"></i> Secure</div>
</div>

<!-- ─── NAVBAR ─── -->
<nav class="nav">
  <a href="/" class="nav-brand">
    <div class="nav-icon"><i class="fas fa-shield-alt"></i></div>
    <div class="nav-name">Smart <span>Crime</span> System</div>
  </a>
  <div class="nav-ctas">
    <a href="{% url 'dashboard:citizen_login' %}" class="nav-btn nav-btn-outline"><i class="fas fa-user"></i> Citizen</a>
    <a href="{% url 'dashboard:police_login' %}" class="nav-btn nav-btn-solid"><i class="fas fa-shield-alt"></i> Officer</a>
  </div>
</nav>

<!-- ─── TICKER ─── -->
<div class="ticker" aria-hidden="true">
  <div class="ticker-track">
    <span class="ticker-item"><i class="fas fa-exclamation-circle"></i> National Helpline 112 — Available 24/7</span>
    <span class="ticker-item"><i class="fas fa-shield-alt"></i> All crime reports are encrypted and confidential</span>
    <span class="ticker-item"><i class="fas fa-bell"></i> Citizens can track report status in real-time</span>
    <span class="ticker-item"><i class="fas fa-map-marker-alt"></i> 29 cities monitored under the national grid</span>
    <span class="ticker-item"><i class="fas fa-robot"></i> AI-powered crime prediction updated daily</span>
    <span class="ticker-item"><i class="fas fa-exclamation-circle"></i> National Helpline 112 — Available 24/7</span>
    <span class="ticker-item"><i class="fas fa-shield-alt"></i> All crime reports are encrypted and confidential</span>
    <span class="ticker-item"><i class="fas fa-bell"></i> Citizens can track report status in real-time</span>
    <span class="ticker-item"><i class="fas fa-map-marker-alt"></i> 29 cities monitored under the national grid</span>
    <span class="ticker-item"><i class="fas fa-robot"></i> AI-powered crime prediction updated daily</span>
  </div>
</div>

<!-- ─── HERO ─── -->
<section class="hero">
  <div class="hero-dots"></div>

  <div class="hero-left">
    <div class="hero-eyebrow"><i class="fas fa-shield-alt"></i> National Crime Intelligence Grid</div>
    <h1 class="hero-title">Safer India,<br><span class="hero-accent">Smarter Policing</span></h1>
    <p class="hero-desc">India's AI-powered crime reporting, analysis and intelligence platform — bridging citizens and law enforcement for a safer tomorrow.</p>
    <div class="hero-btns">
      <a href="{% url 'dashboard:citizen_signup' %}" class="hero-btn-primary"><i class="fas fa-user-plus"></i> Register as Citizen</a>
      <a href="#features" class="hero-btn-secondary"><i class="fas fa-compass"></i> Explore Features</a>
    </div>
    <div class="trust-row">
      <span class="trust-item"><i class="fas fa-check-circle"></i> Govt. Verified</span>
      <span class="trust-item"><i class="fas fa-check-circle"></i> End-to-End Encrypted</span>
      <span class="trust-item"><i class="fas fa-check-circle"></i> 40,000+ Incidents Tracked</span>
      <span class="trust-item"><i class="fas fa-check-circle"></i> 24/7 Active</span>
    </div>
  </div>

  <div class="hero-right">
    <!-- Citizen Card -->
    <div class="access-card citizen-card">
      <div class="card-head">
        <div class="card-avatar av-citizen"><i class="fas fa-user"></i></div>
        <div>
          <div class="card-title">Local Citizen Portal</div>
          <div class="card-sub">For residents &amp; the public</div>
        </div>
      </div>
      <ul class="card-benefits">
        <li>File crime reports online with evidence</li>
        <li>Track complaint status in real-time</li>
        <li>Get officer update notifications</li>
        <li>Find police stations near report area</li>
      </ul>
      <div class="card-btns">
        <a href="{% url 'dashboard:citizen_login' %}" class="card-btn cb-login"><i class="fas fa-sign-in-alt"></i> Sign In</a>
        <a href="{% url 'dashboard:citizen_signup' %}" class="card-btn cb-reg"><i class="fas fa-user-plus"></i> Register</a>
      </div>
    </div>

    <!-- Police Card -->
    <div class="access-card police-card">
      <div class="card-head">
        <div class="card-avatar av-police"><i class="fas fa-user-shield"></i></div>
        <div>
          <div class="card-title">Police Officer Portal</div>
          <div class="card-sub">For authorized law enforcement</div>
        </div>
      </div>
      <ul class="card-benefits">
        <li>Manage &amp; update crime reports</li>
        <li>Access AI-powered crime predictions</li>
        <li>View patrol optimization routes</li>
        <li>Real-time analytics dashboard</li>
      </ul>
      <div class="card-btns">
        <a href="{% url 'dashboard:police_login' %}" class="card-btn pb-login"><i class="fas fa-sign-in-alt"></i> Officer Login</a>
        <a href="{% url 'dashboard:police_signup' %}" class="card-btn pb-reg"><i class="fas fa-id-badge"></i> Register</a>
      </div>
      <div class="police-note"><i class="fas fa-lock"></i> Pre-authorized officers only</div>
    </div>
  </div>
</section>

<!-- ─── STATS ─── -->
<div class="stats">
  <div class="stat"><div class="stat-n">40,160+</div><div class="stat-l">Incidents Tracked</div></div>
  <div class="stat"><div class="stat-n">29</div><div class="stat-l">Cities Monitored</div></div>
  <div class="stat"><div class="stat-n">24/7</div><div class="stat-l">System Uptime</div></div>
  <div class="stat"><div class="stat-n">98%</div><div class="stat-l">Resolution Rate</div></div>
</div>

<!-- ─── FEATURES ─── -->
<section class="features" id="features">
  <div class="sec-head">
    <div class="sec-tag"><i class="fas fa-star"></i> Platform Capabilities</div>
    <h2 class="sec-title">Everything You Need for Crime Intelligence</h2>
    <p class="sec-sub">Comprehensive tools powered by AI and real-time data — accessible after login.</p>
  </div>
  <div class="feat-grid">
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(239,68,68,.11);color:#ef4444;"><i class="fas fa-map-marked-alt"></i></div>
      <div class="feat-name">🗺️ Crime Heatmap</div>
      <div class="feat-desc">Interactive geographic visualization of crime hotspots across 29 cities using Folium-powered maps.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(212,175,55,.1);color:var(--gold);"><i class="fas fa-chart-line"></i></div>
      <div class="feat-name">📈 Predictive Analysis</div>
      <div class="feat-desc">AI-driven year-over-year crime trend forecasting using historical data to help allocate resources proactively.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(74,123,167,.12);color:var(--light-blue);"><i class="fas fa-route"></i></div>
      <div class="feat-name">🚔 Patrol Optimizer</div>
      <div class="feat-desc">Graph-based route optimization using NetworkX to calculate the most efficient patrol paths through high-risk zones.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(34,197,94,.09);color:#22c55e;"><i class="fas fa-bell"></i></div>
      <div class="feat-name">🔔 Real-time Notifications</div>
      <div class="feat-desc">Citizens receive instant updates when officers change report status with detailed investigation notes.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(168,85,247,.09);color:#a855f7;"><i class="fas fa-building"></i></div>
      <div class="feat-name">🏛️ Police Station Finder</div>
      <div class="feat-desc">Locate nearby police stations with contacts, SHO details, and Google Maps — filtered to your report area.</div>
    </div>
    <div class="feat-card">
      <div class="feat-ico" style="background:rgba(245,158,11,.09);color:#f59e0b;"><i class="fas fa-robot"></i></div>
      <div class="feat-name">🤖 CrimeBot AI</div>
      <div class="feat-desc">Intelligent chatbot providing crime statistics, city rankings, safety tips and 24/7 navigation assistance.</div>
    </div>
  </div>
</section>

<!-- ─── HOW IT WORKS ─── -->
<section class="how">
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
      <div class="step-desc">Fill in the crime details — type, location, date, description. You'll get a reference number instantly.</div>
    </div>
    <div class="step">
      <div class="step-num">3</div>
      <div class="step-title">Track &amp; Get Updates</div>
      <div class="step-desc">Track your case from the dashboard. Officers update the status and you receive notifications every step.</div>
    </div>
  </div>
</section>

<!-- ─── FOOTER ─── -->
<footer class="footer">
  <div class="footer-inner">
    <div>
      <div class="footer-brand">
        <div class="footer-brand-ico"><i class="fas fa-shield-alt"></i></div>
        <div class="footer-brand-name">Smart Crime System</div>
      </div>
      <p class="footer-desc">India's National Crime Intelligence &amp; Analytics Platform — powered by AI and secured by the Government of India.</p>
      <div class="footer-emerg">
        <strong><i class="fas fa-phone-alt"></i> Emergency Numbers</strong>
        Police: 100 &nbsp;|&nbsp; Ambulance: 108 &nbsp;|&nbsp; National: 112
      </div>
    </div>
  </div>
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
print('Changes: removed Crime Map/Police Station nav links (require login), removed 3-col footer, full cross-Chrome responsive CSS with clamp(), webkit prefixes, flexbox fallbacks')
