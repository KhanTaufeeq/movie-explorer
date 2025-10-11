from . models import Movie, Actor, Director, Genre, Review
from rest_framework import serializers

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'name', 'age', 'bio', 'nationality',
                  'photo', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'name', 'age', 'bio', 'nationality',
                  'photo', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name', 'description']


# Movie serializes (full detail for relationships)
class MovieSerializer(serializers.ModelSerializer):

    directors = DirectorSerializer(many=True, read_only = True)
    actors = ActorSerializer(many=True, read_only = True)
    genres = GenreSerializer(many=True, read_oly = True)
    reviews = Review(many=True, read_only = True)

    class Meta:
        model = Movie 
        fields = ['id','title','release_year', 'description','poster','duration',
                  'directors', 'actors','genres', 'created_at', 'updated_at']  
        read_only_fields = ['created_at', 'updated_at']  


# Review serializer with movie detail
class ReviewSerializer(serializers.ModelSerializer):

    movie = MovieSerializer(read_only=True) 
    movie_id = serializers.PrimaryKeyRelatedField(
        queryset = Movie.objects.all(),
        read_only = True,
        source = 'movie'
    )                       

    class Meta:
        model = Review
        fields = ['id', 'movie', 'author_name', 'comment', 'rating', 'created_at']       
        read_only_fields = ['created_at']                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              
