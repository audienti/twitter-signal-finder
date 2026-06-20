---
name: twitter-signal-discovery
description: Turn an offer URL or offer summary into predictive Twitter/X search queries and run Apify-backed Twitter/X discovery to find tweets and threads that signal likely buying interest, real operating need, or useful public engagement context. Use when the user asks to find conversations, signals, pain, buyer language, or reply opportunities on Twitter/X for a product, offer, or ICP.
---

# Twitter Signal Discovery

Convert an offer into ranked Twitter/X conversations that are predictive of
buyer interest and worth public engagement across the industry, not just in a
direct-buyer queue.

## Use This Skill To Produce

- A compact summary of the offer, ICP, and likely buyer language
- 8-20 Twitter/X search queries grouped by predictive signal family
- One or more bounded Apify runs using Twitter/X search actors
- Ranked tweets or threads with predictive strength, evidence, fit, and a
  reply or follow-up angle
- A track split across base direct-demand retrieval and additive
  visibility-leverage retrieval
- An outcome split across `direct_buyer`, `visibility_leverage`, or `discard`
- A surface split across `buyer_authored`, `competitor_audience`,
  `creator_audience`, `community_audience`, or `partner_audience`
- A goodput run ledger that records `query -> seeds -> scraped threads -> external substantive discussion -> goodput opportunities -> posted engagement`

## Inputs

- Prefer an offer URL. If absent, use a short offer description.
- Optional: ICP, target roles, target companies, excluded author types, time
  window, spend cap, or whether to deepen into threads or author context.

## Brand-Building Frame

- Treat this skill as a recurring industry-search and brand-building system, not a one-shot direct-buyer list.
- Dedupe exact tweets, quote-tweet clones, and repeated thread items, not authors forever.
- Repeated appearances from the same author or topic cluster can be useful when they expose fresh operator detail, visibility leverage, or buying prediction.
- Classify kept hits into repeat status:
- `net_new`
- `known_good_repeat`
- `new_voice_in_known_cluster`
- `already_engaged_surface`
- Penalize repetition only when it is the same self-promo loop, copied viral advice, or low-substance AI slop.

## Rules

- Before building queries, inspect skill-local memory under `memory/domains/`,
  `memory/urls/`, and `memory/icps/` when an ICP is present.
- Inspect the resolved `memory/seed_packs/` note before inventing fresh search terms so proven queries and author clusters get reused.
- Inspect the resolved `memory/run_ledgers/` note before spending more so the run is measured against prior goodput, not just raw recall.
- Inspect the resolved `memory/comments/` note before drafting a reply so the
  run stays aware of prior public engagement.
- Review `memory/lessons.md` first for global rules learned across prior runs.
- Treat `memory/domains/` as reusable domain tuning and `memory/urls/` as
  offer- or page-specific tuning.
- Treat `memory/icps/` as the highest-signal note for an exact `offer + buyer
  lens` pairing.
- Separate `strategy` from `surface_family`.
- Strategy answers `why this is worth engaging commercially`.
- Surface family answers `whose authored surface or audience produced the
  signal`.
- Use `buyer_authored` for direct operator tweets and
  `competitor_audience`, `creator_audience`, `community_audience`, or
  `partner_audience` when the thread matters because of adjacent audience
  access rather than direct authorship.
- Reuse stable tuning from memory unless fresh live results contradict it.
- Optimize for `goodput`, not raw relevance or visibility.
- A hit only counts as success when it exposes substantive external discussion and a credible public-engagement angle after promo, growth-bait, and slop suppression.
- The returned queue is `raw surfaces -> engage_now -> discard`.
- There is no watchlist, deepen-later, or maybe bucket in the published
  contract. If it is not worth engaging now, discard it.
- Treat this as industry search and engagement. `direct_buyer` is one lane,
  not the whole system.
- Never let competitor, influencer, partner, or adjacent-offer surface
  tracking replace direct pain, topic, symptom, or recommendation retrieval.
- A full run should usually keep one base direct-demand track such as
  `direct_buyer + buyer_authored`, then add one or more visibility-leverage
  tracks such as `visibility_leverage + creator_audience` or
  `visibility_leverage + competitor_audience`.
- The top-level question is not `is this pain`. The top-level question is
  `is this predictive that this person or company would want what we sell`.
- Search for concrete pains, symptoms, trigger events, broken workflows,
  evaluation questions, recommendation asks, and operator language, not just
  category keywords.
- Use pain, strategic planning, evaluation, governance, and recommendation
  language as evidence fields, not as separate goals. They only matter when
  they improve buying prediction.
- Do not let the query set drift toward GTM or sales language unless the offer
  is actually about GTM or sales.
- Twitter/X is crowded with self-promo and growth bait. Hard-drop launch
  threads, waitlists, newsletters, webinar pushes, agency bait, copied viral
  advice, and `DM me` CTA posts unless the user explicitly wants supply-side or
  competitor research.
