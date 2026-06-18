from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('password-reset/', views.SimplePasswordResetView.as_view(), name='password_reset'),
    path('password-reset/done/', views.SimplePasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', views.SimplePasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', views.SimplePasswordResetCompleteView.as_view(), name='password_reset_complete'),
]
