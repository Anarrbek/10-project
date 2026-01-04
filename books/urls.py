from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('category/<str:category_slug>/', views.index, name='category_books'),
    path('book/<slug:slug>/', views.book_detail, name='book_detail'),
    path('add-book/', views.add_book, name='add_book'),
]
