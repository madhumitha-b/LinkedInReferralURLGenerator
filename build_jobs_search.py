import argparse
import urllib.parse

ROLE_KEYWORDS = [
    "Software Engineer", "Backend Engineer", "SDE",
    "Java Developer", "Software Development Engineer"
]

LOCATIONS = {
    "bengaluru": "Bengaluru, Karnataka, India",
    "chennai": "Chennai, Tamil Nadu, India",
}

def build_jobs_url(location: str) -> str:
    keyword_query = " OR ".join(f'"{k}"' for k in ROLE_KEYWORDS)
    params = {
        "keywords": keyword_query,
        "location": location,
        "f_TPR": "r86400",   # posted in last 24 hours
        "f_AL": "true",      # Easy Apply only
        "f_E": "1,2",        # Internship + Entry level
        "sortBy": "DD",
    }
    return "https://www.linkedin.com/jobs/search/?" + urllib.parse.urlencode(params)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cities", nargs="+", default=["bengaluru", "chennai"])
    args = parser.parse_args()

    for city in args.cities:
        loc = LOCATIONS.get(city.lower(), city)
        print(f"\n{loc}:")
        print(build_jobs_url(loc))