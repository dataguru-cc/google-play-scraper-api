# Google Play Scraper API

Scrape Google Play with a JSON API. This repo has working Python examples for DataGuru's Google Play scraper APIs: Google Play Store App Details and Google Play Store Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0021 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Play APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Play Store App Details](#google-play-store-app-details) | Scrape Google Play Store app metadata, developer contact info, pricing, installs, ratings, release notes, screenshots, promo video, Data Safety privacy labels, permissions, reviews, and related apps. | $0.0021 | [https://dataguru.cc/apis/playstore-app/](https://dataguru.cc/apis/playstore-app/) |
| [Google Play Store Search](#google-play-store-search) | Search the Google Play Store by keyword and scrape app results including package ID, title, developer, category, ratings, downloads, pricing, screenshots, and promo video. | $0.0021 | [https://dataguru.cc/apis/playstore-search/](https://dataguru.cc/apis/playstore-search/) |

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
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Rate limit: 100 requests/minute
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
    "app_bundle_id": "com.spotify.music",
    "app_title": "Spotify: Music and Podcasts",
    "subtitle": "Listen to songs, play podcasts, create playlists and discover music you'll love",
    "app_url": "https://play.google.com/store/apps/details?id=com.spotify.music&hl=en",
    "description": "With the Spotify music and podcast app, you can play millions of songs, albums and original podcasts for free. We have even added audiobooks, so you can enjoy thousands of stories wherever you are! Stream music and podcasts, listen to audiobooks, discover albums, playlists or even single songs for free on your mobile or tablet. Subscribe to Spotify Premium to download and listen offline wherever…",
    "developer_name": "Spotify AB",
    "developer_id": "6523013212965523194",
    "developer_url": "https://play.google.com/store/apps/developer?id=Spotify+AB",
    "developer_website": "https://www.spotify.com",
    "developer_email": "name@example.com",
    "developer_address": "Regeringsgatan 19 111 53 Stockholm Sweden",
    "developer_phone": "+1 555-0100",
    "category_genre": "Music & Audio",
    "genres": [
      "Music & Audio"
    ],
    "content_age_rating": "Teen",
    "content_rating_details": [
      "Diverse Content: Discretion Advised",
      "In-App Purchases"
    ],
    "price": {
      "model": "Free with in-app purchases",
      "paid_price": 0.0,
      "currency": "USD"
    },
    "in_app_purchase_range": "$4.99 - $203.88 per item",
    "contains_ads": true,
    "required_android_version": ""
  },
  "metrics_and_releases": {
    "star_rating": 4.35,
    "total_rating_count": 36774607,
    "total_review_count": 1860512,
    "rating_breakdown": {
      "5_star": 27520578,
      "4_star": 3113903,
      "3_star": 1318820,
      "2_star": 1074411,
      "1_star": 3746873
    },
    "download_bracket": "1B+ downloads",
    "min_installs": 1000000000,
    "real_installs": 3232404364,
    "current_version_number": "",
    "release_date": "2014-05-27",
    "last_updated_date": "2026-12-14",
    "whats_new_release_notes": "We’re always making changes and improvements to Spotify. To make sure you don’t miss a thing, just keep your Updates turned on.",
    "download_size_mb": 0.0
  },
  "media_and_privacy": {
    "app_icon_url": "https://play-lh.googleusercontent.com/IzQgYCcnCFCD08GR-3bdtcT8xzOvrNkC84avGT5CwTX2VIqmTmKKJcP_Cd4JoBOdmCMlTndlOzV6hrthg2fOWA",
    "header_image_url": "https://play-lh.googleusercontent.com/WdedaGD6EAXZgy88wZM97aIcenQ5Cqzu_IUWBMMalkZmVe2lhv_3YqIUh-6pFqLv27kZ44cQX3qxyZTXHH-S91Q",
    "preview_screenshots": {
      "phone": [
        "https://play-lh.googleusercontent.com/pcsb/AEecphaG_hASwROQamE7HVGdV3koGB3Fj9uu0RoCh--yL--PuNmQLmrsWEuyoUJ8WQcGURjn1aocol2xx0xOmRwf0T0tpERKxHw",
        "https://play-lh.googleusercontent.com/pcsb/AEecphZOkv7M35ePOqpqO-GFASA38pNWnlbbf1eMJbaWhxIgsurq4KuYulDLygek7xnSqGDwH8nbqJJ2_5IUyOMmG0ONhadMwIqY",
        "https://play-lh.googleusercontent.com/pcsb/AEecpha6QHsR4fGHR_dv6w6sAiEioBNkujykGF66tBLQjiFVSbW0C8PDekbxrMM7Oh0O9LH2hXCGthRLESzX2AbSod60Aa6j_g",
        "https://play-lh.googleusercontent.com/pcsb/AEecphbBif3EWEPsnv59Xt_9QGgMxgtIPP2vgK7H4ptNYGeeXiWDVN_GrAixhdqIdzu3VFZAIDSMR_uUm8V_NhRAorHctIrLpY0",
        "https://play-lh.googleusercontent.com/pcsb/AEecphZel-S7zCOxnIWvf3YaBiPz7GhL82puBe3rspjsGqMkpmLc3RDT54BPYNk0mD_80OJ27o5OgxM7zxDS-texLsF_f0aVhMo"
      ],
      "tablet": [
        "https://play-lh.googleusercontent.com/woHezfX1sXXqfmd6wopeoBM-PfDHDxHL9qBmOsNAR1XcqHI1EykpX7KjJE1tRjx7HCBqKHvmcngqtpRodZZFkw",
        "https://play-lh.googleusercontent.com/WJrK-Iorpkb7z9PyGRAvd3f0pDIgcawFZLdPrNBqWq3e9baO18btGYGWdcVe2zvSW6uhuvxTra3AXaCntFf4gVc",
        "https://play-lh.googleusercontent.com/xCHklLau6-IDJyGtCPuEudcmZV3E1ICvoxk4tDeStIEIS1ESH3IlwbMlbqTU5C8IdPbtlKv-fvB5Pdq_psfI",
        "https://play-lh.googleusercontent.com/IotA2RUJRvflMv0OiWuAIuRO0k-iXTLMEX2pHoCqDyKYTNmXmG0fTZfdVXTvmguRbBbfR3nquAs-ksRFzL7Drvk",
        "https://play-lh.googleusercontent.com/0t8oRKkR56JkNrYT38R25pZSy1ybphAYwUpSlq1q6oIDglOt9yU6_NGoOQxx3x5Q2DQ3Bo46G-6Ra7PEYRrC"
      ]
    },
    "video_promo_link": "",
    "privacy_policy_url": "https://www.spotify.com/legal/privacy-policy/",
    "app_privacy_nutrition_labels": {
      "data_used_to_track_you": [
        "Personal info and Device or other IDs"
      ],
      "data_linked_to_you": [
        "Location",
        "Personal info"
      ],
      "security_practices": [
        "Data is encrypted in transit",
        "You can request that data be deleted"
      ]
    },
    "permissions": [
      "Identity",
      "Contacts",
      "Location",
      "Phone",
      "Photos/Media/Files"
    ]
  },
  "about_this_app": {
    "description": "With the Spotify music and podcast app, you can play millions of songs, albums and original podcasts for free. We have even added audiobooks, so you can enjoy thousands of stories wherever you are! Stream music and podcasts, listen to audiobooks, discover albums, playlists or even single songs for free on your mobile or tablet. Subscribe to Spotify Premium to download and listen offline wherever…",
    "short_description": "Listen to songs, play podcasts, create playlists and discover music you'll love",
    "updated_on": "2026-12-14",
    "tags": [
      "#1 top free music & audio",
      "Music & Audio"
    ]
  },
  "data_safety": {
    "overview": "Safety starts with understanding how developers collect and share your data. Data privacy and security practices may vary based on your use, region, and age. The developer provided this information and may update it over time.",
    "details_url": "https://play.google.com/store/apps/datasafety?id=com.spotify.music",
    "data_shared": [
      "Personal info and Device or other IDs"
    ],
    "data_collected": [
      "Location",
      "Personal info"
    ],
    "security_practices": [
      "Data is encrypted in transit",
      "You can request that data be deleted"
    ],
    "summary_items": [
      {
        "title": "This app may share these data types with third parties",
        "detail": "Personal info and Device or other IDs"
      },
      {
        "title": "This app may collect these data types",
        "detail": "Location, Personal info and 7 others"
      }
    ]
  },
  "app_support": {
    "website": "https://www.spotify.com",
    "support_email": "name@example.com",
    "privacy_policy_url": "https://www.spotify.com/legal/privacy-policy/",
    "about_developer": {
      "name": "Spotify AB",
      "email": "name@example.com",
      "address": "Regeringsgatan 19 111 53 Stockholm Sweden",
      "phone": "+1 555-0100"
    }
  },
  "reviews": {
    "user_reviews": [
      {
        "id": "f115d486-be74-4b29-8b3f-29030bc91d60",
        "author": "Bryan Christopher",
        "rating": 2,
        "date": "2026-09-03",
        "contents": "This will be the first time in 12 yrs that I have been dissatisfied with Spotify. For about 2 months, now, Spotify has been glitching. I subscribe to premium and for a while I have to endure the music stopping between each song, often forcing me to push play or select next track. I am also unable to add songs to my playlists. The last 2 months of fiddling with my phone trying desperately to get…",
        "thumbs_up": 251,
        "app_version": "9.1.78.2218",
        "developer_reply": "Hi, we hear you. We'd recommend following the troubleshooting steps on \"Spotify pauses / music stops\" at community.spotify.com. Updating the app to the latest version might also help with not being able to add songs. If nothing works, just reach out to our Customer Service by searching “Contact Us” at support.spotify.com."
      },
      {
        "id": "b78709c5-0c66-494e-b851-fab198bcdb2c",
        "author": "Cole Hall",
        "rating": 1,
        "date": "2026-09-16",
        "contents": "as of September 2026, this app is extremely difficult to use and will not play any of my playlists through without restarting or repeating multiple times certain songs. my algorithm is getting screwed because spotify is playing songs it thinks I need to listen too many times and not playing the music I actually enjoy listening too. Although I seem to be having a lot of issues with mobile…",
        "thumbs_up": 446,
        "app_version": "9.1.78.2218",
        "developer_reply": "Hey there! Thanks for letting us know about this issue. Have you tried a quick reinstall? If the same issue persists, we'd recommend reaching out to our Customer Service at support.spotify.com. Just search “Contact Us”."
      }
    ]
  },
  "more_by_developer": [
    {
      "app_bundle_id": "com.spotify.tv.android",
      "app_title": "Spotify: Music & Podcasts",
      "developer_name": "Spotify AB",
      "star_rating": 3.9,
      "app_url": "https://play.google.com/store/apps/details?id=com.spotify.tv.android",
      "app_icon_url": "https://play-lh.googleusercontent.com/7ghCqs4kKYrQpTECddnejlSeAXgpdiiKlIghuDR869MpF5msXdPsd3gqjC6lstD_NfJkmP0LAUJTty7UACcrLw"
    },
    {
      "app_bundle_id": "fm.anchor.android",
      "app_title": "Spotify for Creators",
      "developer_name": "Spotify AB",
      "star_rating": 3.7,
      "app_url": "https://play.google.com/store/apps/details?id=fm.anchor.android",
      "app_icon_url": "https://play-lh.googleusercontent.com/LsJlnsamYWU2b65Jv47LjqbzJgfLTui6WZr35WT8-iiUY_ujGEz-CrE-YdmT6O6WiREKvAP3W4QdMxAAICkv3DM"
    },
    {
      "app_bundle_id": "com.spotify.s4a",
      "app_title": "Spotify for Artists",
      "developer_name": "Spotify AB",
      "star_rating": 3.6,
      "app_url": "https://play.google.com/store/apps/details?id=com.spotify.s4a",
      "app_icon_url": "https://play-lh.googleusercontent.com/wCwpVbMQLgoGMLyH8ouQUdWsq9W6-kpDPnwM-RteYiNQScIKE9h_Dzza8vCwMlQEzGkt90NqlkK_tygXlwWrwQ"
    }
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
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Rate limit: 100 requests/minute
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
  "search_query": "notion",
  "country": "US",
  "language": "en",
  "total_results": 38,
  "results": [
    {
      "position": 8,
      "app_bundle_id": "md.obsidian",
      "app_title": "Obsidian",
      "subtitle": "Obsidian is a powerful knowledge base that works on top of<br>a local folder of plain text Markdown files.<br><br>It is a second brain, for you, forever. Now available on the go for Android!<br><br>Features include:<br>- Customizable toolbar<br>- Pull down quick actions<br>- Graph view<br>- Share to and from Obsidian<br>- Community plugins<br>- Themes<br>- Sidebar pinning for tablet",
      "developer_name": "Dynalist Inc.",
      "category_genre": "Productivity",
      "app_url": "https://play.google.com/store/apps/details?id=md.obsidian",
      "app_icon_url": "https://play-lh.googleusercontent.com/EOc78hD6qrp266Xj7niPm_bCTBvDRLCo28VzlxvWHHGDaRPDC4kauewgaIgCurZhkqfglVjEex4Gk0QdLCnKWg",
      "star_rating": 4.5,
      "download_bracket": "5,000,000+ downloads",
      "content_age_rating": "Everyone",
      "price": {
        "model": "Free",
        "display_price": "Free",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "https://play-lh.googleusercontent.com/Clit1R4ds6j17elulTT2Ccy0UhRNTUQONDM-F8sFgHitZu0p9NGcpgA1TranKxto6ZDuFXlujdq2g8q6XXPe1LQ",
        "https://play-lh.googleusercontent.com/zBv0L2oSJ7kbHle8AhHlsWaGWO2Z3fQpVoVWnwYZHlsgJnAceFhADXFlguzYG775FRdWI9HymkNXrTYGyEU0Bg",
        "https://play-lh.googleusercontent.com/Y27-uuQXEI0Rmqy8OeR98OPFcsDOptmZcS2b4cgjFiZaf1sfhu8zE1Ff1Gku7MwYDv5aDtV-rzlBaDrLjtDG",
        "https://play-lh.googleusercontent.com/z_FCUTwNp_CQjXZzUSC9RFt0_fViaW6fJsfIS8RNCpG1iwowTLUnipTv-swRlPZvSISz_tm7zVD0JjChjUbo3w",
        "https://play-lh.googleusercontent.com/ZY3wyB4wON4ZkphslAXsTdZUCGGLanNhNL7KRzWhQh0fYye4s1Z6cHkBYlOEiF2Ie3ht4Oy4888EJ8qpFMrwjQ"
      ],
      "video_promo_link": ""
    },
    {
      "position": 10,
      "app_bundle_id": "com.google.android.calendar",
      "app_title": "Google Calendar",
      "subtitle": "Get the official Google Calendar app, for your Android phone, tablet, or Wear OS device to stay organized and plan your day. Make the most of your day with easy event creation, multiple calendars, customizable views, widgets, tasks, and more<br><br><br>With Google Calendar, you can: <br>• Get events automatically added to your Calendar from Gmail, including flight, hotel, concert, and restaurant…",
      "developer_name": "Google LLC",
      "category_genre": "Productivity",
      "app_url": "https://play.google.com/store/apps/details?id=com.google.android.calendar",
      "app_icon_url": "https://play-lh.googleusercontent.com/vEoqLbT_QkYcEaawWBRc22N6i98OUtOUpM1LmKdVs_xx7lCsUyFfV0ZiqoUXjMijUteiBhhN4K5MpoF96FRNOg",
      "star_rating": 4.6,
      "download_bracket": "10,000,000,000+ downloads",
      "content_age_rating": "Everyone",
      "price": {
        "model": "Free",
        "display_price": "Free",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "https://play-lh.googleusercontent.com/5sVZzBzch4nuyTKZoCAguLBMeUtmDEoLVw9D0SjUpLv1PTLxe6uzxvPrVz7ix6gPjiWwvdF1ljHi4SxmBfk9hw",
        "https://play-lh.googleusercontent.com/rA4cIrRVX55GU2hZOTV9AyUStDhS-TZkifhereADgF1sx416CrPoSOCVJicrHQu1gI39D_FuJ0nTezDiM4SiG7w",
        "https://play-lh.googleusercontent.com/nAad7MPK6QZYdidZsdUy_kYXh02kE_nguQeuSB7EtjNzkfAse2wKVj_J67DVTMYBOuWbSQoHCl8LeTaw9L5f",
        "https://play-lh.googleusercontent.com/z0KXKLr8DvZMaf-cokqCLAA2e3p3A24B8tpLMPUJppQ9JNit2LLXmxtdkH5hBCSz7QI8K2FHcMHI2CTYzMnOzQ",
        "https://play-lh.googleusercontent.com/lgXk86QTxH5QmaM4tsZ-AbpRIRZXlytWtiBsuv3gGOi6YFngi6Yq4q5uhJNt4AdUI8pYH_J0PNgJlPPzAdN0B80"
      ],
      "video_promo_link": ""
    },
    {
      "position": 25,
      "app_bundle_id": "study.thea.www.twa",
      "app_title": "Thea: Study Smart",
      "subtitle": "<b>Reduce Stress and Save Time with Thea—Your Smart Study Partner</b><br>Thea is your solution for smarter studying. Designed to save you time and reduce stress, Thea helps you focus on what matters most—mastering your material efficiently while leaving more time for the things you love.<br><br><b>Smarter Tools for Better Results</b><br>Thea offers a powerful set of features tailored to help…",
      "developer_name": "Thea Study",
      "category_genre": "Education",
      "app_url": "https://play.google.com/store/apps/details?id=study.thea.www.twa",
      "app_icon_url": "https://play-lh.googleusercontent.com/gpH8cA1p2a8qj36rVFa_Hkf_Tyu1hOYu65Ga8oOn8HH9D4tCwpdZqCiEeG3qF1BdRYimkI7c-oJijVbbVLB5",
      "star_rating": 4.7,
      "download_bracket": "1,000,000+ downloads",
      "content_age_rating": "Everyone 10+",
      "price": {
        "model": "Free",
        "display_price": "Free",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "https://play-lh.googleusercontent.com/qzj-ITnkPjZsO-xNBpFAv3npFgZug431D45eZ3sY5dV7XvuOOQRUuPcpWCQvYBejj6-9BYR7a_qFPg_SedmDnw",
        "https://play-lh.googleusercontent.com/j1LjZwRUQMa6QPSoyVAQkgjsKscHQz3ffj2-qavtanyoaZcsb79SWdrbgxksP1DYM9ClB-pk9wrx1aWI5Z1Q",
        "https://play-lh.googleusercontent.com/-Dm_2mYVfnAT44anZ3C6hZimwuNMgQ9xSoo3ba79SsPAUt7r1onBy0uq4wWPMglUXZJzVg05ROBY_a5LUWDGKEc",
        "https://play-lh.googleusercontent.com/IdvO4J8-dvhCY-NbzKSaob1U_eaLIBCdt178PqoH0B9VQq91458h2NHQJ4ylK11lVUjelWUSMXp7lGkVkdOQjOM",
        "https://play-lh.googleusercontent.com/Of8ZA_V1EYwVkw_S_z02hIVRB3_ZZdbvIggsXxool2W0jccFMFN6-t6lL3IBGTswQAFhn8b57Q--gbU87NNQNA"
      ],
      "video_promo_link": ""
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
