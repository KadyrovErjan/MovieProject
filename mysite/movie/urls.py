from tkinter.font import names

from rest_framework import routers
from .views import *
from django.urls import path, include


router = routers.SimpleRouter()
router.register(r'rating', RatingViewSet, basename='rating_list'),
router.register(r'history', HistoryViewSet, basename='history_list'),
router.register(r'favorite', FavoriteViewSet, basename='favorite_list'),

urlpatterns = [
    path('', include(router.urls)),
    path('movie/', MovieListApiView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailApiView.as_view(), name='movie_detail'),
    path('users/', ProfileListApiView.as_view(), name='user_list'),
    path('users/<int:pk>/', ProfileEditApiView.as_view(), name='user_detail'),
    path('country/', CountryListApiView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountyDetailApiView.as_view(), name='country_detail'),
    path('actor/', ActorListApiView.as_view(), name='actor_list'),
    path('actor/<int:pk>/', ActorDetailApiView.as_view(), name='actor_detail'),
    path('director/', DirectorListApiView.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailApiView.as_view(), name='director_detail'),
    path('genre/', GenreListApiView.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailApiView.as_view(), name='genre_detail'),
    path('register/', RegisterAPIView.as_view(), name='user_create'),
    path('login/', CustomLoginView.as_view(), name='user_login')
]


# urlpatterns = [
#     path('register/', RegisterView.as_view(), name='register_list'),
#     path('login/', CustomLoginView.as_view(), name='login_list'),
#
#     path('user/', ProfileViewSet.as_view({'get': 'list', 'post': 'create'}), name='user-list'),
#     path('user/<int:pk>/', ProfileViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='user-detail'),
#     path('country/', CountryViewSet.as_view({'get': 'list', 'post': 'create'}), name='country-list'),
#     path('country/<int:pk>/', CountryViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='country-detail'),
#     path('director/', DirectorViewSet.as_view({'get': 'list', 'post': 'create'}), name='director-list'),
#     path('director/<int:pk>/', DirectorViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='director-detail'),
#     path('actor/', ActorViewSet.as_view({'get': 'list', 'post': 'create'}), name='actor-list'),
#     path('actor/<int:pk>/', ActorViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='actor-detail'),
#     path('genre/', GenreViewSet.as_view({'get': 'list', 'post': 'create'}), name='genre-list'),
#     path('genre/<int:pk>/', GenreViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='genre-detail'),
#     path('movie/', MovieViewSet.as_view({'get': 'list', 'post': 'create'}), name='movie-list'),
#     path('movie/<int:pk>/', MovieViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='movie-detail'),
#     path('movielanguages/', MovieLanguagesViewSet.as_view({'get': 'list', 'post': 'create'}), name='movielanguages-list'),
#     path('movielanguages/<int:pk>/', MovieLanguagesViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='movielanguages-detail'),
#     path('moments/', MomentsViewSet.as_view({'get': 'list', 'post': 'create'}), name='moments-list'),
#     path('moments/<int:pk>/', MomentsViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='moments-detail'),
#     path('rating/', RatingViewSet.as_view({'get': 'list', 'post': 'create'}), name='rating-list'),
#     path('rating/<int:pk>/', RatingViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='rating-detail'),
#     path('favorite/', FavoriteViewSet.as_view({'get': 'list', 'post': 'create'}), name='favorite-list'),
#     path('favorite/<int:pk>/', FavoriteViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='favorite-detail'),
#     path('favoritemovie/', FavoriteMovieViewSet.as_view({'get': 'list', 'post': 'create'}), name='favoritemovie-list'),
#     path('favoritemovie/<int:pk>/', FavoriteMovieViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='favoritemovie-detail'),
#     path('history/', HistoryViewSet.as_view({'get': 'list', 'post': 'create'}), name='history-list'),
#     path('history/<int:pk>/', HistoryViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='history-detail')
#
# ]
