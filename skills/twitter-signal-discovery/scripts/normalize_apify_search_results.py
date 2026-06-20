#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


FIRST_PERSON_RE = re.compile(r"\b(i|we|my|our|me|us)\b", re.IGNORECASE)
SECOND_PERSON_RE = re.compile(r"\b(you|your|yours)\b", re.IGNORECASE)
REQUEST_RE = re.compile(
    r"\b(looking for|recommend|recommendation|what are you using|need help|struggling|any advice|anyone using|need a tool)\b",
    re.IGNORECASE,
)
PAIN_RE = re.compile(
    r"\b(broken|manual|slow|friction|painful|stuck|vendor|renewal|delay|outage|risk|approval|support)\b",
    re.IGNORECASE,
)
STRATEGIC_RE = re.compile(
    r"\b(evaluating|shortlist|compare|comparison|budget|planning|migration|transition|governance|decisioning)\b",
    re.IGNORECASE,
)
PROMO_RE = re.compile(
    r"\b(dm me|book a demo|link in bio|newsletter|waitlist|launching|launched|free trial|join us|beta trials?|request access|reach out|link to full analysis below|our new article|read the full analysis)\b",
    re.IGNORECASE,
)
HIRING_RE = re.compile(
    r"\b(hiring|open role|open position|job opening|apply now)\b",
    re.IGNORECASE,
)
AI_SLOP_RE = re.compile(
    r"\b(10x|thought leader|game changer|vibe coded|vibecoded|agentic|unlock|revolutionize|disrupt|guru)\b",
    re.IGNORECASE,
)
CONSULTANT_RE = re.compile(
    r"\b(consultant|advisor|fractional|agency|coach|creator|influencer|speaker|bootcamp)\b",
    re.IGNORECASE,
)
AUDIENCE_BUILDING_RE = re.compile(
    r"\b(founder roll call|share your startup|drop your startup|what are you building|let's connect|support fellow builders|looking to connect with|tell me about your product|what's a channel that quietly worked for you)\b",
    re.IGNORECASE,
)
GROWTH_BAIT_RE = re.compile(
    r"\b(tier list|growth channel|growth hack|build(?:ing)? in public|weekly recap)\b",
    re.IGNORECASE,
)
ANNOUNCEMENT_RE = re.compile(
    r"\b(officially launch|proud to|welcome to|we just made our first sales hire|we hit \d|another week of building in public)\b",
    re.IGNORECASE,
)
BUSINESS_CONTEXT_RE = re.compile(
    r"\b(qbr|scorecard|renewal|renewals|procurement|purchasing|supplier|suppliers|fulfillment|support portal|support case|support cases|ticket|tickets|escalation|escalations|contract|contracts|compliance|budget|approval|approvals|purchase order|purchase orders|rfp|operations|infrastructure|colo|colocation|data center|credit risk|underwriting|aml|risk team|vendor management|vendor governance|vendor performance)\b",
    re.IGNORECASE,
)
BUSINESS_ROLE_RE = re.compile(
    r"\b(founder|co-founder|ceo|cfo|coo|cto|cmo|cpo|ciso|cio|vp|vice president|director|head of|lead|manager|procurement|purchasing|operations|sourcing|supply chain|infrastructure|it\b|risk|aml|credit|compliance)\b",
    re.IGNORECASE,
)
URL_RE = re.compile(r"https?://\S+")
QUERY_TOKEN_RE = re.compile(r"[a-z0-9]{3,}")
QUERY_STOPWORDS = {
    "lang",
    "with",
    "this",
    "that",
    "using",
    "latest",
    "search",
    "query",
    "tweets",
    "tweet",
    "week",
    "month",
    "year",
    "days",
    "retweet",
    "replies",
}
BROAD_QUERY_TOKENS = {
    "vendor",
    "vendors",
    "supplier",
    "suppliers",
    "management",
    "performance",
    "support",
    "scorecard",
    "governance",
    "review",
    "leverage",
    "accountability",
    "tool",
    "tools",
    "software",
    "system",
    "systems",
    "platform",
    "platforms",
}


