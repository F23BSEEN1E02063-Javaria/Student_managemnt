from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('issue_book/<int:book_id>/', views.issue_book, name='issue_book'),
    path('return_book/<int:transaction_id>/', views.return_book, name='return_book'),
]
