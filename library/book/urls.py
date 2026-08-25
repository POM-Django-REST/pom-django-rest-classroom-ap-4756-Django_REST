from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api_views import BookViewSet

app_name = 'book'

router = DefaultRouter()
router.register(r'api/books', BookViewSet, basename='book-api')

urlpatterns = [
    path('', views.list_of_books, name='list_of_books'),
    path('create/', views.create_a_book, name='create_a_book'),
    path('<int:book_id>/', views.book_detail, name='book_detail'),
    path('user/<int:user_id>/', views.ordered_books_by_user, name='ordered_books_by_user'),

    path('', include(router.urls)),
]