def load_items(path: str | None) -> list[dict]:
    if path:
        payload = Path(path).read_text()
    else:
        payload = sys.stdin.read()
    data = json.loads(payload or "[]")
    if not isinstance(data, list):
        raise ValueError("Expected a JSON array of Apify dataset items.")
    return [item for item in data if isinstance(item, dict)]


def load_sidecar_queries(path: str | None) -> list[str]:
    if not path:
        return []
    sidecar_path = Path(path).with_name("input.json")
    if not sidecar_path.exists():
        return []
    try:
        data = json.loads(sidecar_path.read_text())
    except (OSError, json.JSONDecodeError):
        return []
    query = data.get("query")
    if isinstance(query, str) and query.strip():
        return [query.strip()]
    search_terms = data.get("searchTerms")
    if not isinstance(search_terms, list):
        return []
    return [str(term).strip() for term in search_terms if str(term).strip()]


def pick(*values):
    for value in values:
        if value not in (None, "", [], {}):
            return value
    return None


def as_int(value) -> int | None:
    if value in (None, "", False):
        return None
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, (int, float)):
        return int(value)
    try:
        return int(str(value).replace(",", "").strip())
    except (TypeError, ValueError):
        return None


def nested_value(item: dict, *paths: tuple[str, ...]):
    for path in paths:
        current = item
        ok = True
        for key in path:
            if not isinstance(current, dict) or key not in current:
                ok = False
                break
            current = current[key]
        if ok and current not in (None, "", [], {}):
            return current
    return None


def clean_text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        value = json.dumps(value, sort_keys=True)
    return str(value).strip()


def extract_text(item: dict) -> str:
    value = pick(
        item.get("text"),
        item.get("fullText"),
        item.get("tweetText"),
        item.get("rawContent"),
        item.get("content"),
        nested_value(item, ("tweet", "text")),
        nested_value(item, ("legacy", "full_text")),
    )
    return clean_text(value)


def extract_query_label(item: dict) -> str | None:
    value = pick(
        item.get("_query_file"),
        item.get("searchTerm"),
        item.get("searchQuery"),
        item.get("inputQuery"),
        item.get("query"),
        nested_value(item, ("metadata", "searchTerm")),
        nested_value(item, ("metadata", "query")),
    )
    if isinstance(value, dict):
        return json.dumps(value, sort_keys=True)
    text = clean_text(value)
    return text or None


def effective_query_labels(item: dict, sidecar_queries: list[str]) -> list[str]:
    label = extract_query_label(item)
    if label:
        return [label]
    return sidecar_queries


def extract_url(item: dict) -> str | None:
    value = pick(
        item.get("url"),
        item.get("twitterUrl"),
        item.get("tweetUrl"),
        item.get("permanentUrl"),
        nested_value(item, ("tweet", "url")),
    )
    text = clean_text(value)
    return text or None


def extract_id(item: dict, url: str | None, text: str) -> str:
    value = pick(
        item.get("id"),
        item.get("tweetId"),
        item.get("rest_id"),
        nested_value(item, ("tweet", "id")),
        nested_value(item, ("legacy", "id_str")),
        url,
        text[:120],
    )
    return clean_text(value)


def extract_author(item: dict) -> dict:
    author = pick(
        item.get("author"),
        item.get("user"),
        item.get("user_info"),
        item.get("owner"),
        item.get("account"),
        nested_value(item, ("tweet", "author")),
        {},
    )
    if not isinstance(author, dict):
        author = {}

    handle = pick(
        item.get("screen_name"),
        item.get("username"),
        item.get("screenName"),
        item.get("twitterHandle"),
        author.get("username"),
        author.get("screen_name"),
        author.get("screenName"),
        author.get("handle"),
        nested_value(item, ("user", "legacy", "screen_name")),
    )
    name = pick(
        item.get("name"),
        item.get("authorName"),
        author.get("name"),
        author.get("displayName"),
        author.get("fullName"),
        nested_value(item, ("user", "legacy", "name")),
    )
    bio = pick(
        item.get("authorDescription"),
        item.get("description"),
        author.get("description"),
        author.get("bio"),
        author.get("headline"),
        nested_value(item, ("user", "legacy", "description")),
    )

    return {
        "handle": clean_text(handle) or None,
        "name": clean_text(name) or None,
        "bio": clean_text(bio) or None,
    }


