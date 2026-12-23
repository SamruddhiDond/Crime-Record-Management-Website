from django.urls import path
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

    # ── PASSWORD RESET (email-based, 4-step flow) ──────────────────────────
    # Step 1: User submits their email
    path('forgot-password/', auth_views.PasswordResetView.as_view(
        template_name='registration/password_reset_form.html',
        email_template_name='registration/password_reset_email.html',
        subject_template_name='registration/password_reset_subject.txt',
        success_url='/forgot-password/sent/',
    ), name='forgot_password'),

    # Step 2: "Check your email" confirmation page
    path('forgot-password/sent/', auth_views.PasswordResetDoneView.as_view(
        template_name='registration/password_reset_done.html',
    ), name='password_reset_done'),

    # Step 3: User clicks the link in email → set new password
    path('forgot-password/reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='registration/password_reset_confirm.html',
        success_url='/forgot-password/complete/',
    ), name='password_reset_confirm'),

    # Step 4: Password changed successfully
    path('forgot-password/complete/', auth_views.PasswordResetCompleteView.as_view(
        template_name='registration/password_reset_complete.html',
    ), name='password_reset_complete'),

    # Legacy redirects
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
