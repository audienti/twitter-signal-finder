# Signal Query Framework

Use this file to turn an offer into Twitter/X search language.

The framework is domain-neutral. Do not let GTM, sales, or RevOps examples bias
the search if the offer is about a different operating problem.

## Core idea

Signal is not a generic topic. Signal is a concrete operational pressure,
failure mode, trigger event, or evaluation motion that predicts someone might
want what you sell.

Do not start with:

- broad category labels like `sales automation`
- brand positioning language from the offer page
- jargon that only the seller would use

Start with:

- the buyer's broken workflow
- the bad outcome they are trying to stop
- the urgent event that makes the problem matter now
- the tool or workaround they are frustrated with
- the question they would ask when they are actively trying to solve it

If the user provides an ICP, use it to bias search and scoring, not to assume
identity.

Good ICP proxies on Twitter/X:

- first-person posts describing ownership of the problem
- bio words that point at a real operating role
- company-stage clues like `seed`, `series a`, `bootstrapped`, `first ops hire`
- tool-stack mentions like `HubSpot`, `Salesforce`, `Jira`, `ServiceNow`,
  `Netsuite`, `FIS`, `Temenos`, or domain-specific systems
- workflow clues like `running renewals`, `manual review queue`,
  `vendor scorecards`, `credit approvals`, `server room`, or
  `first 10 customers`
- commercial intent like asking for recommendations, comparing tools, or
  describing a broken buying process

Weak ICP proxies:

- one keyword-heavy bio with no supporting operating detail
- generic professional language
- broad interest in a topic without owning the problem
- vague self-branding like `thought leader`, `coach`, or `AI enthusiast`

## Noise filters

Use these before you trust a hit.

### Hard exclusions

Drop the tweet if it is primarily:

- the author's own product or service promotion
- a launch or waitlist thread
- a course, webinar, or newsletter promotion
- a giveaway, template bait, or `comment and I will DM you` CTA
- a hiring post or recruiter-style request when the goal is buyer signal
- an official brand account driving pipeline
- a copied viral advice thread with no concrete operator detail

### Slop penalties

Lower the score when the thread has one or more of these:

- heavy AI buzzwords with little concrete operational detail
- generic frameworks or listicles with no lived failure mode
- improbable claims with no supporting specifics
- vague storytelling that never names the broken workflow
- obvious content-farm or reply-farm structure

Concrete detail beats polished language.

## Domain grounding

Before you write search queries, write down the domain nouns that define the
operating context.

Examples:

- vendor management
- procurement
- supplier performance
- fulfillment
- 3PL
- IT operations
- colocation
- support escalation
- renewals
- QBR
- category management
- AML
- KYC
- sanctions screening
- underwriting
- credit policy
- loan origination
- first customers
- pipeline
- onboarding

Then force those nouns into the query set so the search does not drift into a
neighboring function that happens to share one term.

Examples:

- bad: `qbr metrics`
- better: `vendor qbr prep`
- better: `supplier scorecard qbr`
- bad: `renewal leverage`
- better: `vendor renewal no leverage`
- bad: `support issues`
- better: `vendor support escalation`
- bad: `credit decision engine`
- better: `manual underwriting queue bank`
- bad: `product market fit`
- better: `founder still doing sales`
- better: `first 10 customers no repeatable pipeline`

If the offer is in a regulated-finance domain, avoid consumer borrower language
unless the buyer is actually the borrower. Prefer operator workflow terms used
by compliance, risk, onboarding, underwriting, and operations teams.

## Query families

Build searches in these buckets.

### 1. Exact pain

Use the literal operational problem.

Examples:

- `founder still doing sales`
- `vendor support escalation`
- `manual underwriting queue`
- `supplier qbr prep`

### 2. Symptom or frustration

Use what the buyer feels before they can name the root problem.

Examples:

- `no repeatable pipeline`
- `vendor ticket updates lost`
- `manual review backlog`
- `renewing suppliers blind`

### 3. Broken workflow

Use the job they are trying to do and where it breaks.

Examples:

- `running renewals from spreadsheets`
- `chasing vendor scorecards`
- `credit approvals stuck in manual review`
- `server room becoming facilities risk`

### 4. Recommendation or alternatives

Use the moment when the buyer is actively shopping or comparing.

Examples:

- `need recommendation for vendor management tool`
- `what are people using for aml case management`
- `best colocation providers`
- `procurement scorecard software`

### 5. Trigger event or urgency

Use the business moment that sharpens the pain.

Examples:

- `new ops leader inherited vendor mess`
- `board asking about pipeline`
- `audit found aml gaps`
- `server room power issue`

### 6. Tool or counterpart complaint

Use a tool name, provider type, or counterpart plus frustration language.

Examples:

- `netsuite vendor data mess`
- `support contract useless`
- `3pl communication nightmare`
- `manual underwriting in excel`

## Translation method

1. Read the offer and write 3-6 seller-side signal statements.
2. Rewrite each statement into the way a buyer would tweet or search for it on Twitter/X.
3. Strip adjectives and claims until the query sounds like something a real
   person would post.
4. Keep each search phrase short. Most good searches are 3-10 words.
5. Prefer several related searches over one long exact-match query.
6. If a phrase is too generic, anchor it with buyer context such as role,
   company type, tool name, or workflow noun.
7. Add operator-shaped variants only after the plain-language phrase exists.

## Operator patterns

Useful Twitter/X operator variants:

- quote the exact phrase when a loose version drifts:
  - `"founder still doing sales"`
- force language:
  - `lang:en`
- exclude retweets:
  - `-is:retweet`
- bias toward live conversation:
  - `min_replies:1`
- bias toward answers from peers:
  - `filter:replies`
- narrow to or from an account when the user wants a specific ecosystem:
  - `to:servicenow`
  - `from:bankopsleader`

Use these as refinements, not as a replacement for good base phrasing.

## Translation examples

The examples below are illustrative. Match the offer's domain.

### Founder or traction offer

Seller-side statement:

- `Founder-led sales is capping growth`

Twitter/X searches:

- `founder still doing sales`
- `no repeatable pipeline`
- `technical founder doing sales`
- `"first 10 customers" lang:en -is:retweet`

### Vendor-management offer

Seller-side statement:

- `Vendor support evidence is scattered across portals and inboxes`

Twitter/X searches:

- `vendor support escalation`
- `support contract useless`
- `vendor ticket updates lost`
- `"vendor scorecard" min_replies:1`

### Credit or risk offer

Seller-side statement:

- `Manual approvals are slowing down lending and creating inconsistent decisions`

Twitter/X searches:

- `manual underwriting queue`
- `credit approvals stuck`
- `loan origination exceptions`
- `"manual review" bank`
