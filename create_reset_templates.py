"""Create all 4 password reset templates + email template + subject file + sent_emails dir."""
import os

TEMPLATES_DIR = 'dashboard/templates/registration'
os.makedirs('sent_emails', exist_ok=True)
print('Created sent_emails/ directory')

# ── Shared CSS for all reset pages ──
RESET_CSS = """
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
body{font-family:'Inter',sans-serif;background:linear-gradient(135deg,#0d1f2d 0%,#1a3d5c 100%);min-height:100vh;display:flex;align-items:center;justify-content:center;padding:1.5rem;}
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
a{text-decoration:none;}
.wrapper{width:100%;max-width:440px;}
.brand{display:flex;align-items:center;gap:.55rem;margin-bottom:1.5rem;justify-content:center;}
.brand-ico{width:36px;height:36px;background:linear-gradient(135deg,#d4af37,#8b6914);border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:.9rem;color:#0d1f2d;}
.brand-name{font-size:1rem;font-weight:800;color:#fff;}
.brand-name span{color:#d4af37;}
.card{background:#fff;border-radius:18px;padding:2.25rem;box-shadow:0 20px 60px rgba(0,0,0,.25);}
.card-icon{width:62px;height:62px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.45rem;margin:0 auto 1.1rem;}
.icon-blue{background:rgba(74,123,167,.12);color:#1a3d5c;}
.icon-green{background:rgba(34,197,94,.1);color:#16a34a;}
.icon-gold{background:rgba(212,175,55,.12);color:#8b6914;}
.card h2{text-align:center;font-size:1.3rem;font-weight:800;color:#0d1f2d;margin-bottom:.35rem;}
.card .sub{text-align:center;font-size:.82rem;color:#8896a0;margin-bottom:1.4rem;line-height:1.55;}
.form-group{margin-bottom:1rem;}
.form-group label{display:block;font-size:.8rem;font-weight:600;color:#0d1f2d;margin-bottom:.3rem;}
.form-group input{width:100%;border:1.5px solid #dde3ea;border-radius:9px;padding:.58rem .8rem;font-size:.88rem;transition:border-color .2s;outline:none;font-family:inherit;}
.form-group input:focus{border-color:#d4af37;box-shadow:0 0 0 3px rgba(212,175,55,.12);}
.btn{width:100%;padding:.7rem;border:none;border-radius:9px;font-size:.92rem;font-weight:700;cursor:pointer;transition:all .22s;display:flex;align-items:center;justify-content:center;gap:.45rem;font-family:inherit;}
.btn-primary{background:linear-gradient(135deg,#1a3d5c,#4a7ba7);color:#fff;}
.btn-primary:hover{opacity:.9;transform:translateY(-1px);}
.btn-gold{background:linear-gradient(135deg,#8b6914,#d4af37);color:#fff;}
.btn-gold:hover{opacity:.9;transform:translateY(-1px);}
.divider{display:flex;align-items:center;gap:.65rem;margin:1.1rem 0;color:#ccc;font-size:.73rem;}
.divider::before,.divider::after{content:'';flex:1;height:1px;background:#e8edf2;}
.link-row{text-align:center;font-size:.8rem;color:#8896a0;}
.link-row a{color:#1a3d5c;font-weight:700;}
.link-row a:hover{color:#d4af37;}
.info-box{background:#f0f7ff;border:1px solid #b8d4f0;border-radius:9px;padding:.85rem 1rem;font-size:.8rem;color:#1a3d5c;line-height:1.6;margin-bottom:1.2rem;}
.info-box i{color:#4a7ba7;margin-right:.3rem;}
.success-box{background:#f0fdf4;border:1px solid #bbf7d0;border-radius:9px;padding:.85rem 1rem;font-size:.82rem;color:#166534;line-height:1.6;margin-bottom:1.2rem;text-align:center;}
.err-box{background:#fef2f2;border:1px solid #fecaca;border-radius:9px;padding:.7rem 1rem;font-size:.8rem;color:#991b1b;margin-bottom:1rem;}
</style>
"""

