# `llms.txt` & AI Search Discovery (GEO) Spec for B2B Factories

Use this reference when preparing a B2B export website to be accurately discovered, understood, and cited by AI search engines (ChatGPT Search, Perplexity, Claude, Google AI Overviews).

## 1. What `llms.txt` Does for a B2B Export Site

Placed at `https://yourdomain.com/llms.txt`, this plain Markdown index gives AI agents and LLM crawlers a clean, hallucination-resistant map of:
- Who your factory is and what you manufacture (without marketing fluff)
- Your core product categories & specification pages
- OEM/ODM capabilities, MOQ, sample policy, and verified certifications
- Interactive buyer tools (calculators, selectors)
- Official export sales contact channels

## 2. AI Crawler Access Check (`robots.txt`)

Verify your `robots.txt` does not accidentally block AI search discovery bots if you want to be cited in AI search answers:
- `OAI-SearchBot` (OpenAI ChatGPT Search)
- `PerplexityBot` (Perplexity AI Search)
- `Claude-SearchBot` / `ClaudeBot` (Anthropic)
- `Googlebot` (Google Search & AI Overviews)

> Note: Blocking training-only bots (like `GPTBot`) is a business choice, but blocking search-index bots (`OAI-SearchBot`, `PerplexityBot`, `Googlebot`) removes your factory from live AI buyer answers.

## 3. Making Product & Tool Pages AI-Citable

1. **Front-load a 2-sentence factual summary** near the top of every product/category page (material, key spec, application, MOQ, OEM support).
2. **Use real HTML `<table>` elements** for technical specifications — never trap specs inside flat JPEG/PNG screenshots that crawlers cannot parse cleanly.
3. **Include units and standards explicitly** (`mm`, `kg`, `IP67`, `ISO 9001`, `RoHS`, `304 Stainless Steel`) so procurement queries match your page verbatim.
