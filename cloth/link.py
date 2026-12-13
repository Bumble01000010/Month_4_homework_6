from django.urls import path

from . import views

urlpatterns = [
        path('cloth_list/', views.cloth_list_view, name='cloth_list'),
]