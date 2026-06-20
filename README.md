# Twitter Signal Finder

Twitter Signal Finder is a Codex and Claude Code plugin for turning
an offer into real Twitter/X posts, replies, and threads that reveal
commercial opportunity in the open.

It is built for public-signal discovery, language capture, and reply planning.
Instead of guessing how an industry talks on Twitter/X, it helps you find the
posts where people are already exposing the need, the evaluation motion, the
trigger event, or the audience context that makes the offer relevant.

## What the plugin provides

- A `twitter-signal-discovery` skill under `skills/twitter-signal-discovery/`
- Query-building guidance under `references/`
- A Twitter/X-specific engagement rubric and reply-mode guide
- Skill-local memory for domain, URL, ICP, seed-pack, run-ledger, and comment notes
- ICP-specific memory notes so each offer plus buyer lens can preserve its own tuning
- A helper script to resolve and scaffold memory note paths
- A helper script to normalize mixed Apify tweet datasets into one scoring shape plus the shared goodput funnel
- Codex marketplace metadata at `.codex-plugin/plugin.json`
- Claude Code marketplace metadata at `.claude-plugin/plugin.json`

## Best for

- finding predictive public buyer signals and buying context on Twitter/X
- finding visibility-leverage threads worth engaging in
- pressure-testing whether a wedge has live Twitter/X signal
- surfacing tweets worth public replies, follows, or deeper author review
- separating raw search volume from the smaller set of truly usable threads
- learning the exact language buyers use around a hard workflow problem

## What it does

The plugin adds a research skill that:

- reads an offer URL or short offer summary
- translates the offer into predictive Twitter/X signal queries
- runs bounded Apify-backed discovery against public Twitter/X search
- filters launch spam, self-promo, hustle-content drift, and AI slop
- measures every run as `query -> seeds -> scraped threads -> external substantive discussion -> goodput opportunities -> posted engagement`
- reports the retrieval contract as `raw surfaces -> engage_now -> discard`
- splits the kept set into `direct_buyer`, `visibility_leverage`, or `discard`
- ranks the best tweets by buying prediction, fit, urgency, and engagement value
- inspects nearby thread or author context only after a hit already qualifies for engagement
- drafts thread-specific public replies or follow-up angles when asked

## Runtime requirements

This plugin ships a skill. It does not bundle its own MCP server or app
connector.

It works inside Codex by using the tools already available in the current run.

### Required

- Codex plugin support with skill loading enabled
- `python3` for the bundled helper scripts
- an authenticated local `apify` CLI session or an Apify tool surface in the
  current run

### What happens without them

- without Apify tooling, the plugin can still build the offer summary,
  predictive conditions, query sets, and ranking framework
- without live Twitter/X scraping, it should say that live discovery is blocked
  instead of pretending the run happened

## How it works

1. Read skill-local memory notes for domain, URL, ICP, seed-pack, and run-ledger tuning.
2. Break the offer into predictive conditions, trigger events, and industry language.
3. Build short Twitter/X-native query families.
4. Run bounded discovery against `api-ninja/x-twitter-advanced-search`.
5. Normalize the returned dataset into a consistent tweet shape and a ready-to-paste run-ledger row.
6. Rank tweets, penalize launch spam, self-promo, growth bait, and AI slop,
   and classify each hit into commercial outcomes plus action types.
7. Inspect nearby thread context with `apidojo/tweet-scraper` or author context
   with `apidojo/twitter-profile-scraper` only after a hit already qualifies
   for engagement and extra context will improve the reply.
8. Draft casual, thread-specific public replies or follow-up angles when asked.

## Retrieval contract

- The returned queue is `raw surfaces -> engage_now -> discard`.
- There is no watchlist or maybe-later result bucket in the published contract.
- `direct_buyer` and `visibility_leverage` are explanation lanes inside the
  kept `engage_now` set, not separate queues to babysit.

## Usage

Example prompts:

- Find Twitter/X industry signals for `https://audienti.com/exo` and show the best tweets.
- Turn this offer into Twitter/X search queries, findings, and reply angles.
- Find real Twitter/X conversations where this ICP is describing the problem.
- Run Twitter/X industry search and engagement for this offer and tell me what I should write.

## Repository layout

```text
.codex-plugin/plugin.json
.claude-plugin/plugin.json
skills/twitter-signal-discovery/SKILL.md
skills/twitter-signal-discovery/assets/finding-template.md
skills/twitter-signal-discovery/references/apify-twitter-actors.md
skills/twitter-signal-discovery/references/comment-modes.md
skills/twitter-signal-discovery/references/signal-query-framework.md
skills/twitter-signal-discovery/references/twitter-engagement-rubric.md
skills/twitter-signal-discovery/scripts/normalize_apify_search_results.py
skills/twitter-signal-discovery/scripts/resolve_memory.py
skills/twitter-signal-discovery/memory/README.md
skills/twitter-signal-discovery/memory/lessons.md
skills/twitter-signal-discovery/memory/domains/
skills/twitter-signal-discovery/memory/icps/
skills/twitter-signal-discovery/memory/run_ledgers/
skills/twitter-signal-discovery/memory/seed_packs/
skills/twitter-signal-discovery/memory/urls/
skills/twitter-signal-discovery/memory/templates/
```

## Validation

```bash
python3 /Users/williamflanagan/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py .
python3 /Users/williamflanagan/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/twitter-signal-discovery
python3 skills/twitter-signal-discovery/scripts/resolve_memory.py --url https://example.com --icp "AI startup founders"
python3 skills/twitter-signal-discovery/scripts/normalize_apify_search_results.py --input sample.json
```

The memory resolver command is a read-only smoke test when run without
`--scaffold`.

## Marketplace source

Marketplace entries can reference this repository:

```text
https://github.com/audienti/twitter-signal-finder.git
```

For the Audienti Codex marketplace catalog, the entry should use:

```json
{
  "name": "twitter-signal-finder",
  "source": {
    "source": "url",
    "url": "https://github.com/audienti/twitter-signal-finder.git"
  },
  "policy": {
    "installation": "AVAILABLE",
    "authentication": "ON_INSTALL"
  },
  "category": "Sales"
}
```

## License

Copyright (c) 2026 OMALab, Inc. All rights reserved.

This plugin is not open source. Wholesale copying, redistribution, resale, or
publication of substantial portions requires prior written permission. Fair
use, short quotations, references, summaries, links, and commentary are not
limited. Attribution to OMALab, Inc. and a link to this repository are
requested when quoting or referencing the work.