- Apply a second penalty layer for low-substance AI slop, generic hot takes,
  hustle content, and engagement bait so buzzword-heavy tweets do not outrank
  real buyer signals.
- Start with domain nouns plus workflow language, then narrow using the
  language that actually surfaces useful tweets.
- Keep the first pass cheap. Do not deepen into full threads or author history
  until tweets are promising.
- Treat Twitter/X as signal discovery. It is evidence of language and urgency,
  not proof of TAM.
- Always report the search window used, whether it was `Latest`, `Top`, or a
  mixed search, and any stricter post-run age cutoff applied.
- If an ICP is provided, use it as a scoring prior, not a hard gate.
- Prefer role and seniority words as post-run scoring signals, not as the main
  search phrase. On Twitter/X, bios are useful clues but they do not prove
  ownership of the problem.
- Separate `post fit` from `author fit`. A tweet can be highly relevant even
  when the author's exact buyer status is unclear.
- Report whether each kept hit is `net new`, `repeat from known-good cluster`,
  or `already engaged in this cluster`.
- Higher-seniority buyers are less likely to rant at length and more likely to
  express pain through pointed questions, decision tradeoffs, vendor complaints,
  or comments on strategic transitions.
- First-person self-report is usually the strongest linguistic evidence of a
  real signal. Second-person advice language is much more likely to be
  consultant content, thought leadership, or generic teaching unless it also
  includes concrete self-report.
- Separate `direct-sale prediction` from `visibility value`.
  Consultant, influencer, and advisor tweets can still be useful for
  audience-leverage or referral-channel thinking while being weak direct-sale
  signals.
- When the strategy is `visibility_leverage`, prefer
  seeded named competitors, creators, consultants, communities, or partners
  before inventing wider open-search queries.
- Normalize mixed dataset shapes before scoring. Different Twitter/X actors
  return different keys for the same concepts.
- After ranking, classify each surviving hit into an action type:
  `engage_now` or `discard`.
- Default to `engage_now` when a useful public contribution is possible.
- When asked for a reply, write a tweet-specific reply that references concrete
  facts from the post and gives real help. Do not generate generic example replies.
- Do not reuse the same reply angle against the same author, thread, or topic
  cluster when the comment log shows it was used recently.
- Before drafting a reply, classify the post using
  `references/comment-modes.md`.
- Replies should sound like a practitioner, not a marketer: casual, concrete,
  and useful. Avoid pitches unless the user explicitly wants a commercialization
  pass.
- Prefer 1-3 short paragraphs over one dense block.
- Avoid em dashes, semicolons, and colon-heavy phrasing in drafted replies
  because they read overly polished or AI-shaped.
- Prefer plainspoken wording over compressed, high-density phrasing.
- Hard-drop obvious self-promo, hiring spam, hashtag stuffing, quote-farming,
  copied engagement bait, and botlike repetition unless the user explicitly
  wants those.
- Down-rank authors who repeatedly surface but mainly through recycled
  influencer content, audience farming, or low-substance posting.
- Verify the live Actor schema before running the scraper.
- Prefer the Apify tool surface when it is available in the current run.
- Otherwise use an authenticated `apify` CLI session.
- Use the result template in `assets/finding-template.md`.

## Workflow

1. Inspect memory.
   - Read `memory/lessons.md` first.
   - Resolve the base direct-demand track first.
   - Then resolve additive surface tracks one by one so buyer-authored pain
     priors and audience-surface priors stay separate.
   - If a URL is available, run
     `python3 scripts/resolve_memory.py --url "<offer_url>" --icp "<icp>" --strategy "<strategy>" --surface-family "<surface_family>" --scaffold`
     when an ICP is present, otherwise omit `--icp`.
   - Use the script output to find the matching domain note and URL note.
   - If an ICP note exists, treat it as the primary prior for that exact run
     shape.
   - Use the same script output to find the seed-pack, run-ledger, and comment
     notes for the exact strategy and surface-family combination being tuned.
   - Treat these notes as priors, not truth. Live results can override them.

2. Read the offer.
   - Open the URL or inspect the provided summary.
   - Extract: ICP, promised outcome, broken alternatives, costly symptoms,
     urgency triggers, and named tools or competitors.

3. Translate the offer into predictive signal primitives.
   - Build 3-6 concrete situations that would make a buyer more likely to want
     the offer.
   - Build the phrases prospects would tweet when they are in those situations.
   - Build adjacent symptom phrases, trigger-event phrases, evaluation phrases,
     recommendation asks, and tool-complaint phrases.
   - If an ICP is given, extract the strongest observable proxies: role words,
     bio words, company type, company stage, workflow, ownership, and urgency
     triggers.
   - Use `references/signal-query-framework.md`.

