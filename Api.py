import requests
import sqlite3


response = requests.get(
        "https://openlibrary.org/search.json?q=python",
        timeout=10
    )
response.raise_for_status()
data = response.json()
books = data["docs"][:40]
print("API data fetched successfully")


table = sqlite3.connect("books.db")
cur = table.cursor()

print("Db created")

cur.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    ebook_access TEXT,
    publication_year INTEGER,
    language TEXT,
    UNIQUE(title, author, publication_year)
)
""")




table.commit()

print("Table created")

# Insert data
for book in books:
    title = book.get("title", "Unknown")
    author = book.get("author_name", ["Unknown"])[0]
    year = book.get("first_publish_year", None)
    ebook_access = book.get("ebook_access", None)
    language = book.get("language", ["Unknown"])[0]

    cur.execute(
        """
        INSERT OR IGNORE INTO books (
            title,
            author,
            ebook_access,
            publication_year,
            language
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            title,
            author,
            ebook_access,
            year,
            language
        )
    )



table.commit()


cur.execute("SELECT * FROM books")
rows = cur.fetchall()

print("\nStored Books:")
for row in rows:
    print(row)

table.close()
print("Database closed")