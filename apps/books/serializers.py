from datetime import date

from rest_framework import serializers

from apps.books.models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "publication_date",
            "abstract",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def validate_publication_date(self, value):
        if value > date.today():
            raise serializers.ValidationError(
                "Publication date cannot be in the future."
            )
        return value
