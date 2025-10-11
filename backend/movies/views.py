from django.shortcuts import render
from rest_framework import generics
from . models import Movie, Actor, Director, Genre, Review
from . serializer import MovieSerializer, DirectorSerializer, ActorSerializer, GenreSerializer, ReviewSerializer
# Create your views here.

class MovieList(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
