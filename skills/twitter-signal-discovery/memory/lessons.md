# Lessons Learned

## Format

Each lesson follows this structure:

```markdown
### YYYY-MM-DD | [Context]
**What happened:** [What drifted, what was corrected, or what was learned]
**Rule:** [Concrete rule to apply on future runs]
```

## Entries

### 2026-06-17 | Seed rule: industry search and engagement framing
**What happened:** Cross-platform tuning made clear that public-signal work should not collapse into a sales-only or GTM-only queue. One lane is direct buyer, but the system also needs referral-channel, audience-leverage, and market-learning value.
**Rule:** Treat Twitter/X discovery as industry search and engagement. Rank direct-buy prediction separately from visibility or referral value.

### 2026-06-17 | Seed rule: first-person beats advice voice
**What happened:** Cross-platform tuning showed that first-person self-report about the author's own company, workflow, evaluation, or frustration is much more predictive than polished second-person advice posts.
**Rule:** Up-rank first-person self-report and down-rank second-person advice or third-person commentary unless the tweet still contains concrete buyer evidence.

### 2026-06-17 | Seed rule: no GTM default
**What happened:** It is easy to translate every offer into revenue or GTM language even when the offer is really about risk, operations, infrastructure, procurement, or compliance pain.
**Rule:** Start from the offer's real operating nouns and failure modes, not from sales-language reflexes.

### 2026-06-17 | Seed rule: bio clues help, but they do not prove ownership
**What happened:** Twitter/X bios and handles can improve author-fit scoring, but they are too noisy to act as the primary retrieval gate.
**Rule:** Use role and company clues after retrieval, then keep buyer confidence explicit instead of implied.

### 2026-06-17 | Seed rule: report search windows honestly
**What happened:** Public social discovery often uses broader windows to get enough volume, but the report becomes misleading if that is described as a real-time feed.
**Rule:** Always report the actor window and any stricter post-run age cutoff separately.

### 2026-06-17 | Founder search needs operator cleanup
**What happened:** Broad founder, PMF, and sales phrases on Twitter/X pulled a lot of launch spam, audience farming, GTM creators, and generic content before they pulled actual founder buying conditions.
**Rule:** For founder-stage Twitter/X searches, pair the core phrase with operator cleanup like `-has:links`, `-is:retweet`, and `min_replies:1` before judging whether the signal exists.

### 2026-06-17 | Apify X actor field shape varies
**What happened:** Live `api-ninja/x-twitter-advanced-search` results exposed author data under top-level `screen_name` and nested `user_info`, not only under canonical `author` or `user` keys.
**Rule:** Normalize Twitter/X results defensively. Support top-level and nested author fields before scoring or lane-splitting.

### 2026-06-18 | Goodput beats visibility
**What happened:** Audience relevance and hot takes were being treated too generously, even when the tweets were weak engagement opportunities.
**Rule:** Optimize Twitter/X discovery for goodput. A hit only counts as success when it exposes substantive external discussion and a credible public-engagement angle after promo, growth-bait, and slop suppression.

## Active Rules

1. Read `lessons.md` before building queries.
2. Reuse domain and URL notes as priors, not truth.
3. Treat this as industry search and engagement, not just direct-buyer hunting.
4. Keep the language tied to the real operating domain, not default GTM language.
5. Up-rank first-person self-report over advice voice.
6. Treat consultant and influencer tweets as possible referral or audience paths unless direct-buy evidence is strong.
7. Use bio and title clues after retrieval, not as the only search gate.
8. Report the real search window and sort mode honestly.
9. Use query operators to strip links, retweets, and low-conversation noise before calling a founder search empty.
10. Normalize author fields from both top-level `screen_name` and nested `user_info` shapes.
11. Visibility-only relevance does not count as success. Optimize for goodput.
