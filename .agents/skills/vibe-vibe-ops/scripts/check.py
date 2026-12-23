#!/usr/bin/env python3
"""Read-only public smoke test. Requires Python 3.9+, no credentials."""
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, build_opener
from hashlib import sha256
import sys

ROOT = "https://vibe.aicodewith.ai/"
PATHS = ["/","/Basic/"]


def local(url):
    return urlsplit(url)[:2] == urlsplit(ROOT)[:2]


class Redirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not local(newurl):
            raise ValueError("unexpected redirect outside site")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets = {}
        self.app = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.app |= a.get("id") == "app"
        rel = (a.get("rel") or "").split()
        if tag == "script" and a.get("src"):
            self.assets.setdefault("js", []).append(a["src"])
        if tag == "link" and "stylesheet" in rel and a.get("href"):
            self.assets.setdefault("css", []).append(a["href"])


def fetch(url, kind):
    if not local(url):
        raise ValueError("off-site URL")
    with build_opener(Redirect()).open(url, timeout=15) as r:
        mime = r.headers.get_content_type()
        body = r.read(8_388_609 if kind == "html" else 4096)
        print(r.status, kind, mime, urlsplit(r.url).path)
        valid = {"html": ["text/html"], "css": ["text/css"],
                 "js": ["text/javascript", "application/javascript",
                        "application/x-javascript"]}
        if r.status != 200 or mime not in valid[kind] or not body.strip():
            raise ValueError("bad status, content type or empty response")
        if kind != "html" and body.lstrip().startswith(b"<"):
            raise ValueError("asset returned markup")
        if len(body) > 8_388_608:
            raise ValueError("page exceeds 8 MiB sampling limit")
        return r.url, body


def check(paths):
    pages, assets = set(), set()
    for path in paths:
        url, body = fetch(urljoin(ROOT, path), "html")
        digest = sha256(body).digest()
        if digest in pages:
            raise ValueError("identical HTML on different routes; inspect fallback")
        pages.add(digest)
        page = Page()
        page.feed(body.decode("utf-8"))
        if not page.app:
            raise ValueError("VitePress app missing")
        for kind in ("js", "css"):
            urls = [urljoin(url, x) for x in page.assets.get(kind, [])]
            first = next((x for x in urls if local(x)), None)
            if not first:
                raise ValueError("missing same-origin " + kind)
            assets.add((first, kind))
    for url, kind in sorted(assets):
        fetch(url, kind)


if __name__ == "__main__":
    try:
        check(PATHS)
    except Exception as error:
        print("FAIL:", error, file=sys.stderr)
        sys.exit(1)
    print("PASS: sampled pages and assets only")
