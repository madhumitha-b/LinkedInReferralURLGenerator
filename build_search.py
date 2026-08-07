import argparse
import urllib.parse

ROLE_KEYWORDS = [
    "Software Engineer", "Backend Engineer", "SDE",
    "Java Developer", "Software Development Engineer"
]

def build_search_url(company: str) -> str:
    keyword_query = " OR ".join(f'"{k}"' for k in ROLE_KEYWORDS)
    params = {
        "keywords": keyword_query,
        "network": '["S"]',
        "origin": "FACETED_SEARCH",
    }
    return "https://www.linkedin.com/search/results/people/?" + urllib.parse.urlencode(params)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--company", required=True)
    args = parser.parse_args()

    url = build_search_url(args.company)
    print(f"\nOpen this, then apply 'Current company = {args.company}' from the filter bar:\n")
    print(url)