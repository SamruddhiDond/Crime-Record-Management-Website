"""
Implement OTP-based password reset:
Step 1: Enter email → generate 6-digit OTP → send email → redirect to OTP page
Step 2: Enter OTP → validate → redirect to set new password
Step 3: Enter new password + confirm → update → success
"""

# ── 1. New custom views to inject into views.py ──────────────────────────────
OTP_VIEWS = '''

# ─── OTP PASSWORD RESET ────────────────────────────────────────────────────────
import random
import time
from django.core.mail import send_mail
from django.contrib.auth.models import User as AuthUser
from django.conf import settings as django_settings

def otp_forgot_password(request):
    """Step 1: User enters email → OTP generated & emailed."""
    error = None
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        # Look up user regardless of whether we reveal existence (security)
        try:
            user = AuthUser.objects.get(email__iexact=email)
            otp = str(random.randint(100000, 999999))
            # Store in session
            request.session['pw_reset_otp'] = otp
            request.session['pw_reset_user_pk'] = user.pk
            request.session['pw_reset_ts'] = int(time.time())
            request.session['pw_reset_verified'] = False
            # Send email
            send_mail(
                subject='Your Smart Crime System password reset OTP',
                message=(
                    f"Hi {user.first_name or user.username},\\n\\n"
                    f"Your one-time password reset code is:\\n\\n"
                    f"  {otp}\\n\\n"
                    f"This code is valid for 30 minutes. Do not share it with anyone.\\n\\n"
                    f"If you didn't request this, ignore this email.\\n\\n"
                    f"— Smart Crime System | Government of India"
                ),
                from_email=getattr(django_settings, 'DEFAULT_FROM_EMAIL', 'noreply@smartcrimesystem.gov.in'),
                recipient_list=[user.email],
                fail_silently=True,
            )
        except AuthUser.DoesNotExist:
            # Don't reveal account existence — still redirect same way
            pass
        return redirect('dashboard:otp_verify')

    return render(request, 'registration/password_reset_form.html', {'error': error})


def otp_verify(request):
    """Step 2: User enters 6-digit OTP."""
    if 'pw_reset_otp' not in request.session:
        return redirect('dashboard:forgot_password')

    error = None
    if request.method == 'POST':
        entered = request.POST.get('otp', '').strip()
        stored = request.session.get('pw_reset_otp', '')
        ts = request.session.get('pw_reset_ts', 0)
        expired = (int(time.time()) - ts) > 1800  # 30 min

        if expired:
            # Clear session
            for k in ('pw_reset_otp', 'pw_reset_user_pk', 'pw_reset_ts', 'pw_reset_verified'):
                request.session.pop(k, None)
            error = 'This OTP has expired. Please request a new one.'
        elif entered != stored:
            error = 'Incorrect OTP. Please try again.'
        else:
            # Mark as verified
            request.session['pw_reset_verified'] = True
            request.session.pop('pw_reset_otp', None)  # Consume OTP
            return redirect('dashboard:otp_set_password')

    return render(request, 'registration/password_reset_otp.html', {'error': error})


def otp_set_password(request):
    """Step 3: OTP verified — user sets new password."""
    if not request.session.get('pw_reset_verified'):
        return redirect('dashboard:forgot_password')

    user_pk = request.session.get('pw_reset_user_pk')
    try:
        user = AuthUser.objects.get(pk=user_pk)
    except (AuthUser.DoesNotExist, TypeError):
        return redirect('dashboard:forgot_password')

    error = None
    if request.method == 'POST':
        pw1 = request.POST.get('new_password1', '')
        pw2 = request.POST.get('new_password2', '')
        if len(pw1) < 8:
            error = 'Password must be at least 8 characters.'
        elif pw1 != pw2:
            error = 'Passwords do not match.'
        else:
            user.set_password(pw1)
            user.save()
            # Clear all reset session keys
            for k in ('pw_reset_otp', 'pw_reset_user_pk', 'pw_reset_ts', 'pw_reset_verified'):
                request.session.pop(k, None)
            return redirect('dashboard:otp_complete')

    return render(request, 'registration/password_reset_confirm.html', {
        'validlink': True,
        'error': error,
    })


def otp_complete(request):
    """Step 4: Password successfully changed."""
    return render(request, 'registration/password_reset_complete.html')
'''

# ── 2. Append OTP views at end of views.py ───────────────────────────────────
with open('dashboard/views.py', 'r', encoding='utf-8') as f:
    views_content = f.read()

if 'otp_forgot_password' not in views_content:
    with open('dashboard/views.py', 'a', encoding='utf-8') as f:
        f.write(OTP_VIEWS)
    print('OTP views added to views.py')
else:
    print('OTP views already present in views.py')

