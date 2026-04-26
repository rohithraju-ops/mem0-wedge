# Mem0 — Target #1 Dossier (v2)
### Week 1 Cold Email Deep Dive · Updated April 25, 2026

> **Why v2?** v1 was prepared April 23 before SDK testing. v2 incorporates findings from the Apr 24 sanity-test session: SDK behavior verified, Platform-vs-OSS architectural distinction surfaced, wedge reframed around the detector (not the storage tag), Path C committed.

---

## TL;DR

Mem0 is a YC S24 / Series A agent memory startup, ~$24M raised, tiny team (1–10 people), SF-based, actively hiring an Applied AI Engineer. Both founders are Indian-origin engineers with strong open-source track records. **The CEO has personally sent 200+ cold emails in his career** — he will read yours if it's good.

**The wedge:** Mem0 watches what users *say* (fact extraction from text) but not what they *do* (corrections, edits, overrides). When a user repeatedly corrects the same agent behavior, Mem0 has no detector that notices the *repetition itself* as a signal. The detector is the gap. Everything else (storage type, category, API surface) is secondary plumbing.

**What you're building:** A small Python library that captures agent-output / user-correction events, detects N-in-a-row patterns, runs an LLM extraction pass to convert the pattern into a natural-language rule, and writes the result into Mem0. The detector is the centerpiece. The library ships with two thin storage adapters: Platform (custom category) and OSS (`memory_type="procedural_memory"`). Drop-in for both. Same detector, swappable write path.

**The pitch you'll send:** *"I built a behavioral pattern detector for Mem0. When a user corrects the same agent behavior repeatedly, it auto-extracts the implied rule and writes it into Mem0. Works against Platform via custom categories, against OSS via `memory_type='procedural_memory'`. Drop-in for both backends."*

**Why this framing is strong:** the detector is the missing piece on *both* deployment paths. Keeping the storage write thin and adapter-shaped means the library completes Mem0's story without competing with their architecture. You're not arguing their fact-extraction is wrong — you're adding the second pipeline (behavior) next to the first (language).

---

## Verification Status (as of Apr 25, 2026)

Live SDK testing on Apr 24 produced the following confirmed findings, in addition to the Apr 23 desk research:

- ✅ **Gap still open.** Atlan's comparison article (updated ~2 weeks ago) still lists implicit pattern learning as one of Mem0's three documented limitations. ImplicitMemBench (arXiv 2604.08064, ~1 week old) specifically calls out that Mem0 "requires external logic or manual decisions about what information should be stored."
- ✅ **Competitors are positioning around this gap.** Honcho markets explicitly against the Mem0 implicit-pattern-learning gap.
- ✅ **Taranjeet's email is still live.** `taranjeet@mem0.ai` published on Mem0's YC profile with explicit invitation for outreach.
- ✅ **SDK installed and working.** `mem0ai==2.0.0` (latest). Note: v1 dossier said "v3.0.0" — that was incorrect, v2.0.0 is the actual current version. Build target unchanged.
- ✅ **`memory_type="procedural_memory"` confirmed in OSS source code** (`mem0/memory/main.py`). Requires `agent_id`, requires `langchain-core`, expects multi-turn conversation, runs special prompt to summarize as step-by-step procedure.
- ⚠️ **Platform silently ignores `memory_type="procedural_memory"`.** Confirmed Apr 24 with two-user comparison test. Same content, same agent_id, only difference was the parameter — both produced identical extracted memories tagged `technology`. Platform accepts the parameter without error and writes a normal memory. **This finding is undocumented anywhere in Mem0's public docs** and is itself a small data point worth mentioning to Taranjeet.
- ⚠️ **Mem0 v2.0.0 is ADD-only — no UPDATE/DELETE in the extraction pipeline.** Memories accumulate; nothing is overwritten. This makes the implicit-pattern gap *more* visible in v2 than earlier versions, since contradictory corrections pile up as parallel memories with no reconciliation.
- ⚠️ **Async indexing is real and slow-ish.** Writes return `status: PENDING` immediately; memories take real seconds-to-minutes to appear in search results. Library design must handle this.
- ⚠️ **Search filter API is asymmetric with add().** `add()` takes `user_id`/`agent_id` as top-level kwargs; `search()` requires them inside a `filters={}` dict. Trips up first-time users.
- ⚠️ **Security vulnerability disclosed Apr 17, 2026** (GHSA-5gv3-2fv6-jvhx, CVSS 8.1). Their team is in response mode. Don't raise security topics in outreach. Send week of May 1.