def extract_metrics(item: dict) -> dict:
    return {
        "replyCount": as_int(
            pick(
                item.get("replyCount"),
                item.get("replies"),
                nested_value(item, ("public_metrics", "reply_count")),
                nested_value(item, ("metrics", "replies")),
            )
        ),
        "retweetCount": as_int(
            pick(
                item.get("retweetCount"),
                item.get("retweets"),
                nested_value(item, ("public_metrics", "retweet_count")),
                nested_value(item, ("metrics", "retweets")),
            )
        ),
        "likeCount": as_int(
            pick(
                item.get("likeCount"),
                item.get("favoriteCount"),
                item.get("favorites"),
                nested_value(item, ("public_metrics", "like_count")),
                nested_value(item, ("metrics", "likes")),
            )
        ),
        "quoteCount": as_int(
            pick(
                item.get("quoteCount"),
                item.get("quotes"),
                nested_value(item, ("public_metrics", "quote_count")),
                nested_value(item, ("metrics", "quotes")),
            )
        ),
        "viewCount": as_int(
            pick(
                item.get("viewCount"),
                item.get("views"),
                nested_value(item, ("public_metrics", "impression_count")),
                nested_value(item, ("metrics", "views")),
            )
        ),
    }


def speaker_perspective(text: str) -> str:
    if FIRST_PERSON_RE.search(text):
        return "first_person_self_report"
    if SECOND_PERSON_RE.search(text):
        return "second_person_advice"
    return "third_person_commentary"


def is_substantive_text(text: str) -> bool:
    normalized = clean_text(URL_RE.sub("", text))
    if len(normalized) < 35:
        return False
    return len(normalized.split()) >= 7


def query_label_match(text_tokens: set[str], label: str) -> bool:
    normalized = clean_text(label).lower()
    if not normalized:
        return True
    if "http://" in normalized or "https://" in normalized:
        return True
    anchor_tokens = {
        token
        for token in QUERY_TOKEN_RE.findall(normalized)
        if token not in QUERY_STOPWORDS
    }
    if not anchor_tokens:
        return True
    matched_tokens = anchor_tokens & text_tokens
    specific_tokens = anchor_tokens - BROAD_QUERY_TOKENS
    if specific_tokens:
        return bool(specific_tokens & text_tokens)
    minimum_overlap = 3 if len(anchor_tokens) >= 3 else len(anchor_tokens)
    return len(matched_tokens) >= minimum_overlap


def query_anchor_match(text: str, labels: list[str]) -> bool:
    if not labels:
        return True
    text_tokens = set(QUERY_TOKEN_RE.findall(clean_text(text).lower()))
    return any(query_label_match(text_tokens, label) for label in labels)


def classify_commercial_path(
    *,
    request_signal: bool,
    pain_signal: bool,
    strategic_signal: bool,
    root_operator_signal: bool,
    has_external_substantive_discussion: bool,
    promotional: bool,
    hiring: bool,
    ai_slop: bool,
    growth_bait: bool,
    audience_building: bool,
    announcement_like: bool,
) -> str:
    if (
        promotional
        or hiring
        or ai_slop
        or growth_bait
        or audience_building
        or announcement_like
        or not has_external_substantive_discussion
    ):
        return "discard"
    if request_signal or pain_signal or strategic_signal or root_operator_signal:
        return "direct_buyer"
    return "visibility_leverage"


def choose_action_type(
    *,
    commercial_path: str,
    anchor_match: bool,
    query_context_present: bool,
    business_surface: bool,
    request_signal: bool,
    strategic_signal: bool,
    perspective: str,
    conversation_backed: bool,
    root_operator_signal: bool,
) -> str:
    if commercial_path == "discard" or not business_surface:
        return "discard"
    if query_context_present and not anchor_match:
        return "discard"
    if (
        not query_context_present
        and not request_signal
        and not strategic_signal
        and not (perspective == "first_person_self_report" and conversation_backed)
    ):
        return "discard"
    if not conversation_backed and not root_operator_signal:
        return "discard"
    return "engage_now"


