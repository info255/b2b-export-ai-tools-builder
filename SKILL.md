---
name: b2b-export-ai-tools-builder
description: Design, generate, and embed interactive B2B export buyer tools and AI website assistants for standalone manufacturing/wholesale websites — including CBM/container load calculators, tiered MOQ & FOB/CIF quote estimators, guided product selectors, grounded AI pre-sales chat widget prompts/knowledge schemas, and llms.txt files for AI search discovery. Make sure to use this skill whenever the user asks to add AI tools, interactive calculators, quote estimators, product finders, AI chatbots, or llms.txt to a B2B export website (WordPress, Elementor, Shopify, Webflow, or custom HTML) to boost SEO, dwell time, and RFQ conversions.
---

# B2B Export AI Tools Builder

A practical workflow for adding **high-ROI interactive buyer tools and AI pre-sales capabilities** to **B2B export & manufacturing standalone websites** (WordPress / Elementor / Gutenberg / Shopify B2B / Webflow / Custom HTML).

Modern B2B buyers (and procurement AI agents) don't want to read 2,000 words of generic factory marketing copy just to figure out container fit, unit pricing tiers, or which model fits their spec. Embedding lightweight, zero-dependency interactive tools + a grounded AI assistant + `llms.txt` turns a static catalog site into a **linkable, high-converting engineering hub**.

## Bundled Resources

Load only the reference files needed for the user's request:
- `scripts/generate_b2b_tool.py` — Zero-dependency Python 3 generator that outputs ready-to-embed, self-contained HTML/CSS/JS widgets (`cbm-calculator`, `moq-quote-estimator`) and valid `llms.txt` files for B2B factories.
- `references/interactive-tool-blueprints.md` — Top 5 interactive tools by export industry, soft lead-gating rules (instant result first, PDF/formal quote gated), and WordPress/Shopify embedding best practices.
- `references/ai-chat-widget-guardrails.md` — Grounded AI pre-sales chatbot architecture: system prompt template, structured product/MOQ knowledge JSON, anti-hallucination rules (never invent prices/certifications), and WhatsApp/RFQ handoff triggers.
- `references/llms-txt-and-geo-spec.md` — `llms.txt` specification for B2B manufacturers, AI crawler access checklist (`OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`), and citation-ready product spec formatting.

## Workflow

Follow these 4 phases to ship a production-ready tool or AI integration.

### Phase 1: Match the Right Tool to the Buyer's Friction

Choose 1–2 tools that solve a real calculation or selection bottleneck in the user's export vertical (never add gimmicky widgets):

| Buyer Bottleneck | Best Interactive / AI Tool | Placement | Conversion Hook |
| :--- | :--- | :--- | :--- |
| **"How many cartons fit in a 20GP / 40HQ?"** | **CBM & Container Load Calculator** | Product pages, Shipping/FAQ page, standalone `/tools/cbm-calculator/` | "Email me this loading plan + FOB quote" |
| **"Roughly how much per unit at my MOQ?"** | **Tiered MOQ & FOB/CIF Quote Estimator** | Category & Product pages | Pre-fills RFQ form with selected qty, tier, and Incoterm |
| **"Which model/material fits my spec?"** | **3–4 Step Guided Product Selector** | Category / Solution pages | Outputs top 1–2 SKU matches + "Request Sample" CTA |
| **"Can your factory do X / what's lead time?"** | **Grounded AI Pre-Sales Assistant** | Global floating widget (with human/WhatsApp handoff) | Captures Work Email + requirement summary into CRM |
| **"Are AI search engines finding our factory?"** | **`llms.txt` + Spec Comparison Hub** | Site root (`/llms.txt`) | Drives verified AI citations in ChatGPT, Perplexity, AI Overviews |

### Phase 2: Generate Ready-to-Embed Assets

Use the bundled zero-dependency Python generator to produce a clean baseline widget or `llms.txt`, then customize labels, tiers, currencies, and brand colors to match the user's site:

```bash
# 1. Generate a self-contained CBM & Container Load Calculator (HTML/CSS/JS)
python3 scripts/generate_b2b_tool.py --type cbm-calculator --brand "Acme Manufacturing" --whatsapp "8613800138000" --output cbm-calculator.html

# 2. Generate a Tiered MOQ & FOB/CIF Quote Estimator (HTML/CSS/JS)
python3 scripts/generate_b2b_tool.py --type moq-quote-estimator --brand "Acme Manufacturing" --product "CNC Aluminum Enclosure" --whatsapp "8613800138000" --output quote-estimator.html

# 3. Generate a B2B factory llms.txt
python3 scripts/generate_b2b_tool.py --type llms-txt --brand "Acme Manufacturing" --domain "https://acme-mfg.com" --output llms.txt
```

Read `references/interactive-tool-blueprints.md` for embedding instructions (Elementor HTML widget, Gutenberg Custom HTML block, Shopify section) and CSS scoping rules so the widget never breaks the host theme.

### Phase 3: Configure AI Pre-Sales Guardrails & `llms.txt` (When Applicable)

If the user is deploying an AI chat widget (e.g., Intercom Fin, Crisp AI, Tidio Lyro, Dify, Coze, FastGPT, or custom OpenAI/Gemini API widget):
1. Read `references/ai-chat-widget-guardrails.md`.
2. Build a **structured JSON/Markdown knowledge pack** containing only verified factory facts (products, specs, MOQ ranges, sample policy, lead times, certifications, Incoterms).
3. Enforce strict **anti-hallucination & escalation rules**: the AI must quote only verified ranges, state `"Exact pricing depends on quantity and specs — let me connect you with our export engineer"`, and trigger a structured RFQ or pre-filled WhatsApp handoff once the buyer shares quantity/application.

If the user wants AI search discovery, read `references/llms-txt-and-geo-spec.md` and deploy `/llms.txt` at the domain root.

### Phase 4: Measure Engagement & Lead Attribution

Every embedded tool must fire clean, separate analytics events into `window.dataLayer` (GA4 / GTM):
- `b2b_tool_interact` — fired when the user runs a calculation (micro-engagement, NOT a lead conversion).
- `b2b_tool_rfq_handoff` — fired when the user clicks "Get Formal Quote" or transfers their calculated parameters into the RFQ form / WhatsApp.

Never hard-gate the basic calculation behind an email wall — show the instant estimate first to earn trust, then offer a **1-click formal quotation / spec PDF** using the exact numbers they just calculated.

## Guardrails

- **Zero external bloat**: Generated HTML widgets must use vanilla scoped CSS + vanilla JS (no jQuery/React/CDN dependencies) so they never slow down Core Web Vitals (LCP/INP/CLS).
- **No fabricated numbers**: All default price tiers, carton dimensions, lead times, and certifications in generated templates must be clearly marked as sample/placeholder values for the user to replace with verified factory data.
- **Disclaimer on estimates**: Every pricing or freight calculator must display a clear note: *"Estimate for reference only. Final FOB/CIF/DDP quotation confirmed by our export team."*
