# from django.utils.timezone import activate
from .models import *
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
import joblib
from django.conf import settings
import os

model_path = os.path.join(settings.BASE_DIR, 'model_nb.pkl')
model = joblib.load(model_path)

vec_path = os.path.join(settings.BASE_DIR, 'vec.pkl')
vec = joblib.load(vec_path)



class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'date_registered', 'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = Profile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh)
        }
class LoginSerialziers(serializers.Serializer):
    username = serializers.CharField
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError('Неверные учетные данные')

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh)
        }



class ProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'


class ProfileSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['first_name', 'last_name']


class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class DirectorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name']

class ActorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']


class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']

class MovieListSerializers(serializers.ModelSerializer):
    genre = GenreSerializers(many=True)
    country = CountrySerializers(many=True)
    year = serializers.DateField(format('%Y'))
    get_avg_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id', 'movie_name', 'movie_image', 'year', 'genre', 'country', 'status_movie']

        def get_avg_rating(self, obj):
            return obj.get_avg_rating()

class DirectorDetailSerializers(serializers.ModelSerializer):
    director_movies = MovieListSerializers(many=True, read_only=True)
    class Meta:
        model = Director
        fields = ['director_name', 'director_image', 'bio', 'age', 'director_movies']

class ActorDetailSerializers(serializers.ModelSerializer):
    actor_movies = MovieListSerializers(many=True, read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_name', 'actor_image', 'bio', 'age', 'actor_movies']

class CountryDetailSerializers(serializers.ModelSerializer):
    movies = MovieListSerializers(many=True, read_only=True)
    class Meta:
        model = Country
        fields = ['country_name', 'movies']

class GenreDetailSerializers(serializers.ModelSerializer):
    genre_movies = MovieListSerializers(many=True, read_only=True)
    class Meta:
        model = Genre
        fields = ['genre_name', 'genre_movies']



class MovieVideosSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['language', 'video']


class MomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie_moments']

class RatingSerializers(serializers.ModelSerializer):
    user = ProfileSimpleSerializers()
    check_comments = serializers.SerializerMethodField()
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    class Meta:
        model = Rating
        fields = ['id', 'user', 'text', 'parent', 'stars', 'created_date', 'check_comments']

    def get_check_comments(self, obj):
        return model.predict(vec.transform([obj.text]))


class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteMovieSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'

class HistorySerializers(serializers.ModelSerializer):
    user = ProfileSimpleSerializers()
    movie = MovieListSerializers()
    class Meta:
        model = History
        fields = ['id', 'user', 'movie', 'viewed_at']

class MovieDetailSerializers(serializers.ModelSerializer):
    year = serializers.DateField(format('%d-%m-%Y'))
    genre = GenreSerializers(many=True)
    country = CountrySerializers(many=True)
    director = DirectorSerializers(many=True)
    actor = ActorSerializers(many=True)
    movie_videos = MovieVideosSerializers(many=True, read_only=True)
    movie_moments = MomentsSerializers(many=True, read_only=True)
    ratings = RatingSerializers(many=True, read_only=True)
    class Meta:
        model = Movie
        fields = ['id', 'movie_name', 'movie_image', 'movie_trailer', 'types', 'director', 'actor', 'year', 'genre',
                  'country', 'movie_time', 'description', 'status_movie', 'movie_moments', 'movie_videos', 'ratings']


