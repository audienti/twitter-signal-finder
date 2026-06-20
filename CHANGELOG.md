# Changelog

## 0.1.1 - 2026-06-20

- Published the user-facing plugin surface as Twitter Signal Finder.
- Tightened the publish contract to `raw surfaces -> engage_now -> discard`.
- Added marketplace-source documentation for Audienti marketplace publishing.

## 0.1.0 - 2026-06-17

Initial release.

- Added a standalone `twitter-signal-discovery` skill under
  `skills/twitter-signal-discovery/`.
- Set the v1 retrieval path to Apify-backed public Twitter/X search:
  `api-ninja/x-twitter-advanced-search` for discovery,
  `apidojo/tweet-scraper` for thread deepening and search fallback, and
  `apidojo/twitter-profile-scraper` for author context.
- Added a normalizer script for heterogeneous Apify tweet datasets so search
  and deepening output can be scored on one shape.
- Added Twitter/X-specific filtering rules for self-promo, launch spam,
  hustle-content drift, and AI slop.
- Added skill-local memory scaffolding for global lessons plus domain-, URL-,
  and ICP-specific tuning.