---

## The Company

- **What they do:** Memory layer for AI agents. One-line install, stores + retrieves user memories across sessions, model-agnostic (OpenAI/Anthropic/open source), integrates with LangChain, LlamaIndex, CrewAI, Vercel AI SDK
- **Founded:** January 2024 (pivoted from Embedchain, their earlier OSS RAG framework — 8.9K GitHub stars)
- **Original legal name:** Embedchain Inc
- **YC batch:** S24
- **Funding:** $24.5M total ($3.9M seed led by Kindred Ventures + $20M Series A led by Basis Set Ventures, announced Oct 2025)
- **Notable angels:** Olivier Pomel (Datadog CEO), Paul Copplestone (Supabase CEO), James Hawkins (PostHog CEO), Thomas Dohmke (ex-GitHub CEO), Lukas Biewald (W&B CEO), Dharmesh Shah, Scott Belsky
- **Other investors:** Peak XV Partners, GitHub Fund, YC
- **Team size:** 1–10 people per Wellfound (small)
- **Location:** San Francisco
- **Open source:** Apache 2.0, ~48–53K GitHub stars
- **Traction:** 80,000+ developers signed up for cloud service, arXiv paper published April 2025, exclusive memory provider for AWS Agent SDK
- **Visa posture:** Series A + SF + YC-backed = will almost certainly sponsor H-1B for the right hire

---

## The Two Backends (critical context for the wedge)

Mem0 ships two Python classes that behave very differently. Understanding the distinction is essential for both the build and the email.

**`MemoryClient` — the Platform (hosted)**
- Talks to Mem0's hosted servers via REST API
- One-line auth: `MemoryClient(api_key=...)`
- Mem0 manages vector store, embeddings, LLM calls, dashboard
- Categories are auto-applied post-extraction (`technology`, `user_preferences`, etc.)
- Custom categories supported per project — this is the Platform write path for procedural-shaped memories
- **Silently ignores `memory_type="procedural_memory"`** — this kwarg has no effect on Platform
- Where the bigger user base lives — Quickstart leads with this, marketing pushes this

**`Memory` — the OSS (self-hosted)**
- Runs locally, developer brings their own LLM key, configures own vector store
- Requires `langchain-core` for procedural_memory extraction
- **`memory_type="procedural_memory"` works as documented** — runs a special prompt that summarizes a multi-turn conversation into a step-by-step procedure
- Smaller, more technical user base — but technically purer for procedural memory work

**Implication for the library:** detection logic is identical for both. Only the final write path branches. Two thin adapters (~30 lines each) sitting behind a common abstract base class.

---

## The Founders

### Taranjeet Singh — Co-founder & CEO

