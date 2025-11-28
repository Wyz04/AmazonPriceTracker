
import queue

def read_urls(file_path="url.txt"):
    q = queue.Queue()
    with open(file_path, "r") as f:
        for line in f:
            url = line.strip()
            if url:
                q.put(url)
    return q
