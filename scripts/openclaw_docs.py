import json
import sys
import urllib.request
import urllib.error

SEARCH_URL = "https://leaves.mintlify.com/api/search/clawdhub"
DOCS_BASE_URL = "https://docs.openclaw.ai"
JINA_PREFIX = "https://r.jina.ai/"


def search(query, lang="en"):
    payload = json.dumps({"query": query, "filters": {"language": lang}}).encode()
    req = urllib.request.Request(
        SEARCH_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Origin": "https://docs.openclaw.ai",
            "Referer": "https://docs.openclaw.ai/",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode())


def get_page(page):
    url = f"{JINA_PREFIX}{DOCS_BASE_URL}/{page}"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "text/markdown",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        },
    )
    with urllib.request.urlopen(req) as resp:
        return resp.read().decode()


def main():
    if len(sys.argv) < 3:
        print("Usage:")
        print("  search <query> [--lang en]")
        print("  get <page>")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "search":
        query = sys.argv[2]
        lang = "en"
        if "--lang" in sys.argv:
            lang = sys.argv[sys.argv.index("--lang") + 1]
        result = search(query, lang)
        print(json.dumps(result, ensure_ascii=False, indent=2))

    elif cmd == "get":
        page = sys.argv[2]
        print(get_page(page))

    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
