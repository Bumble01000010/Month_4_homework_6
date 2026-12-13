from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.auth_login_view, name='log_in'),
    path('logout/', views.auth_logout_view, name='log_out'),
    path('profile/', views.profile_view),
]