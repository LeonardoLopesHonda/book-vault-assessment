# BookVault

Virtual library API built with Django and Django REST Framework for the Dot Digital Group technical assessment.

## Features

- Register books with title, author, publication date, and abstract
- Search books by title or author (case-insensitive partial match)
- SQLite storage for local development
- Unit tests for models and API endpoints

## Prerequisites

- Python 3.11+

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/books/` | Register a new book |
| `GET` | `/api/books/` | List all books |
| `GET` | `/api/books/?search=<query>` | Search by title or author |
| `GET` | `/api/books/{id}/` | Retrieve a single book |

### Register a book

```bash
curl -X POST http://127.0.0.1:8000/api/books/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "1984",
    "author": "George Orwell",
    "publication_date": "1949-06-08",
    "abstract": "A dystopian social science fiction novel."
  }'
```

Example response (`201 Created`):

```json
{
  "id": 1,
  "title": "1984",
  "author": "George Orwell",
  "publication_date": "1949-06-08",
  "abstract": "A dystopian social science fiction novel.",
  "created_at": "2026-07-07T04:00:00Z"
}
```

### Search books

```bash
curl "http://127.0.0.1:8000/api/books/?search=orwell"
```

Search behavior:

- Matches title **or** author
- Case-insensitive
- Partial match (`orwell` matches `George Orwell`)
- Empty or missing `search` returns all books

Example response (`200 OK`):

```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "1984",
      "author": "George Orwell",
      "publication_date": "1949-06-08",
      "abstract": "A dystopian social science fiction novel.",
      "created_at": "2026-07-07T04:00:00Z"
    }
  ]
}
```

## Running Tests

```bash
source .venv/bin/activate
python manage.py test apps.books
```

## Project Structure

```text
BookVault/
├── config/              # Django project settings and root URLs
├── apps/
│   └── books/
│       ├── models.py    # Book model
│       ├── serializers.py
│       ├── services.py  # Search logic
│       ├── views.py     # DRF ViewSet
│       └── tests/
└── manage.py
```

## Design Notes

- **Django + DRF**: aligns with the assessment recommendation and Dot's backend stack
- **Layered structure**: views delegate search to `services.py`; validation lives in serializers
- **SQLite**: used for simple local storage as required by the assessment
- **Pagination**: list/search responses are paginated (20 items per page)
