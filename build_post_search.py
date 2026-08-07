import argparse
import urllib.parse

ROLE_KEYWORDS = [
    "Software Engineer", "Backend Engineer", "SDE",
    "Java Developer", "Software Development Engineer"
]

def build_default_query() -> str:
    role_query = " OR ".join(f'"{k}"' for k in ROLE_KEYWORDS)
    return f'"hiring" AND ({role_query})'

def build_feed_post_url(query: str) -> str:
    params = {
        "keywords": query,
        "origin": "FACETED_SEARCH",
    }
    return "https://www.linkedin.com/search/results/content/?" + urllib.parse.urlencode(params)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", default=None)
    args = parser.parse_args()

    query = args.query if args.query else build_default_query()
    url = build_feed_post_url(query)

    print(f"\nQuery: {query}\n")
    print("Open this link:\n")
    print(url)