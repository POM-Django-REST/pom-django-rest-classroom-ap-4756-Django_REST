from rest_framework import viewsets, permissions, filters
from rest_framework.exceptions import ValidationError
from .models import Author
from .serializers import AuthorSerializer

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'surname', 'patronymic']

    def perform_destroy(self, instance):
        if instance.books.exists():
            raise ValidationError({"detail": "Cannot delete an author attached to a book."})
        instance.delete()