4. Build query families.
   - Build the retrieval stack in this order:
   - base direct-demand track: pain, topic, symptom, trigger-event,
     recommendation, and evaluation retrieval from likely buyer-authored
     surfaces
   - additive visibility-leverage tracks: competitors, influencers, consultants,
     communities, partners, or adjacent offers speaking to the same audience
   - Do not drop the base direct-demand track just because a surface track
     exists.
   - Build a surface map before expanding open search:
   - `buyer_authored`: direct operators or likely buyers talking about their
     own situation
   - `competitor_audience`: competitor founders, vendors, or adjacent offers
     with overlapping buyer audiences
   - `creator_audience`: consultants, advisors, educators, or influencers
   - `community_audience`: group, event, or media surfaces where the ICP
     gathers
   - `partner_audience`: service or tooling partners who touch the workflow
   - If the motion is `visibility_leverage`, start from
     named surface seeds first and only then widen into open query families.
   - Create 2-4 searches for each family:
   - recommendation or alternatives
   - comparison or shortlist
   - broken workflow or complaint
   - operator question or ask
   - trigger event or urgency
   - tool, vendor, or counterpart complaint
   - strategic transition or scaling limit
   - Add at least one operator-shaped variant when the raw phrase is noisy:
     `lang:en`, quoted phrases, `-is:retweet`, `min_replies:1`, `from:`,
     `to:`, or `filter:replies` when appropriate.
   - Do not default to literal title-led searches like `director of IT` or
     `founder` when the goal is buyer signal discovery.
   - Keep searches short and human. Prefer phrases users would post, not
     internal positioning copy.

5. Choose the search shape.
   - Discovery mode defaults:
   - primary actor: `api-ninja/x-twitter-advanced-search`
   - `numberOfTweets=20` to `40`
   - `search_type="Latest"` for engagement hunts, or `Top` when mining older
     language patterns
   - `contentLanguage="en"`
   - `tweetTypesExclude=["retweets"]`
   - `timeWithinTime="14d"` to `"30d"` unless the user wants a different window
   - Fallback search defaults:
   - actor: `apidojo/tweet-scraper`
   - `searchTerms=[...]`
   - `sort="Latest + Top"`
   - `tweetLanguage="en"`
   - `maxItems=20` to `50`
   - Deepening mode defaults:
   - thread deepening with `apidojo/tweet-scraper`
   - use `conversationIds` or `startUrls` with shortlisted tweet URLs
   - `maxItems=20` to `100`
   - author deepening with `apidojo/twitter-profile-scraper`
   - use `twitterHandles` for shortlisted authors
   - `getReplies=true`
   - `getAboutData=true` when author context matters
   - `maxItems=40` to `100`
   - Do not deepen by default. Only deepen when the tweet itself looks worth
     engaging or when author-level fit is unclear.

6. Run the Actor.
   - Fetch schema and confirm any field changes against
     `references/apify-twitter-actors.md`.
   - If the Apify tool surface is available:
   - use the equivalent actor-details, actor-run, and dataset-items flow
   - keep the first pass bounded with a small spend cap when supported
   - If the Apify tool surface is not available but the `apify` CLI is
     authenticated:
   - run
     `apify actors info api-ninja/x-twitter-advanced-search --input`
     to confirm the discovery schema
   - save the actor input JSON to a local file
   - run
     `apify call api-ninja/x-twitter-advanced-search --input-file <input.json> --silent --json`
   - inspect the returned run metadata and fetch items with
     `apify datasets get-items <datasetId>`
   - save dataset items to a local JSON file
   - run
     `python3 scripts/normalize_apify_search_results.py --input <dataset.json>`
   - For thread deepening, use `apidojo/tweet-scraper` with `conversationIds`
     or `startUrls`.
   - For author deepening, use `apidojo/twitter-profile-scraper` with
     `twitterHandles`.
   - If neither path exists, say that live Twitter/X scraping is blocked and
     stop instead of pretending the run happened.

