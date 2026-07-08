from django.db.models import Q

from apps.books.models import Book


def search_books(query: str):
    if not query or not query.strip():
        return Book.objects.all()

    normalized_query = query.strip()
    return Book.objects.filter(
        Q(title__icontains=normalized_query) | Q(author__icontains=normalized_query)
    )