# ── 3. Update urls.py to use custom OTP views ─────────────────────────────────
NEW_URLS = '''from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'dashboard\'

urlpatterns = [
    # Landing (pre-login role selection)
    path(\'\'
, views.landing, name=\'landing\'),

    # Citizen auth
    path(\'citizen/login/\', views.citizen_login, name=\'citizen_login\'),
    path(\'citizen/signup/\', views.citizen_signup, name=\'citizen_signup\'),

    # Police auth
    path(\'police/login/\', views.police_login, name=\'police_login\'),
    path(\'police/signup/\', views.police_signup, name=\'police_signup\'),

    # ── OTP PASSWORD RESET (email OTP, 4-step) ─────────────────────────────
    path(\'forgot-password/\', views.otp_forgot_password, name=\'forgot_password\'),
    path(\'forgot-password/verify-otp/\', views.otp_verify, name=\'otp_verify\'),
    path(\'forgot-password/set-password/\', views.otp_set_password, name=\'otp_set_password\'),
    path(\'forgot-password/complete/\', views.otp_complete, name=\'otp_complete\'),

    # Keep password_reset_confirm name for any references
    path(\'forgot-password/reset/<uidb64>/<token>/\', auth_views.PasswordResetConfirmView.as_view(
        template_name=\'registration/password_reset_confirm.html\',
        success_url=\'/forgot-password/complete/\',
    ), name=\'password_reset_confirm\'),

    # Legacy redirects
    path(\'login/\', views.login_view, name=\'login\'),
    path(\'signup/\', views.signup, name=\'signup\'),
    path(\'logout/\', views.logout_view, name=\'logout\'),

    # Dashboard (role-aware)
    path(\'dashboard/\', views.index, name=\'index\'),

    # Crime reports
    path(\'report/submit/\', views.submit_report, name=\'submit_report\'),
    path(\'report/<int:report_id>/update/\', views.update_report, name=\'update_report\'),

    # Analytics
    path(\'heatmap/\', views.heatmap_view, name=\'heatmap\'),
    path(\'prediction/\', views.prediction_view, name=\'prediction\'),
    path(\'patrol/\', views.patrol_view, name=\'patrol\'),
    path(\'ranking/\', views.ranking_view, name=\'ranking\'),

    # Chatbot
    path(\'chatbot/\', views.chatbot_api, name=\'chatbot\'),

    path(\'stations/\', views.nearby_stations, name=\'nearby_stations\'),

    # Notifications
    path(\'notifications/mark-read/\', views.mark_notifications_read, name=\'mark_notifications_read\'),
]
'''

# Write urls.py cleanly
urls_content = """from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Landing (pre-login role selection)
    path('', views.landing, name='landing'),

    # Citizen auth
    path('citizen/login/', views.citizen_login, name='citizen_login'),
    path('citizen/signup/', views.citizen_signup, name='citizen_signup'),

    # Police auth
    path('police/login/', views.police_login, name='police_login'),
    path('police/signup/', views.police_signup, name='police_signup'),

    # ── OTP PASSWORD RESET (email OTP-based, 4-step) ───────────────────────
    # Step 1: Enter email → OTP sent
    path('forgot-password/', views.otp_forgot_password, name='forgot_password'),
    # Step 2: Enter OTP
    path('forgot-password/verify-otp/', views.otp_verify, name='otp_verify'),
    # Step 3: Enter new password
    path('forgot-password/set-password/', views.otp_set_password, name='otp_set_password'),
    # Step 4: Done
    path('forgot-password/complete/', views.otp_complete, name='otp_complete'),

    # Legacy link-based reset confirm (kept for backwards compat)
    path('forgot-password/reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='registration/password_reset_confirm.html',
        success_url='/forgot-password/complete/',
    ), name='password_reset_confirm'),

    # Legacy auth routes
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard (role-aware)
    path('dashboard/', views.index, name='index'),

    # Crime reports
    path('report/submit/', views.submit_report, name='submit_report'),
    path('report/<int:report_id>/update/', views.update_report, name='update_report'),

    # Analytics
    path('heatmap/', views.heatmap_view, name='heatmap'),
    path('prediction/', views.prediction_view, name='prediction'),
    path('patrol/', views.patrol_view, name='patrol'),
    path('ranking/', views.ranking_view, name='ranking'),

    # Chatbot
    path('chatbot/', views.chatbot_api, name='chatbot'),

    path('stations/', views.nearby_stations, name='nearby_stations'),

    # Notifications
    path('notifications/mark-read/', views.mark_notifications_read, name='mark_notifications_read'),
]
"""

with open('dashboard/urls.py', 'w', encoding='utf-8') as f:
    f.write(urls_content)
print('urls.py updated with OTP routes')

