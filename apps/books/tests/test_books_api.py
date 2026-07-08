from datetime import date, timedelta

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.books.models import Book


def book_payload(**overrides):
    payload = {
        "title": "1984",
        "author": "George Orwell",
        "publication_date": "1949-06-08",
        "abstract": "A dystopian social science fiction novel.",
    }
    payload.update(overrides)
    return payload


class BookAPITests(APITestCase):
    def setUp(self):
        self.list_url = reverse("book-list")
        self.sample_book = Book.objects.create(
            title="1984",
            author="George Orwell",
            publication_date=date(1949, 6, 8),
            abstract="A dystopian social science fiction novel.",
        )
        Book.objects.create(
            title="Animal Farm",
            author="George Orwell",
            publication_date=date(1945, 8, 17),
            abstract="An allegorical novella.",
        )

    def test_create_book_success(self):
        response = self.client.post(
            self.list_url,
            book_payload(
                title="Brave New World",
                author="Aldous Huxley",
                publication_date="1932-01-01",
                abstract="A futuristic society novel.",
            ),
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "Brave New World")
        self.assertEqual(response.data["author"], "Aldous Huxley")
        self.assertTrue(
            Book.objects.filter(title="Brave New World", author="Aldous Huxley").exists()
        )

    def test_create_book_missing_fields(self):
        response = self.client.post(
            self.list_url,
            {"title": "Incomplete Book"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("author", response.data)
        self.assertIn("publication_date", response.data)
        self.assertIn("abstract", response.data)

    def test_create_book_future_date(self):
        future_date = (date.today() + timedelta(days=1)).isoformat()
        response = self.client.post(
            self.list_url,
            book_payload(publication_date=future_date),
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("publication_date", response.data)

    def test_list_books(self):
        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 2)
        self.assertEqual(len(response.data["results"]), 2)

    def test_search_by_title(self):
        response = self.client.get(self.list_url, {"search": "1984"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["title"], "1984")

    def test_search_by_author(self):
        response = self.client.get(self.list_url, {"search": "orwell"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 2)

    def test_search_no_results(self):
        response = self.client.get(self.list_url, {"search": "unknown-author"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 0)
        self.assertEqual(response.data["results"], [])

    def test_search_case_insensitive(self):
        response = self.client.get(self.list_url, {"search": "ORWELL"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 2)

    def test_retrieve_book_detail(self):
        detail_url = reverse("book-detail", kwargs={"pk": self.sample_book.pk})
        response = self.client.get(detail_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "1984")
