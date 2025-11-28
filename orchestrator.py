import threading
import time
from reader import read_urls
from scraper import scrape
from sqlite_manager import create_database, store_price

def worker(url_queue):
    while not url_queue.empty():
        try:
            url = url_queue.get_nowait()
        except:
            break
        try:
            price = scrape(url)
            if price:
                store_price(url, price)
        except Exception as e:
            print(f"Error processing {url}: {e}")
        finally:
            url_queue.task_done()

def orchestrate():
    url_queue = read_urls("url.txt")
    create_database()

    threads = []
    for _ in range(4):
        t = threading.Thread(target=worker, args=(url_queue,))  # Added comma
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

def price_track():
    while True:
        orchestrate()
        # Sleep for 24 hours (86400 seconds)
        time.sleep(86400)