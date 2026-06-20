# Apify Twitter/X Actor Notes

Use this file to verify the live search and deepening actors before running
Twitter/X signal discovery.

These notes were grounded against live `apify` CLI checks on 2026-06-17.

## Primary Actors

### 1. Discovery

Actor:

```text
api-ninja/x-twitter-advanced-search
```

Purpose:

- broad query-based discovery
- supports native Twitter/X search operators in `query`
- also exposes dedicated user, content, engagement, type, and time filters

Verify schema:

```bash
apify actors info api-ninja/x-twitter-advanced-search --input
```

Key input fields observed live:

- `query`
- `search_type`
- `numberOfTweets`
- `scrapeAll`
- `usersFromUsers`
- `usersToUsers`
- `usersMentionUsers`
- `usersExcludeFromUsers`
- `contentLanguage`
- `contentKeywords`
- `contentExactPhrases`
- `contentExcludeKeywords`
- `contentHashtags`
- `tweetTypes`
- `tweetTypesExclude`
- `engagementMinRetweets`
- `engagementMinLikes`
- `engagementMinReplies`
- `engagementHasEngagement`
- `timeSince`
- `timeUntil`
- `timeWithinTime`

Discovery default:

```json
{
  "query": "\"vendor renewal\" lang:en -is:retweet",
  "search_type": "Latest",
  "numberOfTweets": 20,
  "contentLanguage": "en",
  "tweetTypesExclude": ["retweets"],
  "timeWithinTime": "14d"
}
```

Notes from the live schema check:

- `numberOfTweets` has a minimum of `20`.
- This is the best primary actor for discovery because it can combine native
  query operators with structured filters.
- It is a strong fit for first-pass search when you want to vary between
  `Latest`, `Top`, and tighter time filters without rewriting the whole flow.

Typical call flow:

```bash
apify call api-ninja/x-twitter-advanced-search --input-file input.json --silent --json
apify datasets get-items <datasetId> > search-results.json
python3 scripts/normalize_apify_search_results.py --input search-results.json
```

### 2. Thread Deepening And Search Fallback

Actor:

```text
apidojo/tweet-scraper
```

Purpose:

- fallback search when the primary actor underdelivers
- thread deepening via `conversationIds`
- tweet-URL deepening via `startUrls`
- handle-based or mention-based follow-up searches

Verify schema:

```bash
apify actors info apidojo/tweet-scraper --input
```

Key input fields observed live:

- `startUrls`
- `searchTerms`
- `twitterHandles`
- `conversationIds`
- `maxItems`
- `sort`
- `tweetLanguage`
- `author`
- `inReplyTo`
- `mentioning`
- `minimumRetweets`
- `minimumFavorites`
- `minimumReplies`
- `start`
- `end`

Fallback search default:

```json
{
  "searchTerms": [
    "\"vendor renewal\""
  ],
  "sort": "Latest + Top",
  "tweetLanguage": "en",
  "maxItems": 30
}
```

Thread deepening default:

```json
{
  "conversationIds": [
    "1234567890123456789"
  ],
  "maxItems": 50
}
```

Notes from the live schema check:

- `sort="Latest + Top"` can increase coverage but may return duplicates, so
  dedupe the normalized result set.
- This is the easiest actor to use once you already know the tweet URL or
  `conversationId`.
- It is also a practical fallback if the advanced-search actor finds too little
  volume for a narrow query.

### 3. Author Deepening

Actor:

```text
apidojo/twitter-profile-scraper
```

Purpose:

- inspect shortlisted authors more deeply
- gather recent tweets and replies
- pull richer profile metadata when author fit is unclear

Verify schema:

```bash
apify actors info apidojo/twitter-profile-scraper --input
```

Key input fields observed live:

- `startUrls`
- `twitterHandles`
- `start`
- `end`
- `includeNativeRetweets`
- `getReplies`
- `minReplyCount`
- `getAboutData`
- `maxItems`

Author deepening default:

```json
{
  "twitterHandles": [
    "example"
  ],
  "getReplies": true,
  "getAboutData": true,
  "maxItems": 50
}
```

Notes from the live schema check:

- Use this after shortlisting. It is not the cheapest first-pass actor.
- `getReplies=true` is useful when the author's replies show more real operating
  context than the original tweet alone.

## Search Strategy Implications

- Pass 1 should stay on `api-ninja/x-twitter-advanced-search`.
- Pass 2 should deepen only the best threads with `apidojo/tweet-scraper`.
- Use `twitter-profile-scraper` only after an author is worth closer review.
- Query shaping matters more than actor complexity. If the query is too broad,
  Twitter/X will hand you hustle content, launch spam, growth advice, and AI
  slop before it gives you buyer signal.
- Bio and role clues are useful after retrieval, but they are too weak to act
  as the only gate.
- Always report the real search window and whether the run used `Latest`,
  `Top`, or `Latest + Top`.
