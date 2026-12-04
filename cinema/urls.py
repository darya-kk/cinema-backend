from django.urls import path

from .views import (
    DirectorDetailView,
    DirectorListCreateView,
    GenreDetailView,
    GenreListCreateView,
    MovieDetailView,
    MovieListCreateView,
)

urlpatterns = [
    path('directors/', DirectorListCreateView.as_view(), name='director-list'),
    path('directors/<int:pk>/', DirectorDetailView.as_view(), name='director-detail'),
    path('genres/', GenreListCreateView.as_view(), name='genre-list'),
    path('genres/<int:pk>/', GenreDetailView.as_view(), name='genre-detail'),
    path('movies/', MovieListCreateView.as_view(), name='movie-list'),
    path('movies/<int:pk>/', MovieDetailView.as_view(), name='movie-detail'),
]