
import os
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

# Database configuration using environment variables
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")


# Connect to PostgreSQL
def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )


# Create books table
def create_table():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id SERIAL PRIMARY KEY,
            title VARCHAR(150) NOT NULL,
            author VARCHAR(100) NOT NULL,
            genre VARCHAR(50),
            published_year INTEGER
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


# READ - Get all books
@app.route('/catalog', methods=['GET'])
def get_books():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM books")
    books = cur.fetchall()

    cur.close()
    conn.close()

    result = []
    for book in books:
        result.append({
            "id": book[0],
            "title": book[1],
            "author": book[2],
            "genre": book[3],
            "published_year": book[4]
        })

    return jsonify(result)

# READ - Get one book by ID
@app.route('/catalog/<int:book_id>', methods=['GET'])
def get_book(book_id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM books WHERE id = %s", (book_id,))
    book = cur.fetchone()

    cur.close()
    conn.close()

    if book is None:
        return jsonify({"message": "Book not found"}), 404

    result = {
        "id": book[0],
        "title": book[1],
        "author": book[2],
        "genre": book[3],
        "published_year": book[4]
    }

    return jsonify(result)
# CREATE - Add a new book
@app.route('/catalog', methods=['POST'])
def add_book():
    data = request.get_json()

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO books (title, author, genre, published_year)
        VALUES (%s, %s, %s, %s)
        RETURNING id
    """, (
        data['title'],
        data['author'],
        data.get('genre'),
        data.get('published_year')
    ))

    book_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "Book added", "id": book_id}), 201


# UPDATE - Update a book
@app.route('/catalog/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json()

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE books
        SET title = %s, author = %s, genre = %s,
            published_year = %s
        WHERE id = %s
    """, (
        data['title'],
        data['author'],
        data.get('genre'),
        data.get('published_year'),
        book_id
    ))

    conn.commit()
    updated = cur.rowcount

    cur.close()
    conn.close()

    if updated == 0:
        return jsonify({"message": "Book not found"}), 404

    return jsonify({"message": "Book updated"})


# DELETE - Delete a book
@app.route('/catalog/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM books WHERE id = %s", (book_id,))

    conn.commit()
    deleted = cur.rowcount

    cur.close()
    conn.close()

    if deleted == 0:
        return jsonify({"message": "Book not found"}), 404

    return jsonify({"message": "Book deleted"})


if __name__ == '__main__':
    create_table()
    app.run(host='0.0.0.0', port=5000)
