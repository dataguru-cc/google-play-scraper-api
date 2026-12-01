"""Google Play scraper API: DataGuru Python SDK example.

Runs DataGuru's Google Play APIs and prints the JSON they return:
  - Google Play Store App Details: $0.0022 per successful request ($2.20 per 1,000)
  - Google Play Store Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py playstore-app
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def playstore_app(dg):
    """Google Play Store App Details: Scrape Google Play Store app metadata, developer contact info, pricing, installs, ratings, release notes, screenshots, promo video, Data Safety privacy labels, permissions, reviews, and related apps."""
    return dg.call(
        "playstore-app",
        target="notion.id",
    )


def playstore_search(dg):
    """Google Play Store Search: Search the Google Play Store by keyword and scrape app results including package ID, title, developer, category, ratings, downloads, pricing, screenshots, and promo video."""
    return dg.call(
        "playstore-search",
        query="notion",
    )


EXAMPLES = {
    "playstore-app": playstore_app,
    "playstore-search": playstore_search,
}
DEFAULT = ['playstore-app', 'playstore-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
