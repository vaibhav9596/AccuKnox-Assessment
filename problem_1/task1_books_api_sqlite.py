import sqlite3
from pathlib import Path
import requests

API_URL = "https://openlibrary.org/search.json?q=cybersecurity&limit=10"
DB_PATH = Path(__file__).with_name("books.db")
SCHEMA_PATH = Path(__file__).with_name("books_schema.sql")

try:
    docs = requests.get(API_URL, timeout=10).json().get("docs", [])
    books = [
        (
            b.get("title", "Unknown"),
            ", ".join(b.get("author_name", ["Unknown"])),
            b.get("first_publish_year"),
        )
        for b in docs
        if b.get("title")
    ]
except requests.RequestException:
    books = [
        ("The Art of Deception", "Kevin D. Mitnick", 2002),
        ("Applied Cryptography", "Bruce Schneier", 1996),
        ("Security Engineering", "Ross Anderson", 2001),
    ]

with sqlite3.connect(DB_PATH) as conn:
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    conn.executemany(
        "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        books,
    )
    for row in conn.execute("SELECT id, title, author, publication_year FROM books"):
        print(row)
