from datetime import date

from django.test import TestCase

from apps.books.models import Book


class BookModelTests(TestCase):
    def test_create_book(self):
        book = Book.objects.create(
            title="1984",
            author="George Orwell",
            publication_date=date(1949, 6, 8),
            abstract="A dystopian social science fiction novel.",
        )

        self.assertEqual(book.title, "1984")
        self.assertEqual(book.author, "George Orwell")
        self.assertEqual(book.publication_date, date(1949, 6, 8))
        self.assertEqual(book.abstract, "A dystopian social science fiction novel.")
        self.assertIsNotNone(book.created_at)

    def test_str_returns_title(self):
        book = Book.objects.create(
            title="Brave New World",
            author="Aldous Huxley",
            publication_date=date(1932, 1, 1),
            abstract="A futuristic society novel.",
        )

        self.assertEqual(str(book), "Brave New World")
