from django.urls import path

from . import views

urlpatterns = [
    path('about_me/', views.about_me_view),
    path('favorite_authors', views.favorite_authors_view),
    path('show_date_time', views.show_date_time_view),

    path('book_list/', views.book_list_view),
    path('book_list/<int:id>/', views.book_detail_view),
    path('create_book/', views.create_book_view),
    path('book_list/<int:id>/update/', views.update_book_view),
    path('book_list/<int:id>/delete/', views.delete_book_view),
]