def failure_mode(flags: dict, conversation_backed: bool) -> str:
    if (
        flags["isPromotional"]
        or flags["isHiring"]
        or flags["isGrowthBaitLikely"]
        or flags["isAudienceBuildingLikely"]
        or flags["isAnnouncementLikely"]
    ):
        return "promo_or_growth_bait"
    if flags["isAiSlopLikely"]:
        return "ai_slop_or_hot_take"
    if flags["isVisibilityOnly"]:
        return "visibility_without_goodput"
    if not flags["rootOperatorSignal"] and not conversation_backed:
        return "no_substantive_discussion"
    return "goodput_candidate"


def normalize_item(item: dict, sidecar_queries: list[str]) -> dict:
    text = extract_text(item)
    url = extract_url(item)
    author = extract_author(item)
    metrics = extract_metrics(item)
    perspective = speaker_perspective(text)

    in_reply_to = pick(
        item.get("inReplyToScreenName"),
        item.get("inReplyToUsername"),
        item.get("inReplyToUser"),
        nested_value(item, ("legacy", "in_reply_to_screen_name")),
    )
    quoted_tweet_id = pick(
        item.get("quotedStatusId"),
        item.get("quotedTweetId"),
        item.get("quotedTweetID"),
    )
    retweeted = bool(
        pick(
            item.get("isRetweet"),
            item.get("retweeted"),
            nested_value(item, ("legacy", "retweeted")),
        )
    )

    request_signal = bool(REQUEST_RE.search(text))
    pain_signal = bool(PAIN_RE.search(text))
    strategic_signal = bool(STRATEGIC_RE.search(text))
    promotional = bool(PROMO_RE.search(text))
    hiring = bool(HIRING_RE.search(text))
    ai_slop = bool(AI_SLOP_RE.search(text)) or text.count("#") >= 5
    consultant_like = bool(CONSULTANT_RE.search(author["bio"] or ""))
    business_context = bool(BUSINESS_CONTEXT_RE.search(text))
    author_business_role = bool(BUSINESS_ROLE_RE.search(author["bio"] or ""))
    # ponytail: blunt business-surface gate; widen only when real false negatives show up.
    business_surface = business_context or author_business_role
    audience_building = bool(AUDIENCE_BUILDING_RE.search(text))
    growth_bait = bool(GROWTH_BAIT_RE.search(text))
    announcement_like = bool(ANNOUNCEMENT_RE.search(text))
    visibility_only = (
        (
            perspective == "second_person_advice"
            and consultant_like
            and not request_signal
            and not pain_signal
        )
        or audience_building
        or (growth_bait and not request_signal and not pain_signal)
        or (announcement_like and not request_signal and not pain_signal)
    )
    root_operator_signal = (
        business_surface
        and
        is_substantive_text(text)
        and (
            request_signal
            or strategic_signal
            or (pain_signal and perspective == "first_person_self_report")
        )
        and not audience_building
        and not growth_bait
        and not announcement_like
    )
    conversation_backed = bool((metrics["replyCount"] or 0) >= 2 or in_reply_to)
    credible_root_discussion = (
        root_operator_signal
        and not promotional
        and not hiring
        and not ai_slop
        and not growth_bait
        and not audience_building
        and not announcement_like
    )
    has_external_substantive_discussion = (
        credible_root_discussion
        or (
            conversation_backed
            and not promotional
            and not hiring
            and not ai_slop
            and not growth_bait
            and not audience_building
            and not announcement_like
            and (request_signal or pain_signal or strategic_signal or perspective == "first_person_self_report")
        )
    )
    source_query = extract_query_label(item)
    query_labels = effective_query_labels(item, sidecar_queries)
    anchor_match = query_anchor_match(text, query_labels)
    query_context_present = bool(query_labels)
    commercial_path = classify_commercial_path(
        request_signal=request_signal,
        pain_signal=pain_signal,
        strategic_signal=strategic_signal,
        root_operator_signal=root_operator_signal,
        has_external_substantive_discussion=has_external_substantive_discussion,
        promotional=promotional,
        hiring=hiring,
        ai_slop=ai_slop,
        growth_bait=growth_bait,
        audience_building=audience_building,
        announcement_like=announcement_like,
    )
    action_type = choose_action_type(
        commercial_path=commercial_path,
        anchor_match=anchor_match,
        query_context_present=query_context_present,
        business_surface=business_surface,
        request_signal=request_signal,
        strategic_signal=strategic_signal,
        perspective=perspective,
        conversation_backed=conversation_backed,
        root_operator_signal=root_operator_signal,
    )
    goodput_candidate = action_type == "engage_now"

    normalized = {
        "id": extract_id(item, url, text),
        "url": url,
        "createdAt": pick(
            item.get("createdAt"),
            item.get("created_at"),
            item.get("date"),
            item.get("timestamp"),
            nested_value(item, ("tweet", "createdAt")),
        ),
        "text": text,
        "authorHandle": author["handle"],
        "authorName": author["name"],
        "authorBio": author["bio"],
        "conversationId": pick(
            item.get("conversationId"),
            item.get("conversation_id"),
            nested_value(item, ("legacy", "conversation_id_str")),
        ),
        "inReplyTo": clean_text(in_reply_to) or None,
        "isReply": bool(in_reply_to),
        "isQuote": bool(quoted_tweet_id),
        "isRetweet": retweeted,
        "replyCount": metrics["replyCount"],
        "retweetCount": metrics["retweetCount"],
        "likeCount": metrics["likeCount"],
        "quoteCount": metrics["quoteCount"],
        "viewCount": metrics["viewCount"],
        "sourceQuery": source_query,
        "queryPool": query_labels if not source_query else [source_query],
        "speakerPerspectiveHint": perspective,
        "analysis": {
            "queryAnchorMatch": anchor_match,
            "queryContextPresent": query_context_present,
            "requestSignal": request_signal,
            "painSignal": pain_signal,
            "strategicSignal": strategic_signal,
            "isPromotional": promotional,
            "isHiring": hiring,
            "isAiSlopLikely": ai_slop,
            "isConsultantLike": consultant_like,
            "businessContext": business_context,
            "authorBusinessRole": author_business_role,
            "businessSurface": business_surface,
            "isAudienceBuildingLikely": audience_building,
            "isGrowthBaitLikely": growth_bait,
            "isAnnouncementLikely": announcement_like,
            "isVisibilityOnly": commercial_path == "visibility_leverage",
            "rootOperatorSignal": root_operator_signal,
            "conversationBacked": conversation_backed,
            "hasExternalSubstantiveDiscussion": has_external_substantive_discussion,
            "externalSubstantiveCommentCount": metrics["replyCount"] or 0,
            "commercialClass": commercial_path,
            "actionType": action_type,
            "needsDeepening": False,
            "goodputCandidate": goodput_candidate,
            "primaryFailureMode": failure_mode(
                {
                    "isPromotional": promotional,
                    "isHiring": hiring,
                    "isAiSlopLikely": ai_slop,
                    "isAudienceBuildingLikely": audience_building,
                    "isGrowthBaitLikely": growth_bait,
                    "isAnnouncementLikely": announcement_like,
                    "isVisibilityOnly": visibility_only,
                    "rootOperatorSignal": root_operator_signal,
                },
                conversation_backed,
            ),
        },
        "raw": item,
    }
    return normalized