7. Rank and filter.
   - Start with hard exclusions:
   - explicit self-promo or demand-gen threads for the author's own service
   - official brand or vendor account content
   - launch posts, waitlists, giveaway threads, webinars, newsletters, or
     direct CTA threads
   - hiring posts, recruiter posts, or job-share posts
   - copied viral advice, AI wrapper hype, or generic hot takes with no
     operating detail
   - identical repost spam or quote-farming bait
   - Then classify each surviving tweet on:
   - `signal family`
   - `buyer seniority`
   - `expression mode`
   - `speaker perspective`
   - `surface family`
   - `commercial class`
   - Then score each surviving tweet on:
   - offer relevance
   - post-level ICP fit
   - author-level buyer likelihood
   - ownership likelihood
   - timing or urgency
   - operator or strategic detail
   - engagement opportunity
   - buying prediction
   - visibility value
   - Use explicit evidence only: bio clues, company clues, tweet content,
     workflow nouns, tool mentions, trigger events, question structure, and
     thread context.
   - Use this speaker-perspective guide:
   - `first_person_self_report`: `I`, `we`, `our team`, `our company`, or
     similar language describing lived conditions, active evaluation, or a real
     operating change
   - `second_person_advice`: `you`, `founders need to`, `teams should`, or
     similar teaching language that often signals advisory or thought-leadership
     content
   - `third_person_commentary`: general market commentary, trend analysis, or
     outside observation about what other companies are doing
   - Up-rank first-person self-report and penalize second-person advice or
     third-person commentary unless they still contain concrete evidence that
     predicts buying interest.
   - Use this commercial-path guide:
   - `direct_buyer`: the author or company appears likely to want the offer
     directly
   - `visibility_leverage`: the post is worth engaging because the audience,
     thread, or nearby operator discussion can build visibility with the right
     market even if the author is not a direct buyer
   - `discard`: no commercial value worth acting on
   - Second-person advice tweets from consultants, advisors, or category
     influencers usually belong in `visibility_leverage`, not `direct_buyer`,
     unless there is direct evidence that they are also a buyer.
   - Also assign repeat status:
   - `net_new`
   - `known_good_repeat`
   - `new_voice_in_known_cluster`
   - `already_engaged_surface`
   - Apply title and seniority scoring after retrieval. Up-rank authors whose
     bios indicate likely buyer ownership, such as `Founder`, `Co-founder`,
     `CIO`, `Head of Procurement`, `VP Operations`, `Risk`, `AML`, `Credit`,
     `Sourcing`, `Infrastructure`, or similar domain ownership patterns.
   - If the author cannot be classified, keep the tweet if the tweet itself is
     still predictive and the context is strong.
   - Use this prediction scale:
   - `strong`: strong evidence the author or company is likely to want the
     offer soon as a direct buyer
   - `moderate`: meaningful evidence of fit or need, but not enough to assume
     near-term direct appetite
   - `weak`: useful language, audience, or adjacent context, but low direct
     sale prediction
   - Thread quality matters. Useful peer replies can up-rank a terse original
     tweet when they reveal real operating context.

8. Draft replies or follow-up suggestions.
   - Use `references/comment-modes.md` and
     `references/twitter-engagement-rubric.md`.
   - Write casual, thread-aware replies.
   - Reference concrete facts from the tweet or thread.
   - Avoid generic praise, pitches, AI disclaimers, and `Great thread` openers.
   - Keep the reply useful enough that it would still make sense if the offer
     did not exist.
   - If the user wants a commercial follow-up, suggest it only after the public
     contribution is credible.
   - For each shortlisted hit, report the repeat status alongside the suggested
     reply or follow-up.
   - Report the shared goodput funnel:
   - `query count`
   - `seed count`
   - `scraped threads`
   - `external substantive discussion`
   - `goodput opportunities`
   - `posted engagement`
   - Report the track split clearly so direct pain/topic opportunities stay
     separate from competitor, influencer, and audience-surface opportunities.
   - Report the outcome split and surface split clearly so direct-buyer,
     visibility-leverage, and competitor or creator motions do not get blended
     together.

9. Update memory when new tuning becomes durable.
   - If a live run surfaces reusable query winners, drift patterns, or
     outcome-splitting lessons, update the relevant note under `memory/`.
   - Update the seed-pack note when a query, author cluster, or surface family
     proves durable enough to reuse.
   - Update the run-ledger note after every live run using the normalizer
     output so all future comparisons use the same funnel.
   - Update the comment note when a reply is drafted, posted, edited, ignored,
     or gets a meaningful response.
   - Record which authors or clusters deserve active follow-up after posting and which repeats are
     useful versus repetitive noise.
   - Prefer:
   - `lessons.md` for global rules
   - `domains/` for reusable company or industry tuning
   - `urls/` for page-specific tuning
   - `icps/` for exact offer plus buyer-lens tuning

## Output

Use `assets/finding-template.md`.

Also include:

- `goodput`: `query count`, `seed count`, `scraped threads`, `external substantive discussion`, `goodput opportunities`, `posted engagement`, and the primary failure mode
- `track split`: counts for `direct_demand` and `visibility_leverage`
- `outcome split`: counts for `direct_buyer`, `visibility_leverage`, and `discard`
- `surface split`: counts for `buyer_authored`, `competitor_audience`,
  `creator_audience`, `community_audience`, and `partner_audience`
- `repeat status` for each kept hit
- `net new vs repeat` summary across the shortlist
- `active follow-up surfaces` where we already posted and should re-check replies
- `comment tracking` note path and any entries that should be added or updated
- `run ledger` path and the row that should be appended
