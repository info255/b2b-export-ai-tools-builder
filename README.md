# b2b-export-ai-tools-builder

An Agent Skill for **B2B Export & Manufacturing Standalone Websites** (WordPress / Elementor / Gutenberg / Shopify B2B / Webflow / Custom HTML) to build and embed zero-dependency interactive buyer tools, grounded AI pre-sales chatbots, and `llms.txt` discovery files.

专为**外贸独立站 / B2B 工厂官网**打造的 AI 工具与互动获客组件生成 Agent Skill：一键生成零依赖可嵌入网页的 **CBM/装柜计算器**、**阶梯 MOQ 报价估算器**、**防幻觉 AI 售前客服知识库护栏**，以及面向 ChatGPT / Perplexity / AI Overviews 的 **`llms.txt`**。

---

## What's Inside / 目录结构

```text
b2b-export-ai-tools-builder/
├── SKILL.md                                  # Core 4-phase B2B interactive & AI tools workflow
├── scripts/
│   └── generate_b2b_tool.py                  # Zero-dependency Python 3 HTML widget & llms.txt generator
└── references/
    ├── interactive-tool-blueprints.md        # Top 5 B2B tools by industry, soft lead-gating & WP/Shopify embed guide
    ├── ai-chat-widget-guardrails.md          # Grounded AI chatbot system prompt, JSON KB schema & RFQ handoff triggers
    └── llms-txt-and-geo-spec.md              # B2B llms.txt standard, AI crawler robots.txt & citation-ready specs
```

---

## Installation / 安装方法

```bash
# Recommended
npx skills add info255/b2b-export-ai-tools-builder

# Or clone directly
git clone https://github.com/info255/b2b-export-ai-tools-builder.git ~/.agents/skills/b2b-export-ai-tools-builder
```

---

## Quick Start / 使用示例

```bash
# 1. Generate a zero-dependency CBM & 20GP/40GP/40HQ Container Calculator (paste into Elementor/Gutenberg HTML)
python3 scripts/generate_b2b_tool.py --type cbm-calculator --brand "Acme Mfg" --whatsapp "8613800138000" --output cbm.html

# 2. Generate a Tiered MOQ & FOB/CIF Instant Quote Estimator
python3 scripts/generate_b2b_tool.py --type moq-quote-estimator --brand "Acme Mfg" --product "CNC Aluminum Enclosure" --whatsapp "8613800138000" --output quote.html

# 3. Generate a B2B factory llms.txt for AI search discovery
python3 scripts/generate_b2b_tool.py --type llms-txt --brand "Acme Mfg" --domain "https://acme-mfg.com" --product "CNC Aluminum Enclosures" --output llms.txt
```

All generated widgets use scoped vanilla CSS + vanilla JS (zero CDN/jQuery bloat) and push `b2b_tool_interact` and `b2b_tool_rfq_handoff` events to `window.dataLayer` for GA4/GTM tracking.

---

## License

MIT License — see [LICENSE](LICENSE).
