from django.urls import path
from . import views
urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('search_book/', views.search_book, name='search_book'),
    path('create_book/', views.create_book, name='create_book'),
    path('update_book/<int:pk>/', views.update_book, name='update_book'),
    path('delete_book/<int:pk>/', views.delete_book, name='delete_book'),
    path('borrow/<int:pk>/', views.create_borrowing, name='create_borrowing'),
    path('return/<int:pk>/', views.return_book, name='return_book'),
    path('borrow/update/<int:pk>/',views.update_borrowing, name='update_borrowing'),
]
