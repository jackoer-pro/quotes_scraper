import sqlite3
import unicodedata
from scraper import scraper_quote
def save_to_db():
    quotes=scraper_quote()
    conn=sqlite3.connect("quotes.db")
    cursor=conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            author TEXT    
        )
    """)
    for item in quotes:
        text = item["quote"]
        author = item["author"]

        clean_text = unicodedata.normalize("NFKC", text).strip()
        clean_author = unicodedata.normalize("NFKC", author).strip()

        cursor.execute("INSERT INTO quotes(text,author) VALUES (?,?)",
                       (clean_text,clean_author)
        )
    conn.commit()
    conn.close()
    print("saved successfully")
if __name__ == "__main__":
    save_to_db()
