from datetime import datetime
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
__DB_DIR = os.path.join(BASE_DIR, "Data", "DataBase")
__DB_PATH = os.path.join(__DB_DIR, "UrlPrices.db")


def create_database():
    os.makedirs(__DB_DIR, exist_ok=True)

    connection = sqlite3.connect(__DB_PATH)
    cursor = connection.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS UrlPrices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            day DATE NOT NULL,
            price REAL
        )
    ''')
    connection.commit()
    connection.close()


def store_price(url, price):
    day = datetime.now().strftime("%Y-%m-%d")

    try:
        connection = sqlite3.connect(__DB_PATH)
        cursor = connection.cursor()
        cursor.execute('''
            INSERT INTO UrlPrices (url, day, price)
            VALUES (?, ?, ?)
        ''', (url, day, price))
        connection.commit()
    except Exception as e:
        print(f"Database error: {e}")
    finally:
        connection.close()

def get_price_history(url):
    """Retrieve price history for a specific URL"""
    connection = sqlite3.connect(__DB_PATH)
    cursor = connection.cursor()

    cursor.execute('''
        SELECT day, price 
        FROM UrlPrices 
        WHERE url = ? 
        ORDER BY day ASC
    ''', (url,))

    results = cursor.fetchall()
    connection.close()

    # Convert to proper datetime objects and float prices
    dates = []
    prices = []

    for day, price in results:
        dates.append(datetime.strptime(day, "%Y-%m-%d"))
        prices.append(float(price))

    return dates, prices