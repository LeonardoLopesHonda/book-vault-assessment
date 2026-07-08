from rest_framework import viewsets

from apps.books.models import Book
from apps.books.serializers import BookSerializer
from apps.books.services import search_books


class BookViewSet(viewsets.ModelViewSet):
    serializer_class = BookSerializer
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        search_query = self.request.query_params.get("search", "")
        return search_books(search_query)
