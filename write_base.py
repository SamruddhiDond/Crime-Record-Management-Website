#!/usr/bin/env python3
"""Script to write a clean base.html template."""
import os

BASE_HTML = r"""{% load static %}
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Smart Crime System</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{% static 'css/style.css' %}">
  {% block extra_head %}{% endblock %}
</head>
<body>

  <!-- Government Top Banner -->
  <div class="gov-top-banner">
    <div class="gov-banner-inner">
      <div class="gov-banner-left">
        <div class="gov-banner-text">
          <span class="gov-banner-title">GOVERNMENT OF INDIA</span>
          <span class="gov-banner-sub">Ministry of Home Affairs | National Crime Intelligence Portal</span>
        </div>
      </div>
      <div class="gov-banner-right">
        <span class="gov-secure-tag"><i class="fas fa-lock"></i> Secure Portal</span>
      </div>
    </div>
  </div>

  <!-- Navbar -->
  <nav class="gov-navbar navbar navbar-expand-lg">
    <div class="container-fluid">
      <a class="navbar-brand gov-brand" href="{% url 'dashboard:landing' %}">
        <i class="fas fa-shield-alt"></i> Smart Crime System
      </a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav me-auto">
          {% if user.is_authenticated %}
          <li class="nav-item"><a class="nav-link" href="{% url 'dashboard:index' %}"><i class="fas fa-th-large"></i> Dashboard</a></li>
          <li class="nav-item"><a class="nav-link" href="{% url 'dashboard:heatmap' %}"><i class="fas fa-map"></i> Heatmap</a></li>
          <li class="nav-item"><a class="nav-link" href="{% url 'dashboard:prediction' %}"><i class="fas fa-chart-bar"></i> Prediction</a></li>
          <li class="nav-item"><a class="nav-link" href="{% url 'dashboard:patrol' %}"><i class="fas fa-route"></i> Patrol</a></li>
          <li class="nav-item"><a class="nav-link" href="{% url 'dashboard:ranking' %}"><i class="fas fa-trophy"></i> Risk Ranking</a></li>
          {% endif %}
        </ul>
        <ul class="navbar-nav ms-auto align-items-center">
          {% if user.is_authenticated %}
          <li class="nav-item me-2">
            {% if user.profile.role == 'police' %}
            <span class="nav-role-badge police"><i class="fas fa-user-shield"></i> Officer</span>
            {% else %}
            <span class="nav-role-badge citizen"><i class="fas fa-user"></i> Citizen</span>
            {% endif %}
          </li>
          <li class="nav-item dropdown">
            <a class="nav-link dropdown-toggle nav-user" href="#" id="userDropdown" role="button" data-bs-toggle="dropdown">
              <div class="nav-avatar">{{ user.username|slice:":1"|upper }}</div>
              {{ user.first_name|default:user.username }}
            </a>
            <ul class="dropdown-menu dropdown-menu-end gov-dropdown" aria-labelledby="userDropdown">
              <li><span class="dropdown-header">{{ user.username }}</span></li>
              <li><hr class="dropdown-divider"></li>
              <li><a class="dropdown-item" href="{% url 'dashboard:logout' %}"><i class="fas fa-sign-out-alt"></i> Logout</a></li>
            </ul>
          </li>
          {% else %}
          <li class="nav-item"><a class="nav-link" href="{% url 'dashboard:landing' %}"><i class="fas fa-sign-in-alt"></i> Login</a></li>
          {% endif %}
        </ul>
      </div>
    </div>
  </nav>

  <!-- Main Content -->
  <main class="gov-main container">
    {% if messages %}
    {% for message in messages %}
    <div class="alert alert-{% if message.tags == 'error' %}danger{% else %}{{ message.tags|default:'info' }}{% endif %} alert-dismissible fade show gov-alert">
      {% if message.tags == 'success' %}<i class="fas fa-check-circle"></i>{% else %}<i class="fas fa-info-circle"></i>{% endif %}
      {{ message }}
      <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    </div>
    {% endfor %}
    {% endif %}
    {% block content %}{% endblock %}
  </main>

  <!-- Footer -->
  <footer class="gov-footer">
    <div class="container-fluid">
      <div class="gov-footer-inner">
        <span><i class="fas fa-shield-alt"></i> Smart Crime System</span>
        <span class="gov-footer-right"><i class="fas fa-lock"></i> Secured | Emergency: <strong>100</strong></span>
      </div>
    </div>
  </footer>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>

  <!-- Chatbot Widget -->
  <div id="chatbot-widget">
    <div id="chatbot-window">
      <div id="chatbot-header">
        <div class="bot-avatar"><i class="fas fa-shield-alt"></i></div>
        <div class="bot-info"><h6>CrimeBot AI</h6><span>&#128994; Online</span></div>
        <button id="chatbot-close" title="Close">&#10005;</button>
      </div>
      <div id="chatbot-messages">
        <div class="chat-msg bot">
          Hello {% if user.is_authenticated %}<strong>{{ user.first_name|default:user.username }}</strong>{% endif %}! I am <strong>CrimeBot AI</strong> — your crime analytics assistant.<br><br>Ask me about crime stats, heatmaps, patrol routes, or type <strong>help</strong>!
        </div>
      </div>
      <div id="chatbot-suggestions">
        <button class="suggestion-chip" onclick="sendSuggestion('Crime statistics')">&#128202; Stats</button>
        <button class="suggestion-chip" onclick="sendSuggestion('Top risky cities')">&#127970; Cities</button>
        <button class="suggestion-chip" onclick="sendSuggestion('Emergency numbers')">&#128680; Emergency</button>
        <button class="suggestion-chip" onclick="sendSuggestion('help')">&#10067; Help</button>
      </div>
      <div id="chatbot-input-area">
        <input type="text" id="chatbot-input" placeholder="Ask me anything..." autocomplete="off" maxlength="300">
        <button id="chatbot-send" title="Send"><i class="fas fa-paper-plane"></i></button>
      </div>
    </div>
    <button id="chatbot-toggle" title="CrimeBot AI">
      <i class="fas fa-robot"></i>
      <span class="chat-badge" id="chat-badge">1</span>
    </button>
  </div>

  <style>
    #chatbot-widget{position:fixed;bottom:24px;right:24px;z-index:9999;font-family:inherit;}
    #chatbot-toggle{width:56px;height:56px;border-radius:50%;background:linear-gradient(135deg,#1a3d5c,#4a7ba7);border:none;cursor:pointer;box-shadow:0 4px 18px rgba(26,61,92,.5);display:flex;align-items:center;justify-content:center;font-size:1.3rem;color:white;transition:transform .3s;position:relative;}
    #chatbot-toggle:hover{transform:scale(1.1);}
    .chat-badge{position:absolute;top:-3px;right:-3px;background:#d4af37;color:#0d1f2d;border-radius:50%;width:18px;height:18px;font-size:.6rem;font-weight:700;display:flex;align-items:center;justify-content:center;border:2px solid white;}
    #chatbot-window{display:none;flex-direction:column;width:340px;max-height:480px;background:#fff;border-radius:16px;box-shadow:0 10px 36px rgba(0,0,0,.2);overflow:hidden;margin-bottom:10px;border:1px solid rgba(26,61,92,.1);}
    #chatbot-header{background:linear-gradient(90deg,#0d1f2d,#1a3d5c);color:white;padding:12px 14px;display:flex;align-items:center;gap:10px;border-bottom:3px solid #d4af37;flex-shrink:0;}
    .bot-avatar{width:36px;height:36px;border-radius:50%;background:rgba(212,175,55,.2);border:2px solid #d4af37;display:flex;align-items:center;justify-content:center;font-size:1rem;flex-shrink:0;}
    .bot-info h6{margin:0;font-size:.9rem;font-weight:700;} .bot-info span{font-size:.7rem;opacity:.8;}
    #chatbot-close{margin-left:auto;background:none;border:1px solid rgba(255,255,255,.3);color:white;font-size:.85rem;cursor:pointer;border-radius:4px;padding:2px 7px;}
    #chatbot-close:hover{background:rgba(255,255,255,.15);}
    #chatbot-messages{flex:1;overflow-y:auto;padding:12px;background:#f7f9fc;display:flex;flex-direction:column;gap:8px;min-height:0;}
    .chat-msg{max-width:84%;padding:8px 12px;border-radius:14px;font-size:.85rem;line-height:1.5;word-wrap:break-word;}
    .chat-msg.bot{align-self:flex-start;background:white;border:1px solid #e0e7ef;color:#1a2a3a;border-bottom-left-radius:4px;}
    .chat-msg.user{align-self:flex-end;background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:white;border-bottom-right-radius:4px;}
    .typing-indicator{align-self:flex-start;background:white;border:1px solid #e0e7ef;border-radius:14px;border-bottom-left-radius:4px;padding:9px 12px;display:flex;gap:5px;}
    .typing-dot{width:7px;height:7px;background:#4a7ba7;border-radius:50%;animation:bounce 1.2s infinite;}
    .typing-dot:nth-child(2){animation-delay:.2s;} .typing-dot:nth-child(3){animation-delay:.4s;}
    @keyframes bounce{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-5px)}}
    #chatbot-suggestions{padding:5px 10px 4px;background:#f7f9fc;display:flex;flex-wrap:wrap;gap:4px;flex-shrink:0;border-top:1px solid #edf2f7;}
    .suggestion-chip{background:white;border:1px solid #cbd5e0;color:#1a3d5c;border-radius:20px;padding:3px 9px;font-size:.73rem;cursor:pointer;transition:all .2s;}
    .suggestion-chip:hover{background:#1a3d5c;color:white;border-color:#1a3d5c;}
    #chatbot-input-area{display:flex;padding:9px 11px;gap:8px;border-top:1px solid #edf2f7;background:white;flex-shrink:0;}
    #chatbot-input{flex:1;border:1.5px solid #d1dbe8;border-radius:20px;padding:7px 13px;font-size:.83rem;outline:none;font-family:inherit;}
    #chatbot-input:focus{border-color:#4a7ba7;}
    #chatbot-send{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,#1a3d5c,#4a7ba7);border:none;color:white;cursor:pointer;display:flex;align-items:center;justify-content:center;}
    #chatbot-send:disabled{opacity:.5;}
  </style>

  <script>
    (function() {
      var toggle = document.getElementById('chatbot-toggle');
      var win = document.getElementById('chatbot-window');
      var closeBtn = document.getElementById('chatbot-close');
      var input = document.getElementById('chatbot-input');
      var sendBtn = document.getElementById('chatbot-send');
      var messages = document.getElementById('chatbot-messages');
      var badge = document.getElementById('chat-badge');
      var isOpen = false;

      function openChat() { isOpen = true; win.style.display = 'flex'; badge.style.display = 'none'; input.focus(); messages.scrollTop = messages.scrollHeight; }
      function closeChat() { isOpen = false; win.style.display = 'none'; }

      toggle.addEventListener('click', function() { isOpen ? closeChat() : openChat(); });
      closeBtn.addEventListener('click', closeChat);

      function addMessage(text, sender) {
        var div = document.createElement('div');
        div.className = 'chat-msg ' + sender;
        div.innerHTML = String(text).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/\n/g,'<br>');
        messages.appendChild(div);
        messages.scrollTop = messages.scrollHeight;
      }

      function showTyping() {
        var d = document.createElement('div'); d.className = 'typing-indicator'; d.id = 'typing-ind';
        d.innerHTML = '<div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div>';
        messages.appendChild(d); messages.scrollTop = messages.scrollHeight;
      }
      function removeTyping() { var e = document.getElementById('typing-ind'); if (e) e.remove(); }

      var CHATBOT_URL = "{% url 'dashboard:chatbot' %}";

      function sendMessage(text) {
        if (!text.trim()) return;
        addMessage(text, 'user');
        input.value = ''; sendBtn.disabled = true; showTyping();
        fetch(CHATBOT_URL, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCsrf() },
          body: JSON.stringify({ message: text })
        }).then(function(r) { return r.json(); })
          .then(function(d) { removeTyping(); addMessage(d.reply || 'Sorry, something went wrong.', 'bot'); })
          .catch(function() { removeTyping(); addMessage('Network error. Please try again.', 'bot'); })
          .finally(function() { sendBtn.disabled = false; input.focus(); });
      }

      function sendSuggestion(text) { if (!isOpen) openChat(); sendMessage(text); }
      window.sendSuggestion = sendSuggestion;
      sendBtn.addEventListener('click', function() { sendMessage(input.value); });
      input.addEventListener('keydown', function(e) { if (e.key === 'Enter') { e.preventDefault(); sendMessage(input.value); } });
      function getCsrf() { var m = document.cookie.match(/csrftoken=([^;]+)/); return m ? m[1] : ''; }
    })();
  </script>

</body>
</html>
"""

output_path = os.path.join('dashboard', 'templates', 'base.html')
with open(output_path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(BASE_HTML)
print('base.html written successfully - {} bytes'.format(len(BASE_HTML)))
