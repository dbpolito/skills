"""Download one private GitHub screenshot without exposing its signed URL."""

import argparse
import http.client
import json
import os
import re
import subprocess
import tempfile
from contextlib import closing
from html.parser import HTMLParser
from urllib.parse import urlsplit


HOST = "private-user-images.githubusercontent.com"
ENDPOINT = re.compile(r"repos/[\w-]+/(?!\.{1,2}/)[\w.-]+/(pulls|issues)/[1-9]\d*", re.ASCII)
FORMATS = {"image/png": ".png", "image/jpeg": ".jpg", "image/gif": ".gif", "image/webp": ".webp"}
MAX_BYTES = 10 * 1024 * 1024


class Screenshots(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag != "img":
            return
        image = dict(attrs)
        src = urlsplit(image.get("src") or "")
        if src.scheme == "https" and src.netloc == HOST and src.query:
            self.images.append((image.get("alt"), src))


def snapshot(endpoint):
    env = os.environ.copy()
    token = env.pop("REVIEW_READ_TOKEN", None)
    if token:
        env["GH_TOKEN"] = token
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", endpoint,
         "-H", "Accept: application/vnd.github.full+json"],
        env=env, capture_output=True, check=True, timeout=30,
    )
    return json.loads(result.stdout)


def download(src):
    with closing(http.client.HTTPSConnection(HOST, timeout=30)) as client:
        client.request("GET", f"{src.path}?{src.query}")
        response = client.getresponse()
        suffix = FORMATS.get(response.headers.get_content_type())
        if response.status != 200 or not suffix:
            raise ValueError
        data = response.read(MAX_BYTES + 1)
        if not data or len(data) > MAX_BYTES:
            raise ValueError
        return suffix, data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("endpoint", help="repos/OWNER/REPO/{pulls,issues}/NUMBER")
    parser.add_argument("position", type=int, help="1-based private image position")
    args = parser.parse_args()
    if not ENDPOINT.fullmatch(args.endpoint) or args.position < 1:
        parser.error("Invalid GitHub endpoint")

    record = snapshot(args.endpoint)
    images = Screenshots()
    images.feed(record["body_html"])
    if args.position > len(images.images):
        raise SystemExit("Private image not found at that position.")
    alt, src = images.images[args.position - 1]
    suffix, data = download(src)
    updated_at = record["updated_at"]
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as image:
        image.write(data)
    print(json.dumps({"image": image.name, "alt": alt, "updated_at": updated_at}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Exceptions and gh diagnostics may contain credentials or signed URLs.
        raise SystemExit("Private screenshot unavailable.") from None