# ── 1. password_reset_form.html ──
FORM = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Forgot Password — Smart Crime System</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
""" + RESET_CSS + """
</head>
<body>
<div class="wrapper">
  <div class="brand">
    <div class="brand-ico"><i class="fas fa-shield-alt"></i></div>
    <div class="brand-name">Smart <span>Crime</span> System</div>
  </div>
  <div class="card">
    <div class="card-icon icon-blue"><i class="fas fa-envelope"></i></div>
    <h2>Forgot Password?</h2>
    <p class="sub">Enter the email address linked to your account and we'll send you a reset link.</p>

    <div class="info-box"><i class="fas fa-info-circle"></i>Works for both Citizen and Officer accounts. Enter your registered email.</div>

    <form method="post">
      {% csrf_token %}
      {% if form.errors %}
      <div class="err-box"><i class="fas fa-exclamation-circle"></i> {{ form.email.errors|join:", " }}</div>
      {% endif %}
      <div class="form-group">
        <label for="id_email"><i class="fas fa-at" style="color:#8b6914;font-size:.75rem;margin-right:.25rem;"></i>Email Address</label>
        <input type="email" name="email" id="id_email" placeholder="your@email.com" required autofocus>
      </div>
      <button type="submit" class="btn btn-primary"><i class="fas fa-paper-plane"></i> Send Reset Link</button>
    </form>

    <div class="divider">OR</div>
    <div class="link-row">
      <a href="/citizen/login/"><i class="fas fa-user"></i> Citizen Login</a>
      &nbsp;&nbsp;·&nbsp;&nbsp;
      <a href="/police/login/"><i class="fas fa-shield-alt"></i> Officer Login</a>
    </div>
  </div>
</div>
</body></html>
"""

# ── 2. password_reset_done.html ──
DONE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Check Your Email — Smart Crime System</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
""" + RESET_CSS + """
</head>
<body>
<div class="wrapper">
  <div class="brand">
    <div class="brand-ico"><i class="fas fa-shield-alt"></i></div>
    <div class="brand-name">Smart <span>Crime</span> System</div>
  </div>
  <div class="card">
    <div class="card-icon icon-green"><i class="fas fa-envelope-circle-check"></i></div>
    <h2>Check Your Email</h2>
    <p class="sub">If an account with that email exists, we've sent a password reset link. Please check your inbox — and spam folder just in case.</p>

    <div class="success-box">
      <i class="fas fa-check-circle"></i> Reset link sent! The link is valid for <strong>24 hours</strong>.
    </div>

    <div class="info-box">
      <i class="fas fa-lightbulb"></i>
      <strong>For developers:</strong> The email is saved to the <code>sent_emails/</code> folder in the project. Open the latest file there to get the reset link.
    </div>

    <a href="/" class="btn btn-primary" style="text-decoration:none;"><i class="fas fa-home"></i> Back to Home</a>
    <div class="divider">OR</div>
    <div class="link-row">
      Didn't receive it? <a href="/forgot-password/">Try again</a>
    </div>
  </div>
</div>
</body></html>
"""

