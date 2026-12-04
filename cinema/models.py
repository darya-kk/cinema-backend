from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=255)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    release_year = models.IntegerField()
    duration_minutes = models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    director = models.ForeignKey(Director, on_delete=models.PROTECT, related_name='movies')
    genre = models.ForeignKey(Genre, on_delete=models.PROTECT, related_name='movies')

    def __str__(self):
        return f"{self.title} ({self.release_year})"