def summarize(tweets: list[dict], duplicates: int) -> dict:
    type_counts = Counter()
    perspective_counts = Counter()
    query_counts = Counter()
    failure_counts = Counter()

    for tweet in tweets:
        tweet_type = "tweet"
        if tweet["isRetweet"]:
            tweet_type = "retweet"
        elif tweet["isQuote"]:
            tweet_type = "quote"
        elif tweet["isReply"]:
            tweet_type = "reply"
        type_counts[tweet_type] += 1
        perspective_counts[tweet["speakerPerspectiveHint"]] += 1
        if not tweet["analysis"]["goodputCandidate"]:
            failure_counts[tweet["analysis"]["primaryFailureMode"]] += 1
        if tweet["sourceQuery"]:
            query_counts[tweet["sourceQuery"]] += 1

    scraped_thread_count = len(tweets)
    external_discussion_count = sum(
        1 for tweet in tweets if tweet["analysis"]["hasExternalSubstantiveDiscussion"]
    )
    goodput_count = sum(
        1 for tweet in tweets if tweet["analysis"]["goodputCandidate"]
    )
    visibility_only_count = sum(
        1 for tweet in tweets if tweet["analysis"]["isVisibilityOnly"]
    )

    summary = {
        "uniqueItems": len(tweets),
        "duplicateRowsRemoved": duplicates,
        "typeCounts": dict(type_counts),
        "speakerPerspectiveCounts": dict(perspective_counts),
        "queryCounts": dict(query_counts),
        "scrapedThreadCount": scraped_thread_count,
        "externalSubstantiveDiscussionCount": external_discussion_count,
        "goodputOpportunityCount": goodput_count,
        "directBuyerCount": sum(
            1
            for tweet in tweets
            if tweet["analysis"]["commercialClass"] == "direct_buyer"
            and tweet["analysis"]["actionType"] == "engage_now"
        ),
        "visibilityLeverageCount": sum(
            1
            for tweet in tweets
            if tweet["analysis"]["commercialClass"] == "visibility_leverage"
            and tweet["analysis"]["actionType"] == "engage_now"
        ),
        "engageNowCount": sum(
            1 for tweet in tweets if tweet["analysis"]["actionType"] == "engage_now"
        ),
        "deepenNowCount": 0,
        "discardCount": sum(
            1 for tweet in tweets if tweet["analysis"]["actionType"] == "discard"
        ),
        "visibilityOnlyCount": visibility_only_count,
        "primaryFailureMode": (
            failure_counts.most_common(1)[0][0]
            if failure_counts
            else ("goodput_present" if goodput_count > 0 else "no_results")
        ),
    }
    return summary


