from django.db import models
from decimal import Decimal
import os
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import datetime

# Create your models here.

def _upload_path(prefix, instance, filename):
    # e.g. media/actors/tom-hanks/2025/10/original_name.jpg
    name = getattr(instance, "name", getattr(instance, "title", "untitled"))
    slug = slugify(name) or "item"
    now = datetime.now()

    return f"{prefix}/{slug}/{now:%Y/%m}/{filename}"


def movie_upload_to(instance, filename):
    return _upload_path("movies", instance, filename)


def actor_upload_to(instance, filename):
    return _upload_path("actors", instance, filename)


def director_upload_to(instance, filename):
    return _upload_path("directors", instance, filename)

class Genre(models.Model):

    name = models.CharField('Name', max_length=100, unique=True)
    description = models.TextField('Description', blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name 

class Actor(models.Model):

    name = models.CharField("Name", max_length=200, blank=False, null=False, db_index=True)
    age = models.PositiveIntegerField("Age", blank=True, null=True)
    bio = models.TextField("Bio", blank=True)
    photo = models.ImageField("Image", upload_to=actor_upload_to, null=True, blank=True, help_text="upload actor's picture")
    nationality = models.CharField("Nationality", blank=True, null=True, max_length=100)
    created_at = models.DateTimeField('Created At', auto_now_add=True)
    updated_at = models.DateTimeField('Updated At', auto_now=True)

    class Meta:
        ordering = ['name']

    def delete(self, *args, **kwargs):
        """Delete poster file when movie is deleted"""
        if self.poster:
            if os.path.isfile(self.poster.path):
                os.remove(self.poster.path)
        super().delete(*args, **kwargs)

    def __str__(self):
        return self.name 
    
class Director(models.Model):

    name = models.CharField("Name", max_length=200, blank=False, null=False, db_index=True)
    age = models.PositiveIntegerField("Age", blank=True, null=True)
    bio = models.TextField("Bio", blank=True)
    photo = models.ImageField("Image", upload_to=director_upload_to, null=True, blank=True, help_text="upload actor's picture")
    nationality = models.CharField("Nationality", blank=True, null=True, max_length=100)
    created_at = models.DateTimeField('Created At', auto_now_add=True)
    updated_at = models.DateTimeField('Updated At', auto_now=True)

    class Meta:
        ordering = ['name']

    def delete(self, *args, **kwargs):
        """Delete poster file when movie is deleted"""
        if self.poster:
            if os.path.isfile(self.poster.path):
                os.remove(self.poster.path)
        super().delete(*args, **kwargs)

    def __str__(self):
        return self.name 
    
class Movie(models.Model):

    title = models.CharField('Title', max_length=100, blank=False, null=False, db_index=True)
    release_year = models.DateField('Release Year', blank=False, null=False)
    description = models.TextField('Description', blank=True, null=True, max_length=500)
    poster = models.ImageField(upload_to=movie_upload_to, null=True, blank=True, help_text="Upload movie poster")
    duration = models.IntegerField('Duration', null=True, blank=True, help_text="duration in minutes")

    # many-to-many fields
    directors = models.ManyToManyField(Director, related_name='movie', blank=True, help_text="Directors of this movie")
    actors = models.ManyToManyField(Actor, related_name="movie", blank=True, help_text="Actors worked in this movie")
    genres = models.ManyToManyField(Genre, related_name="movie", help_text="Genre of this movie")

    created_at = models.DateTimeField('Created At', auto_now_add=True)
    updated_at = models.DateTimeField('Updated At', auto_now=True)

    class Meta:
        ordering = ['-release_year', 'title']
        indexes = [
            models.Index(fields=['release_year']),
            models.Index(fields=['title'])
        ]

    def __str__(self):
        return f"{self.title} ({self.release_year})"

    def delete(self, *args, **kwargs):
        """Delete poster file when movie is deleted"""
        if self.poster:
            if os.path.isfile(self.poster.path):
                os.remove(self.poster.path)
        super().delete(*args, **kwargs)

    
    @property
    def director_names(self):
        """Get comma separated list of directors names"""
        return ", ".join([d.name for d in self.directors.all()])

class Review(models.Model):

    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="reviews")
    author_name = models.CharField('Author', max_length=200)
    rating = models.DecimalField(max_digits=2, decimal_places=1,validators=[MinValueValidator(Decimal("0.0")), MaxValueValidator(Decimal("5.0"))])
    comment = models.TextField("Comment", blank=True)
    created_at = models.DateTimeField('Created At', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Review by {self.author_name} for {self.movie.title}"
