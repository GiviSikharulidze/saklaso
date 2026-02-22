from django.urls import path
from .views import (
    AuthorListCreateView,
    BookListCreateView,
    BookDeleteView,
)

urlpatterns = [
    path('authors/', AuthorListCreateView.as_view()),
    path('books/', BookListCreateView.as_view()),
    path('books/<int:pk>/', BookDeleteView.as_view()),
]