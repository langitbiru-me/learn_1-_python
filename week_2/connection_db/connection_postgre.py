import psycopg2
from psycopg2.extras import RealDictCursor

def get_connection():
    return psycopg2.connect(
        host="localhost",
        port="5432",
        database="beta_book_api",
        user="madhani",
        password="SynMTN_BvBN5H9JfzefEo",
    )


def create_book(title:str, author:str, year:int) ->dict:
    sql = """
    INSERT INTO books (title, author, year, created_at, updated_at)
    VALUES (%s, %s, %s, NOW(), NOW())
    RETURNING id, title, author, year, created_at, updated_at
    """
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, (title, author, year))
            result = cur.fetchone()
            conn.commit()
            return dict(result)

def get_books() ->list[dict] | None:
    sql = """
    SELECT id, title, author, year, created_at, updated_at
    FROM books
    """
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql)
            result = cur.fetchone()
            return dict(result) if result else None

if __name__ == "__main__":
    print("Testing create_book...")
    new_book = create_book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    print("Created:", new_book)
    
    print("\nTesting get_books...")
    books = get_books()
    print("All books:", books)