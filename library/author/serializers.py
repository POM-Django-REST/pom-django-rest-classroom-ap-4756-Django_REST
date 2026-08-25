from rest_framework import serializers
from .models import Author

class AuthorSerializer(serializers.ModelSerializer):
    books_count = serializers.IntegerField(source='books.count', read_only=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'surname', 'patronymic', 'books', 'books_count']

    def validate(self, attrs):
        for field in ['name', 'surname', 'patronymic']:
            if field in attrs and attrs[field]:
                attrs[field] = attrs[field].strip()
        return attrs