# ── 3. password_reset_confirm.html ──
CONFIRM = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Set New Password — Smart Crime System</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
""" + RESET_CSS + """
<style>
.pw-wrap{position:relative;}
.pw-wrap input{padding-right:40px;}
.pw-toggle{position:absolute;right:11px;top:50%;transform:translateY(-50%);background:none;border:none;cursor:pointer;color:#9aa5b8;font-size:.82rem;}
.pw-toggle:hover{color:#1a3d5c;}
.strength-bar{height:4px;border-radius:4px;background:#e8edf2;margin-top:.35rem;overflow:hidden;}
.strength-fill{height:100%;border-radius:4px;transition:width .3s,background .3s;width:0;}
.strength-label{font-size:.7rem;color:#9aa5b8;margin-top:.25rem;text-align:right;}
</style>
</head>
<body>
<div class="wrapper">
  <div class="brand">
    <div class="brand-ico"><i class="fas fa-shield-alt"></i></div>
    <div class="brand-name">Smart <span>Crime</span> System</div>
  </div>
  <div class="card">
    {% if validlink %}
    <div class="card-icon icon-gold"><i class="fas fa-key"></i></div>
    <h2>Set New Password</h2>
    <p class="sub">Choose a strong, unique password for your account.</p>

    <form method="post">
      {% csrf_token %}
      {% if form.errors %}
      <div class="err-box"><i class="fas fa-exclamation-circle"></i>
        {% for field in form %}{% for err in field.errors %}{{ err }} {% endfor %}{% endfor %}
        {% for err in form.non_field_errors %}{{ err }} {% endfor %}
      </div>
      {% endif %}

      <div class="form-group">
        <label><i class="fas fa-lock" style="color:#8b6914;font-size:.72rem;margin-right:.25rem;"></i>New Password</label>
        <div class="pw-wrap">
          <input type="password" name="new_password1" id="pw1" placeholder="Min. 8 characters" required autocomplete="new-password">
          <button type="button" class="pw-toggle" onclick="togglePw('pw1',this)"><i class="fas fa-eye"></i></button>
        </div>
        <div class="strength-bar"><div class="strength-fill" id="sf"></div></div>
        <div class="strength-label" id="sl">Enter password</div>
      </div>

      <div class="form-group">
        <label><i class="fas fa-lock" style="color:#8b6914;font-size:.72rem;margin-right:.25rem;"></i>Confirm New Password</label>
        <div class="pw-wrap">
          <input type="password" name="new_password2" id="pw2" placeholder="Repeat password" required autocomplete="new-password">
          <button type="button" class="pw-toggle" onclick="togglePw('pw2',this)"><i class="fas fa-eye"></i></button>
        </div>
      </div>

      <button type="submit" class="btn btn-gold"><i class="fas fa-check-circle"></i> Set New Password</button>
    </form>

    {% else %}
    <div class="card-icon" style="background:rgba(239,68,68,.1);color:#dc2626;"><i class="fas fa-triangle-exclamation"></i></div>
    <h2>Link Expired</h2>
    <p class="sub">This password reset link is invalid or has already been used. Links expire after 24 hours.</p>
    <a href="/forgot-password/" class="btn btn-primary" style="text-decoration:none;"><i class="fas fa-redo"></i> Request New Link</a>
    {% endif %}
  </div>
</div>
<script>
function togglePw(id,btn){
  const i=document.getElementById(id);
  i.type=i.type==='password'?'text':'password';
  btn.innerHTML=i.type==='password'?'<i class="fas fa-eye"></i>':'<i class="fas fa-eye-slash"></i>';
}
function pwStrength(v){
  let s=0,l='Too short',c='#ef4444';
  if(v.length>=8)s+=25;
  if(/[A-Z]/.test(v))s+=25;
  if(/[0-9]/.test(v))s+=25;
  if(/[^A-Za-z0-9]/.test(v))s+=25;
  if(s===100){l='Strong';c='#22c55e';}
  else if(s>=50){l='Moderate';c='#f59e0b';}
  else if(s>=25){l='Weak';c='#ef4444';}
  else{l='Too short';c='#ef4444';}
  document.getElementById('sf').style.width=s+'%';
  document.getElementById('sf').style.background=c;
  document.getElementById('sl').textContent=v.length?l:'Enter password';
}
document.getElementById('pw1').addEventListener('input',function(){pwStrength(this.value);});
</script>
</body></html>
"""

# ── 4. password_reset_complete.html ──
COMPLETE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Password Reset Successful — Smart Crime System</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
""" + RESET_CSS + """
</head>
<body>
<div class="wrapper">
  <div class="brand">
    <div class="brand-ico"><i class="fas fa-shield-alt"></i></div>
    <div class="brand-name">Smart <span>Crime</span> System</div>
  </div>
  <div class="card">
    <div class="card-icon icon-green"><i class="fas fa-circle-check"></i></div>
    <h2>Password Reset!</h2>
    <p class="sub">Your password has been updated successfully. You can now log in with your new password.</p>
    <div class="success-box"><i class="fas fa-shield-check"></i> Account secured with new password.</div>
    <div style="display:flex;gap:.65rem;">
      <a href="/citizen/login/" class="btn btn-primary" style="text-decoration:none;"><i class="fas fa-user"></i> Citizen Login</a>
      <a href="/police/login/" class="btn btn-gold" style="text-decoration:none;"><i class="fas fa-shield-alt"></i> Officer Login</a>
    </div>
  </div>
</div>
</body></html>
"""

# ── 5. Email body template ──
EMAIL_BODY = """Smart Crime System — Password Reset Request
===========================================

Hi,

We received a request to reset the password for your Smart Crime System account.

Click the link below to set a new password:

{{ protocol }}://{{ domain }}{% url 'dashboard:password_reset_confirm' uidb64=uid token=token %}

This link is valid for 24 hours.

If you didn't request this, you can safely ignore this email. Your password will remain unchanged.

—
Smart Crime System | Government of India
Ministry of Home Affairs — National Crime Intelligence Portal
"""

# ── 6. Subject line ──
SUBJECT = "Reset your Smart Crime System password"

# Write all files
files = {
    f'{TEMPLATES_DIR}/password_reset_form.html': FORM,
    f'{TEMPLATES_DIR}/password_reset_done.html': DONE,
    f'{TEMPLATES_DIR}/password_reset_confirm.html': CONFIRM,
    f'{TEMPLATES_DIR}/password_reset_complete.html': COMPLETE,
    f'{TEMPLATES_DIR}/password_reset_email.html': EMAIL_BODY,
    f'{TEMPLATES_DIR}/password_reset_subject.txt': SUBJECT,
}

for path, content in files.items():
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Written: {path}')

print('\nAll password reset files created!')