- **Background:** Paytm software engineer → Khatabook (YC S18) first growth engineer → Senior PM at Khatabook → multiple startups before Mem0 (he's launched 6 companies before this one; Mem0 is #7)
- **Open source credentials:** Co-created EvalAI (1.6K stars), created Embedchain (8.9K stars), built one of the first GPT app stores (1M+ users), built an AI tutoring app featured at Google I/O
- **Where he's from:** Bangalore, India → moved to SF in early 2023
- **Key quote / worldview:** Calls Mem0 a "memory passport" and compares their ambition to Plaid for memory
- **Most important signal for your outreach:** He personally sent 200+ cold emails to founders, investors, and engineers in Silicon Valley when building Embedchain. He knows what a good cold email looks like and will respect one. He's also more likely than most founders to reply to them.
- **Contact:** Public email → `taranjeet@mem0.ai` (he published this in a YC profile inviting cold outreach for demos)
- **LinkedIn:** Active, public
- **Twitter:** Active (worth finding and soft-engaging before the email)

### Deshraj Yadav — Co-founder & CTO

- **Background:** Georgia Tech MS → Senior Autopilot Engineer at Tesla (4 years, led AI Platform for full self-driving — training, model eval, monitoring, observability)
- **Open source credentials:** Creator of EvalAI as his master's thesis, Team Lead at CloudCV
- **Research:** Published at CVPR, ECCV, AAAI. Presented the Mem0 paper at ECAI 2025 (European Conference on AI) in Bologna
- **Where he's from:** India → Atlanta (Georgia Tech) → SF
- **Signal for outreach:** More research-flavored than Taranjeet. Appreciates benchmarks, papers, serious eval work. If your wedge has a rigorous comparison angle, address it to him.
- **LinkedIn:** Active — he posts about hiring, memory research, speaking engagements. "We're hiring an Applied AI Engineer in SF at Mem0" was a recent post.

---

## What They've Shipped Recently (last 6 months)

- **OpenMemory Cloud** — hosted variant with privacy guarantees (June 2025)
- **JavaScript MCP Server** — June 2025
- **Export/import between OpenMemory instances** — Sept 2025
- **Chrome extension** — persistent memory across ChatGPT / Perplexity / Claude (consumer play)
- **Apache Cassandra vector store support** — Nov 2025, v1.0.1
- **Valkey support** — Sept 2025, v0.1.118
- **FastEmbed integration** — local embeddings, v1.0.1 — reduces API calls
- **AWS partnership:** Neptune Analytics backend support + Mem0 selected as exclusive memory provider for AWS Agent SDK
- **arXiv paper:** "Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory" (April 2025)
- **Entity linking (v2.0.0)** — replaced their older graph-memory approach
- **v2.0.0 single-pass ADD-only extraction** — recent ground-up redesign of extraction/storage/retrieval

**Reading between the lines:** they've been heavy on *infrastructure / backends / integrations* and lighter on *product intelligence* (how memory actually gets smarter over time). That's where the opening is.

---

## What They Publicly Care About

From founder posts, interviews, the Founder Fireside podcast, and the TechCrunch Series A piece:

1. **Making memory portable** — "memory passport" metaphor, Plaid-for-memory vision
2. **Model-agnostic / neutral** — explicit positioning against OpenAI/Anthropic building closed memory
3. **Production-readiness** — scale, latency, cost vs native context stuffing
4. **Developer experience** — three lines of code to add memory, framework integrations
5. **Real customer use cases** — Deshraj's hiring post emphasized "taking real customer use cases and turning them into working AI systems, end-to-end"
6. **Research credibility** — arXiv paper, ECAI talk, benchmarks

---

## Public Pain Signals (your ammo)

These are things people are complaining about in public. Each is a potential wedge.

### 🎯 Pain #1 — Mem0 stores explicit facts but doesn't learn implicit patterns [THE BIG ONE]

**Source:** "Ask HN: Mem0 stores memories, but doesn't learn user patterns" — Hacker News, Feb 2026

**The argument:** Mem0 captures chat messages and extracts explicit facts ("user prefers Python"). But when a user corrects the same threshold from 85% to 80% three sessions in a row, Mem0 doesn't derive that preference — it waits for an explicit statement. Multiple competitors have since positioned around this gap (Honcho, Supermemory).

**Benchmarks:** Mem0 scores 30–45% on implicit preference accuracy vs 77–90% for long-context approaches. The gap is *architectural* (fact-extraction pipeline runs on text only), not implementation quality.

**Reinforced by Apr 24 testing:** v2.0.0's ADD-only extraction means contradictory corrections pile up as parallel memories. The system literally has more raw signal of repetition than ever — and still doesn't act on it. This is your wedge.

---

### Pain #2 — Temporal reasoning is weak

**Source:** vectorize.io benchmark, arXiv 2501.13956

**The numbers:** 49% on LongMemEval temporal sub-tasks vs 63.8% for Zep/Graphiti (15-point gap). Zep wins because its temporal knowledge graph tracks *when* facts were true.

**Wedge potential:** Medium. Solving this architecturally is hard (requires graph + timestamps). But a lightweight temporal-aware wrapper might be demo-able. Not your Week 1.

---

### Pain #3 — Graph memory paywall frustration

**Source:** Community discussions, dev.to comparisons

**The gap:** $19/mo Starter has no graph memory. $249/mo Pro does. That jump is widely cited as painful for solo devs and small teams.

**Wedge potential:** Low. This is a pricing decision, not a technical wedge.

---

### Pain #4 — Forgetting/decay is still immature

**Source:** Older HN thread with founders acknowledging "future plans include time-based decay of unused memories, customizable relevance scoring, manual removal options"

**Wedge potential:** Medium. Could build a decay/pruning layer. The v2.0.0 ADD-only pipeline makes this *more* relevant, not less — accumulated memories will include stale ones with no native pruning.

---

### Pain #5 — Active security vulnerability

**Source:** GHSA-5gv3-2fv6-jvhx, CVSS 8.1, disclosed April 17, 2026 — SQL/Cypher injection vulnerability affecting PGVector, Azure MySQL, Neptune Analytics backends

**Wedge potential:** Don't touch. Awareness only.

---

### Pain #6 — GDPR / EU data residency

**Source:** Earlier HN thread, founder acknowledged "not yet fully GDPR-compliant, working on it"

**Wedge potential:** Very low for you specifically — this is a compliance / infra problem.

---

### Pain #7 — Open-source JS client is thin

**Source:** HN thread — one dev asked if the OSS JS version supports local memory management in Electron; answer was "no, Python only, the JS is a client SDK only"

**Wedge potential:** Medium. Off-strategy for your Python-first skill set this week.

---

## Wedge A — Path C: Backend-Agnostic Behavioral Pattern Detector ★★★

### The framing

The detector is the centerpiece. The storage write is plumbing. Your library exposes one public API to developers, runs detection identically regardless of backend, and ships two thin storage adapters behind a common interface.

### The architecture

```
[your library]
    │
    ├── Event capture        ← public API: .record(agent_output, user_correction)
    │                           same for everyone
    │
    ├── Pattern detector     ← N-in-a-row threshold, grouped by field/topic
    │                           same for everyone (the hard part)
    │
    ├── LLM extraction step  ← Claude Haiku converts detected pattern → rule
    │                           same for everyone
    │
    └── Storage adapter layer ← thin, swappable
         ├── PlatformAdapter → MemoryClient.add() with custom category metadata
         └── OSSAdapter      → Memory.add() with memory_type="procedural_memory"
                               ← cut-able Thursday if it fights
```

### Build scope (revised, ~10 hours total)

```
├── Library skeleton + StorageAdapter abstract base class      [1 hr]
│
├── Event capture layer
│    └── .record(agent_output, user_correction) public API     [1 hr]
│
├── Pattern detector
│    └── N-in-a-row threshold, grouped by field/topic          [2 hrs]
│
├── LLM extraction pass
│    └── Claude Haiku, prompt converts pattern → rule          [2 hrs]
│
├── Storage adapter layer
│    ├── PlatformAdapter (MemoryClient + custom category)      [1 hr]
│    └── OSSAdapter (Memory + procedural_memory) ← cut-able    [1 hr]
│
└── Demo agent + 3-session scenario + Loom                     [2–3 hrs]
```

### Why Path C, not B

Path B (Platform-only) would mean writing the same detector but artificially scoping the demo to half the audience. The detector doesn't care about backend — coupling it to one storage choice would be the wrong design pretending to be the safe one. Path C is just the right design given that detection is the gap. The honest framing for the email becomes "drop-in for both backends" instead of "drop-in for Platform users."

### The cut-line (THIS PROTECTS THE WEEK)

If by **Thursday lunch** the OSS adapter is fighting (langchain-core install issues, vector store config pain, anything), drop it. Email becomes:

> *"Platform adapter today. OSS adapter is a 30-line addition once the abstraction is verified — happy to walk through the design."*

Still strong. The abstraction itself is the proof — Taranjeet sees the architecture, knows OSS support is mechanical.

**Why OSS is the cut-able piece:**
1. **Reach** — Platform is where the bigger, growing user base lives
2. **Demo quality** — Platform's hosted dashboard is a free narrative gift in the Loom; Taranjeet sees memories appearing in his own product's UI as your library runs
3. **Setup cost** — OSS requires standing up a vector store, configuring an embedding model, installing `langchain-core` — late-week setup spirals are the failure mode

### Email hook (rough draft, polish Friday)

> *Hey Taranjeet — noticed Mem0 watches what users say but not what they do. Implicit patterns from repeated corrections never get captured. I built a small library that watches the agent-output / user-correction stream, detects repetition, extracts the implied rule with an LLM, and writes it into Mem0. Works against Platform via custom categories, against OSS via `memory_type="procedural_memory"`. Drop-in for both. 2-min Loom: [link]. — Rohith*

### Pre-commit fallbacks (Day 4 if stuck)

- If pattern detection logic is too complex, degrade to "after 2 contradictions on same field, fire extraction" — simpler but still valid
- If demo agent UI is taking too long, use a CLI-only demo — Loom is still 2 minutes of narration + terminal + Mem0 dashboard
- Streamlit / web UI is the first thing to cut
- If Platform's custom categories don't behave as expected, fall back to writing memories with a `metadata={"type": "procedural_pattern"}` flag and mention the design tradeoff in the email — founders will appreciate the honesty

---

## Wedges B and C (backups, not Week 1)

**Wedge B — Decay/forgetting layer.** Founders acknowledged this as a roadmap item. v2.0.0's ADD-only extraction makes this *more* relevant. Smaller scope but lower demo wow-factor. Backup if Wedge A blows up.

**Wedge C — Benchmark suite for Mem0 on custom workloads.** Deshraj-flavored (research). Higher build risk. Use as Week 2/3 target, not Week 1.

---

## Demo Domain (locked)

**Code helper that learns hardcoded-vs-parameterized preferences.**

User asks the agent for code. Agent generates with hardcoded values. User corrects to parameterized. Agent generates again with hardcoded values. User corrects again. Third time. Library detects the repetition, runs LLM extraction, writes a procedural rule into Mem0: *"When generating code for this user, always parameterize threshold values; do not hardcode."* On the fourth ask, the agent retrieves the rule from Mem0 and generates parameterized code on the first try.

**Why this domain:**
- Already validated as the test scenario in Apr 24 SDK testing — same conversation shape was used
- Universally legible — every engineer has experienced this exact pattern
- Easy to narrate in Loom — corrections are visible diffs, the "aha" moment is concrete
- Doesn't require domain expertise — Taranjeet doesn't need cooking knowledge to evaluate it

---

## Concept Anchors (vocabulary lock for this build)

> Captured Apr 24 evening to make sure ground-level vocabulary is solid before building. If any of these feel fuzzy, re-anchor before writing code.

**Agent memory:** LLMs are stateless math functions with no internal memory. The context window is the only channel for new info. Agent memory is the category of tools that store facts externally and inject them into the context window at inference time. Mem0 is one of these.

**Explicit facts vs implicit patterns:** Explicit = user *said it* ("I prefer Python"). Implicit = user *demonstrated it* through repeated behavior (always corrects threshold from 85 to 80). Mem0 extracts from language, misses behavior. Your library adds the missing behavioral pipeline.

**Procedural memory (cognitive science):** One of three long-term memory types — semantic (facts), episodic (events), procedural (how-to, learned by repetition, often can't be fully articulated). Riding a bike. The fire-is-hot example: nobody declared it as a fact, the rule compiled through repeated experience.

**Procedural memory (Mem0):** A `memory_type` tag in OSS that runs a special extraction prompt to summarize a multi-turn conversation as a step-by-step procedure. Platform ignores this tag.

**Heuristic:** A rule-of-thumb shortcut. Your "3 corrections in a row triggers extraction" is a heuristic.

**Detection vs storage:** Two separate stages. Detection = counting + thresholding (dumb). Extraction = LLM converting detected pattern → natural language rule (smart). Storage = writing the rule into Mem0 (plumbing). Your library does all three; Mem0 historically only does the third.

**Async indexing:** Mem0 writes return `PENDING` immediately; actual indexing happens in the background over real seconds. Library design must handle this.

---

## Outreach Plan

### Email

- **To:** `taranjeet@mem0.ai` (CEO, public, preferred)
- **CC:** `deshraj@mem0.ai` if findable (CTO, research-flavored)
- **Subject:** Short, concrete. Working draft: *"behavioral pattern detector for mem0 — 2min loom"*
- **Body:**
  - Line 1: Who you are, 1 sentence
  - Line 2: What you noticed (HN thread + your own SDK testing)
  - Line 3: What you built (1 sentence — detector, two adapters)
  - Line 4: Loom link
  - Line 5: Offer (happy to open-source, happy to chat)
- **Length:** Under 120 words. No resume. Demo is the pitch.

### LinkedIn (day after email, air cover)

- Connection request to Taranjeet with a short note mirroring the email
- Leave a thoughtful comment on Deshraj's most recent post
- Do not DM the full pitch on LinkedIn — email is primary

### Twitter (optional, soft touch)

- Thoughtful reply to one of their posts about memory architecture
- Do NOT post the Loom publicly tagging them

### Follow-up cadence

- **Day 0:** email + Loom
- **Day 1:** LinkedIn connection + comment
- **Day 7:** one follow-up email ONLY IF no reply. New angle or brief update.
- **No second follow-up.** One ping, then move on.

---

## Timeline (Week of April 24, 2026) — Updated

| Date | Activity | Output |
|---|---|---|
| **Thu Apr 23** | ✅ Dossier v1 delivered, desk verification | mem0_dossier_week1.md |
| **Fri Apr 24** | ✅ SDK setup, sanity testing, Platform-vs-OSS findings, wedge reframed to Path C | Working `sanity_test.py`, dossier v2 |
| **Sat Apr 25** | Lock library shape (decorator vs context manager vs `.record()`), file structure, skeleton commits, abstract base class | Repo initialized, scaffolding compiles, one passing import test |
| **Mon Apr 27** | Build block 1 — Event capture + Pattern detector | Detector working on toy data, unit tests |
| **Tue Apr 28** | Build block 2 — LLM extraction pass + PlatformAdapter | End-to-end Platform path working |
| **Wed Apr 29** | Build block 3 — Demo agent + 3-session scenario | Demo running end-to-end on Platform |
| **Thu Apr 30** | OSS adapter (cut-able by lunch) + Loom + README + email draft | Loom recorded, email drafted |
| **Fri May 1** | Final review, send email, LinkedIn air cover | Email sent, tracker updated |
| **Sat/Sun May 2–3** | Optional follow-up prep for Week 2 | — |

---

## Tracker Entry

```
Target: Mem0
Week: 1 (Apr 24 – May 1, 2026)
Wedge: Backend-agnostic behavioral pattern detector (Path C)
Architecture: Detector + LLM extraction + 2 storage adapters (Platform, OSS)
Cut-line: OSS adapter cuttable Thursday lunch if fighting
Build scope: ~10 hours
Target contacts: taranjeet@mem0.ai, Deshraj LinkedIn, Taranjeet Twitter
Demo deliverable: Python repo + 2-min Loom + README
Demo domain: Code helper learning hardcoded-vs-parameterized preference
Email sent: [date]
Response: [TBD]
Status: [in progress / sent / replied / closed]
```

---

## Key Findings From Apr 24 Testing (file these for the email)

These are details unique to your testing — useful for the email, useful if Taranjeet replies, useful for sounding fluent rather than parroting docs:

1. **Platform silently ignores `memory_type="procedural_memory"`.** Undocumented anywhere. Two-user comparison test confirmed identical extraction with and without the parameter.
2. **v2.0.0 is ADD-only.** Contradictory corrections accumulate as parallel memories with no reconciliation — this makes the implicit-pattern gap *more* visible, not less.
3. **`add()` and `search()` have asymmetric filter APIs.** `add` takes top-level kwargs, `search` requires `filters={}` dict. First-time-user trap.
4. **Async indexing is real.** `PENDING` status on write, real seconds-to-minutes before search returns the new memory. Library design implication.
5. **OSS procedural_memory requires `langchain-core` and a multi-turn conversation.** Single-rule statements get re-routed by the extraction prompt.

---

*Dossier v2 prepared April 25, 2026. Reflects Apr 24 SDK testing findings, Path C commitment, and detector-as-centerpiece reframing. Update after send with response status.*
