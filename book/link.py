from django.urls import path

from . import views

urlpatterns = [
    path('about_me/', views.about_me_view, name='about_me'),
    path('favorite_authors', views.favorite_authors_view, name='fav_authors'),
    path('show_date_time', views.show_date_time_view, name='show_date_time'),

    path('', views.book_list_view, name='book_list'),
    path('book_list/<int:id>/', views.book_detail_view, name='book_detail'),
    path('create_book/', views.create_book_view, name='add_book'),
    path('book_list/<int:id>/update/', views.update_book_view, name='update_book'),
    path('book_list/<int:id>/delete/', views.delete_book_view, name='delete-book'),
    path('serch/', views.search_view, name='search')
]