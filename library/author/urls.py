from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api_views import AuthorViewSet

app_name = 'author'

router = DefaultRouter()
router.register(r'api/authors', AuthorViewSet, basename='author-api')

urlpatterns = [
    path('', views.list_of_authors, name='list_of_authors'),
    path('create/', views.create_an_author, name='create_an_author'),
    path('<int:author_id>/', views.author_detail, name='author_detail'),
    path('<int:author_id>/update/', views.update_an_author, name='update_an_author'),
    path('<int:author_id>/delete/', views.delete_an_author, name='delete_an_author'),

    path('', include(router.urls)),
]