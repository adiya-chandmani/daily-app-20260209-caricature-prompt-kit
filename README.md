# Daily App Builder — 2026-02-09

## Trend
**Viral “AI caricature of me and my job” prompt trend (ChatGPT caricature challenge).**

Why it’s trending now (multi-source): multiple news/how-to writeups this week describe the same prompt format and share examples, typical of a viral social loop.

## Problem
People want to join the trend fast, but:
- they struggle to write a good prompt (style + constraints)
- they accidentally include private info (email/phone/address/company names)

## Solution
A tiny CLI that generates a high-quality “caricature” prompt and runs a lightweight privacy check (PII detection + optional masking).

## Features
1) Prompt generator (persona/job/vibes/style)
2) Privacy check (detect common PII patterns)
3) Output helpers: print prompt, write Markdown “prompt card”, write JSON

## Scope cuts (not building)
- No image generation (no model API calls)
- No accounts/auth, no web UI
- No storing user data

---

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .

caricature \
  --persona "sleep-deprived builder" \
  --job "product manager" \
  --vibes "coffee, keyboards, post-its" \
  --style "bold clean vector cartoon" \
  --out prompt-card.md \
  --json-out prompt.json
```

## How to test

```bash
source .venv/bin/activate
pip install -e .
pytest -q
ruff check .
```

## Sources (trend)
- https://thetab.com/2026/02/04/its-everywhere-so-heres-how-to-do-that-viral-ai-caricature-trend-with-chatgpt
- https://www.timesnownews.com/world/us/us-buzz/chatgpt-caricature-trend-how-to-create-your-own-ai-picture-in-seconds-with-these-prompts-article-153567476
- https://www.fox10tv.com/2026/02/04/ai-caricatures-latest-online-trend/
- https://www.wfmz.com/features/what-the-tech/what-the-tech-the-truth-behind-the-viral-ai-caricature-trend/article_4d2052bd-b4d9-4ee2-a045-51a6e7d2ffef.html