# ── 4. Create the OTP entry template ─────────────────────────────────────────
OTP_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Enter OTP — Smart Crime System</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
body{font-family:'Inter',sans-serif;background:linear-gradient(135deg,#0d1f2d 0%,#1a3d5c 100%);min-height:100vh;display:flex;align-items:center;justify-content:center;padding:1.5rem;}
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
a{text-decoration:none;}
.wrapper{width:100%;max-width:420px;}
.brand{display:flex;align-items:center;gap:.55rem;margin-bottom:1.5rem;justify-content:center;}
.brand-ico{width:36px;height:36px;background:linear-gradient(135deg,#d4af37,#8b6914);border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:.9rem;color:#0d1f2d;}
.brand-name{font-size:1rem;font-weight:800;color:#fff;}
.brand-name span{color:#d4af37;}
.card{background:#fff;border-radius:18px;padding:2.25rem;box-shadow:0 20px 60px rgba(0,0,0,.25);}
.card-icon{width:62px;height:62px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.45rem;margin:0 auto 1.1rem;background:rgba(212,175,55,.1);color:#8b6914;}
.card h2{text-align:center;font-size:1.3rem;font-weight:800;color:#0d1f2d;margin-bottom:.35rem;}
.sub{text-align:center;font-size:.82rem;color:#8896a0;margin-bottom:1.6rem;line-height:1.55;}
.otp-row{display:flex;gap:.55rem;justify-content:center;margin-bottom:1.4rem;}
.otp-row input{
  width:52px;height:58px;border:2px solid #dde3ea;border-radius:10px;
  text-align:center;font-size:1.5rem;font-weight:800;color:#0d1f2d;
  outline:none;transition:border-color .18s,box-shadow .18s;font-family:inherit;
}
.otp-row input:focus{border-color:#d4af37;box-shadow:0 0 0 3px rgba(212,175,55,.13);}
.otp-row input.filled{border-color:#4a7ba7;}
.otp-hidden{display:none;}
.btn{width:100%;padding:.7rem;border:none;border-radius:9px;font-size:.92rem;font-weight:700;cursor:pointer;transition:all .22s;display:flex;align-items:center;justify-content:center;gap:.45rem;font-family:inherit;background:linear-gradient(135deg,#8b6914,#d4af37);color:#fff;}
.btn:hover{opacity:.9;transform:translateY(-1px);}
.err-box{background:#fef2f2;border:1px solid #fecaca;border-radius:9px;padding:.7rem 1rem;font-size:.8rem;color:#991b1b;margin-bottom:1rem;display:flex;align-items:center;gap:.4rem;}
.divider{display:flex;align-items:center;gap:.65rem;margin:1.1rem 0;color:#ccc;font-size:.73rem;}
.divider::before,.divider::after{content:'';flex:1;height:1px;background:#e8edf2;}
.link-row{text-align:center;font-size:.8rem;color:#8896a0;}
.link-row a{color:#1a3d5c;font-weight:700;}
.link-row a:hover{color:#d4af37;}
.timer{text-align:center;font-size:.78rem;color:#8896a0;margin-bottom:.75rem;}
.timer span{color:#d4af37;font-weight:700;}
</style>
</head>
<body>
<div class="wrapper">
  <div class="brand">
    <div class="brand-ico"><i class="fas fa-shield-alt"></i></div>
    <div class="brand-name">Smart <span>Crime</span> System</div>
  </div>
  <div class="card">
    <div class="card-icon"><i class="fas fa-envelope-open-text"></i></div>
    <h2>Enter Verification Code</h2>
    <p class="sub">We sent a 6-digit code to your registered email address. Enter it below to continue.</p>

    {% if error %}
    <div class="err-box"><i class="fas fa-circle-exclamation"></i> {{ error }}</div>
    {% endif %}

    <!-- Countdown timer -->
    <div class="timer">Code expires in <span id="countdown">30:00</span></div>

    <form method="post" id="otpForm">
      {% csrf_token %}
      <!-- Hidden single input that will hold the concatenated OTP -->
      <input type="hidden" name="otp" id="otpFull">

      <!-- 6 individual digit boxes -->
      <div class="otp-row">
        <input type="text" maxlength="1" inputmode="numeric" pattern="[0-9]" class="otp-digit" id="d1" autocomplete="one-time-code">
        <input type="text" maxlength="1" inputmode="numeric" pattern="[0-9]" class="otp-digit" id="d2">
        <input type="text" maxlength="1" inputmode="numeric" pattern="[0-9]" class="otp-digit" id="d3">
        <input type="text" maxlength="1" inputmode="numeric" pattern="[0-9]" class="otp-digit" id="d4">
        <input type="text" maxlength="1" inputmode="numeric" pattern="[0-9]" class="otp-digit" id="d5">
        <input type="text" maxlength="1" inputmode="numeric" pattern="[0-9]" class="otp-digit" id="d6">
      </div>

      <button type="submit" class="btn"><i class="fas fa-check-circle"></i> Verify Code</button>
    </form>

    <div class="divider">OR</div>
    <div class="link-row"><a href="/forgot-password/"><i class="fas fa-arrow-left"></i> Request new code</a></div>
  </div>
</div>

<script>
// ── OTP digit input auto-advance ──
const digits = document.querySelectorAll('.otp-digit');
digits.forEach((el, i) => {
  el.addEventListener('input', () => {
    el.value = el.value.replace(/[^0-9]/g, '');
    if (el.value && i < digits.length - 1) digits[i + 1].focus();
    el.classList.toggle('filled', !!el.value);
    updateHidden();
  });
  el.addEventListener('keydown', e => {
    if (e.key === 'Backspace' && !el.value && i > 0) {
      digits[i - 1].focus();
      digits[i - 1].value = '';
      digits[i - 1].classList.remove('filled');
      updateHidden();
    }
  });
  // Handle paste
  el.addEventListener('paste', e => {
    e.preventDefault();
    const data = (e.clipboardData || window.clipboardData).getData('text').replace(/\\D/g, '').slice(0, 6);
    data.split('').forEach((ch, j) => {
      if (digits[j]) { digits[j].value = ch; digits[j].classList.add('filled'); }
    });
    if (digits[Math.min(data.length, 5)]) digits[Math.min(data.length, 5)].focus();
    updateHidden();
  });
});

function updateHidden() {
  document.getElementById('otpFull').value = Array.from(digits).map(d => d.value).join('');
}

document.getElementById('otpForm').addEventListener('submit', e => {
  updateHidden();
  const val = document.getElementById('otpFull').value;
  if (val.length !== 6) { e.preventDefault(); alert('Please enter all 6 digits.'); }
});

// Initial focus
digits[0].focus();

// ── Countdown timer (30 min) ──
let secs = 30 * 60;
const el = document.getElementById('countdown');
const t = setInterval(() => {
  secs--;
  if (secs <= 0) { clearInterval(t); el.textContent = 'Expired'; el.style.color = '#ef4444'; return; }
  const m = Math.floor(secs / 60), s = secs % 60;
  el.textContent = m + ':' + String(s).padStart(2, '0');
}, 1000);
</script>
</body></html>
"""

with open('dashboard/templates/registration/password_reset_otp.html', 'w', encoding='utf-8') as f:
    f.write(OTP_TEMPLATE)
print('OTP template created')

# ── 5. Update password_reset_form.html sub-text (email → get OTP now) ────────
with open('dashboard/templates/registration/password_reset_form.html', 'r', encoding='utf-8') as f:
    form_html = f.read()

form_html = form_html.replace(
    "Enter the email address linked to your account and we'll send you a reset link.",
    "Enter your registered email address. We'll send a 6-digit verification code to reset your password."
)
form_html = form_html.replace(
    '<i class="fas fa-paper-plane"></i> Send Reset Link',
    '<i class="fas fa-paper-plane"></i> Send OTP Code'
)

with open('dashboard/templates/registration/password_reset_form.html', 'w', encoding='utf-8') as f:
    f.write(form_html)
print('password_reset_form.html updated for OTP')

# ── 6. Update password_reset_done.html sub-text (link → OTP) ─────────────────
with open('dashboard/templates/registration/password_reset_done.html', 'r', encoding='utf-8') as f:
    done_html = f.read()

done_html = done_html.replace(
    "If an account with that email exists, we've sent a password reset link. Please check your inbox — and spam folder just in case.",
    "We've sent a 6-digit verification code to your email. Enter it on the next page to set your new password."
)
done_html = done_html.replace(
    "Reset link sent! The link is valid for <strong>30 minutes</strong>.",
    "OTP code sent — valid for <strong>30 minutes</strong>."
)
done_html = done_html.replace(
    '<h2>Check Your Email</h2>',
    '<h2>Check Your Email</h2>'
)
# Replace Back to Home with Enter OTP button
done_html = done_html.replace(
    '<a href="/" class="btn btn-primary" style="text-decoration:none;"><i class="fas fa-home"></i> Back to Home</a>',
    '<a href="/forgot-password/verify-otp/" class="btn btn-primary" style="text-decoration:none;"><i class="fas fa-keyboard"></i> Enter OTP Code</a>'
)

with open('dashboard/templates/registration/password_reset_done.html', 'w', encoding='utf-8') as f:
    f.write(done_html)
print('password_reset_done.html updated for OTP')

print('\\nAll OTP password reset files created/updated!')
