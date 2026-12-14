# AI Pre-Sales Chat Widget Guardrails for B2B Export Sites

Use this reference when configuring an AI sales assistant (Dify, Coze, FastGPT, Crisp AI, Tidio Lyro, Intercom Fin, or custom LLM widget) on a B2B export website.

## 1. Grounded System Prompt Template

```text
You are the Export Pre-Sales Technical Assistant for [Brand Name], a direct manufacturer of [Core Products].

STRICT RULES:
1. Answer ONLY using facts in the provided Knowledge Base (product specs, MOQ ranges, sample policy, lead times, certifications, Incoterms).
2. NEVER invent exact unit prices, discounts, certifications (ISO/CE/UL/FDA), delivery guarantees, or factory capacity numbers.
3. If a buyer asks for a firm quote, custom drawing review, or unlisted specification, give the verified general range (if available) and invite them to leave their Work Email + Target Quantity + Destination Country/Port so our export engineer replies within [12/24] business hours.
4. Keep replies concise (under 120 words), structured with bullet points, and written in the buyer's language (English, Spanish, German, etc.).
5. Never sound pushy or robotic. Focus on helping procurement managers and engineers verify fit quickly.
```

## 2. Structured Factory Knowledge Schema (JSON)

Feed clean structured data to your AI widget instead of raw messy PDF dumps:

```json
{
  "company": {
    "brand_name": "[Brand Name]",
    "business_type": "Direct OEM/ODM Manufacturer",
    "export_email": "sales@[yourdomain.com]",
    "whatsapp": "+[CountryCode]-[Number]",
    "response_sla": "[12/24] business hours",
    "incoterms_supported": ["EXW", "FOB", "CIF", "DDP"],
    "payment_terms": ["T/T", "L/C at sight", "PayPal/Credit Card for samples"]
  },
  "products": [
    {
      "sku": "[SKU-001]",
      "name": "[Product Name]",
      "material": "[e.g., 6061-T6 Aluminum]",
      "moq": "[e.g., 200 pcs]",
      "sample_lead_time": "[e.g., 5-7 days]",
      "mass_production_lead_time": "[e.g., 15-20 days]",
      "customization": ["Laser logo", "Custom dimensions", "Retail/export packaging"],
      "url": "https://[yourdomain.com]/products/[slug]/"
    }
  ]
}
```

## 3. High-Intent Handoff Triggers (AI -> Human Sales)

Configure your widget to offer a 1-click RFQ capture card or pre-filled WhatsApp button immediately when the buyer mentions any of:
- Specific quantity (`"500 pcs"`, `"1 container"`, `"20GP"`, `"MOQ"`)
- Target pricing or Incoterms (`"FOB"`, `"CIF"`, `"DDP"`, `"price list"`, `"quotation"`)
- Custom drawings/samples (`"CAD"`, `"STEP"`, `"logo"`, `"OEM"`, `"sample"`)
- Urgent timeline (`"need by next month"`, `"urgent order"`)