def build_run_ledger(summary: dict) -> dict:
    query_count = len(summary["queryCounts"])
    scraped_thread_count = summary["scrapedThreadCount"]
    goodput_count = summary["goodputOpportunityCount"]
    external_discussion_count = summary["externalSubstantiveDiscussionCount"]
    visibility_only_count = summary["visibilityOnlyCount"]
    goodput_rate = round(goodput_count / scraped_thread_count, 3) if scraped_thread_count else 0.0
    return {
        "queryCount": query_count,
        "seedCount": 0,
        "scrapedThreadCount": scraped_thread_count,
        "externalSubstantiveDiscussionCount": external_discussion_count,
        "goodputOpportunityCount": goodput_count,
        "postedEngagementCount": 0,
        "goodputRate": goodput_rate,
        "visibilityOnlyCount": visibility_only_count,
        "primaryFailureMode": summary["primaryFailureMode"],
        "markdownRow": (
            "| YYYY-MM-DD | "
            f"{query_count} | 0 | {scraped_thread_count} | {external_discussion_count} | "
            f"{goodput_count} | 0 | {summary['primaryFailureMode']} | replace with live notes |"
        ),
    }


def normalize(items: list[dict], sidecar_queries: list[str]) -> dict:
    seen = set()
    tweets = []
    duplicates = 0

    for item in items:
        normalized = normalize_item(item, sidecar_queries)
        key = normalized["id"]
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        tweets.append(normalized)

    summary = summarize(tweets, duplicates)
    if not summary["queryCounts"] and sidecar_queries:
        summary["queryCounts"] = {query: 0 for query in sidecar_queries}
    tuning = {
        "primaryFailureMode": summary["primaryFailureMode"],
        "stopLossTriggered": summary["goodputOpportunityCount"] == 0,
        "spendDecision": (
            "engage_and_track_replies"
            if summary["goodputOpportunityCount"] > 0
            else "retune_queries_or_cleanup_operators"
        ),
    }

    return {
        "summary": summary,
        "tuning": tuning,
        "runLedger": build_run_ledger(summary),
        "tweets": tweets,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Normalize heterogeneous Apify Twitter/X dataset items into one scoring shape."
    )
    parser.add_argument(
        "--input",
        help="Path to a JSON file containing dataset items. Reads stdin when omitted.",
    )
    args = parser.parse_args()

    items = load_items(args.input)
    sidecar_queries = load_sidecar_queries(args.input)
    print(json.dumps(normalize(items, sidecar_queries), indent=2))


if __name__ == "__main__":
    main()
