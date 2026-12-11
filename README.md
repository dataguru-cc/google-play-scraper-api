# Google Play Scraper API

Scrape Google Play with a JSON API. This repo has working Python examples for DataGuru's Google Play scraper APIs: Google Play Store App Details and Google Play Store Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Play APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Play Store App Details](#google-play-store-app-details) | Scrape Google Play Store app metadata, developer contact info, pricing, installs, ratings, release notes, screenshots, promo video, Data Safety privacy labels, permissions, reviews, and related apps. | $0.0022 | [https://dataguru.cc/apis/playstore-app/](https://dataguru.cc/apis/playstore-app/) |
| [Google Play Store Search](#google-play-store-search) | Search the Google Play Store by keyword and scrape app results including package ID, title, developer, category, ratings, downloads, pricing, screenshots, and promo video. | $0.0012 | [https://dataguru.cc/apis/playstore-search/](https://dataguru.cc/apis/playstore-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/google-play-scraper-api.git
cd google-play-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py playstore-app
```

## Examples

Every example covers all 2 Google Play APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O google-play.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Google Play Store App Details

Scrape Google Play Store app metadata, developer contact info, pricing, installs, ratings, release notes, screenshots, promo video, Data Safety privacy labels, permissions, reviews, and related apps.

- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/app`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/playstore-app/
- Documentation: https://dataguru.cc/documentation/playstore-app/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Two-letter Google Play country code (e.g. US, GB, DE) Default: `US`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `language` | string | no | Language code (e.g. en, es, fr) Default: `en`. |
| `target` | string | yes | Google Play package ID (e.g. notion.id, com.mojang.minecraftpe) or full Google Play app details URL |

**Response fields:** `app_data`, `metrics_and_releases`, `media_and_privacy`, `about_this_app`, `data_safety`, `app_support`, `reviews`, `more_by_developer`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/playstore/app" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "notion.id"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "app_data": {
    "app_bundle_id": "1234567890",
    "app_title": "string",
    "subtitle": "string",
    "app_url": "https://example.com/...",
    "description": "string",
    "developer_name": "string",
    "developer_id": "1234567890",
    "developer_url": "https://example.com/...",
    "developer_website": "string",
    "developer_email": "user@example.com",
    "developer_address": "string",
    "developer_phone": "string",
    "category_genre": "string",
    "genres": [
      "string"
    ],
    "content_age_rating": "string",
    "content_rating_details": [
      "string"
    ],
    "price": {
      "model": "string",
      "paid_price": 0.0,
      "currency": "USD"
    },
    "in_app_purchase_range": "string",
    "contains_ads": false,
    "required_android_version": "string"
  },
  "metrics_and_releases": {
    "star_rating": 0.0,
    "total_rating_count": 0,
    "total_review_count": 0,
    "rating_breakdown": {},
    "download_bracket": "string",
    "min_installs": 0,
    "real_installs": 0,
    "current_version_number": "string",
    "release_date": "2026-01-01T12:00:00Z",
    "last_updated_date": "2026-01-01T12:00:00Z",
    "whats_new_release_notes": "string",
    "download_size_mb": 0.0
  },
  "media_and_privacy": {
    "app_icon_url": "https://example.com/...",
    "header_image_url": "https://example.com/...",
    "preview_screenshots": {
      "phone": [
        "string"
      ],
      "tablet": [
        "string"
      ]
    },
    "video_promo_link": "https://example.com/...",
    "privacy_policy_url": "https://example.com/...",
    "app_privacy_nutrition_labels": {
      "data_used_to_track_you": [
        "string"
      ],
      "data_linked_to_you": [
        "string"
      ],
      "security_practices": [
        "string"
      ]
    },
    "permissions": [
      "string"
    ]
  },
  "about_this_app": {
    "description": "string",
    "short_description": "string",
    "updated_on": "string",
    "tags": [
      "string"
    ]
  },
  "data_safety": {
    "overview": "string",
    "details_url": "https://example.com/...",
    "data_shared": [
      "string"
    ],
    "data_collected": [
      "string"
    ],
    "security_practices": [
      "string"
    ],
    "summary_items": [
      {}
    ]
  },
  "app_support": {
    "website": "string",
    "support_email": "user@example.com",
    "privacy_policy_url": "https://example.com/...",
    "about_developer": {
      "name": "string",
      "email": "user@example.com",
      "address": "string",
      "phone": "string"
    }
  },
  "reviews": {
    "user_reviews": [
      {}
    ]
  },
  "more_by_developer": [
    {}
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Play Store App Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Google Play Store Search

Search the Google Play Store by keyword and scrape app results including package ID, title, developer, category, ratings, downloads, pricing, screenshots, and promo video.

- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/playstore-search/
- Documentation: https://dataguru.cc/documentation/playstore-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Two-letter Google Play country code (e.g. US, GB) Default: `US`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `language` | string | no | Language code (e.g. en, es) Default: `en`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Google Play search URL |

**Response fields:** `search_query`, `country`, `language`, `total_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/playstore/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "notion"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_query": "string",
  "country": "string",
  "language": "string",
  "total_results": 0,
  "results": [
    {
      "position": 0,
      "app_bundle_id": "1234567890",
      "app_title": "string",
      "subtitle": "string",
      "developer_name": "string",
      "category_genre": "string",
      "app_url": "https://example.com/...",
      "app_icon_url": "https://example.com/...",
      "star_rating": 0.0,
      "download_bracket": "string",
      "content_age_rating": "string",
      "price": {
        "model": "string",
        "display_price": "string",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": false,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "string"
      ],
      "video_promo_link": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Play Store Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
