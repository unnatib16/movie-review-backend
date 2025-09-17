from django.urls import path
from .views import MovieListCreateView, MovieDetailView, add_review

urlpatterns = [
    path('movies/', MovieListCreateView.as_view(), name='movie-list-create'),
    path('movies/<int:pk>/', MovieDetailView.as_view(), name='movie-detail'),
    path('movies/<int:pk>/review/', add_review, name='add-review'),
]


