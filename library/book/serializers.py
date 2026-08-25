from rest_framework import serializers
from .models import Book
from author.serializers import AuthorSerializer

class BookSerializer(serializers.ModelSerializer):
    authors_details = AuthorSerializer(source='authors', many=True, read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'name', 'description', 'count', 'authors', 'authors_details']

    def validate_count(self, value):
        if value < 0:
            raise serializers.ValidationError("Count cannot be negative.")
        return value