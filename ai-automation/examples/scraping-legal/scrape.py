"""Scraper latihan yang legal.

Memeriksa robots.txt dulu, memberi jeda, lalu mengambil halaman
latihan milik sendiri dan mencetak judul dan heading. Juga memberi
contoh panggilan API publik resmi tanpa kunci (JSONPlaceholder).

Pemakaian:
  python3 scrape.py http://127.0.0.1:8000/practice-site.html
  python3 scrape.py --api
"""

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

DELAY_SECONDS = 1.0


class TitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.heading = ""
        self._tag = ""

    def handle_starttag(self, tag, attrs):
        if tag in ("title", "h1"):
            self._tag = tag

    def handle_endtag(self, tag):
        if tag == self._tag:
            self._tag = ""

    def handle_data(self, data):
        if self._tag == "title":
            self.title += data.strip()
        elif self._tag == "h1":
            self.heading += data.strip()


def allowed_by_robots(url):
    parts = urllib.parse.urlsplit(url)
    base = f"{parts.scheme}://{parts.netloc}"
    parser = urllib.robotparser.RobotFileParser()
    parser.set_url(f"{base}/robots.txt")
    try:
        parser.read()
    except Exception:
        return True
    return parser.can_fetch("*", url)


def fetch_html(url):
    if not allowed_by_robots(url):
        print(f"Ditolak robots.txt: {url}")
        return None
    time.sleep(DELAY_SECONDS)
    req = urllib.request.Request(url, headers={"User-Agent": "ai-automation-latihan/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def fetch_api():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    time.sleep(DELAY_SECONDS)
    req = urllib.request.Request(url, headers={"User-Agent": "ai-automation-latihan/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    print(f"API: id={data['id']} userId={data['userId']}")
    print(f"Judul: {data['title']}")
    return data


def main(argv=None):
    args = parse_args(argv)
    if args.api:
        fetch_api()
        return 0
    html = fetch_html(args.url)
    if html is None:
        return 1
    parser = TitleParser()
    parser.feed(html)
    print(f"Judul: {parser.title}")
    print(f"Heading: {parser.heading}")
    return 0


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Scraper latihan yang legal")
    parser.add_argument("url", nargs="?", default="http://127.0.0.1:8000/practice-site.html")
    parser.add_argument("--api", action="store_true", help="Ambil contoh dari API publik JSONPlaceholder")
    return parser.parse_args(argv)


if __name__ == "__main__":
    sys.exit(main())
