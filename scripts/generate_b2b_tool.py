#!/usr/bin/env python3
"""
B2B Export AI & Interactive Tool Generator (Zero-Dependency Python 3)

Generates production-ready, self-contained, scoped HTML/CSS/JS widgets for B2B export websites
(WordPress Elementor/Gutenberg, Shopify B2B, Webflow, Custom HTML) plus llms.txt files.

Supported --type modes:
  - cbm-calculator       : Container Load & CBM Estimator (20GP / 40GP / 40HQ) with RFQ/WhatsApp handoff
  - moq-quote-estimator  : Tiered MOQ & FOB/CIF Instant Quote Estimator with RFQ/WhatsApp handoff
  - llms-txt             : Spec-compliant B2B factory llms.txt for AI search discovery

Usage:
  python3 scripts/generate_b2b_tool.py --type cbm-calculator --brand "Acme Mfg" --whatsapp "8613800138000" --output cbm.html
  python3 scripts/generate_b2b_tool.py --type moq-quote-estimator --brand "Acme Mfg" --product "CNC Enclosure" --output quote.html
  python3 scripts/generate_b2b_tool.py --type llms-txt --brand "Acme Mfg" --domain "https://acme-mfg.com" --output llms.txt
"""

import argparse
import html
import sys


def render_cbm_calculator(brand: str, whatsapp: str, accent: str) -> str:
    brand_esc = html.escape(brand)
    wa_clean = "".join(ch for ch in whatsapp if ch.isdigit())
    return f"""<!-- {brand_esc} — B2B CBM & Container Load Calculator (Zero-Dependency Embed) -->
<div class="b2b-cbm-widget" id="b2b-cbm-widget">
  <style>
    .b2b-cbm-widget {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 720px; margin: 24px auto; padding: 24px; border: 1px solid #e2e8f0; border-radius: 12px; background: #ffffff; color: #0f172a; box-sizing: border-box; }}
    .b2b-cbm-widget * {{ box-sizing: border-box; }}
    .b2b-cbm-header h3 {{ margin: 0 0 6px; font-size: 20px; font-weight: 700; }}
    .b2b-cbm-header p {{ margin: 0 0 18px; font-size: 14px; color: #475569; }}
    .b2b-cbm-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 12px; margin-bottom: 16px; }}
    .b2b-cbm-field label {{ display: block; font-size: 12px; font-weight: 600; color: #334155; margin-bottom: 4px; }}
    .b2b-cbm-field input {{ width: 100%; padding: 10px 12px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 14px; }}
    .b2b-cbm-results {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; background: #f8fafc; padding: 16px; border-radius: 10px; margin: 16px 0; }}
    .b2b-cbm-stat {{ background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; }}
    .b2b-cbm-stat span {{ display: block; font-size: 12px; color: #64748b; }}
    .b2b-cbm-stat strong {{ display: block; font-size: 18px; color: #0f172a; margin-top: 4px; }}
    .b2b-cbm-actions {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-top: 14px; }}
    .b2b-cbm-btn {{ display: inline-block; padding: 12px 18px; border-radius: 8px; font-size: 14px; font-weight: 600; text-decoration: none; cursor: pointer; border: none; }}
    .b2b-cbm-btn-primary {{ background: {accent}; color: #ffffff; }}
    .b2b-cbm-note {{ font-size: 12px; color: #64748b; margin-top: 12px; }}
  </style>

  <div class="b2b-cbm-header">
    <h3>CBM &amp; Container Load Calculator</h3>
    <p>Estimate total shipping volume (CBM), gross weight, and 20GP / 40GP / 40HQ container fit for your {brand_esc} order.</p>
  </div>

  <div class="b2b-cbm-grid">
    <div class="b2b-cbm-field"><label for="cbm-l">Carton Length (cm)</label><input id="cbm-l" type="number" min="1" value="50"></div>
    <div class="b2b-cbm-field"><label for="cbm-w">Carton Width (cm)</label><input id="cbm-w" type="number" min="1" value="40"></div>
    <div class="b2b-cbm-field"><label for="cbm-h">Carton Height (cm)</label><input id="cbm-h" type="number" min="1" value="35"></div>
    <div class="b2b-cbm-field"><label for="cbm-kg">Gross Weight / Carton (kg)</label><input id="cbm-kg" type="number" min="0.1" step="0.1" value="14"></div>
    <div class="b2b-cbm-field"><label for="cbm-qty">Total Cartons</label><input id="cbm-qty" type="number" min="1" value="200"></div>
  </div>

  <div class="b2b-cbm-results">
    <div class="b2b-cbm-stat"><span>Total Volume</span><strong id="cbm-total">14.00 CBM</strong></div>
    <div class="b2b-cbm-stat"><span>Total Gross Weight</span><strong id="cbm-weight">2,800 kg</strong></div>
    <div class="b2b-cbm-stat"><span>Recommended Container</span><strong id="cbm-rec">1 &times; 20GP (50% full)</strong></div>
    <div class="b2b-cbm-stat"><span>Max Cartons (20GP / 40HQ)</span><strong id="cbm-max">400 / 971 ctns</strong></div>
  </div>

  <div class="b2b-cbm-actions">
    <a id="cbm-wa-cta" class="b2b-cbm-btn b2b-cbm-btn-primary" href="#" target="_blank" rel="noopener">Get FOB/CIF Freight Quote for This Load</a>
  </div>
  <p class="b2b-cbm-note">* Usable volume reference: 20GP &approx; 28 CBM, 40GP &approx; 58 CBM, 40HQ &approx; 68 CBM (palletized loads hold ~10-15% less). Estimate for reference only; final loading plan confirmed by {brand_esc}.</p>

  <script>
    (function() {{
      var ids = ["cbm-l", "cbm-w", "cbm-h", "cbm-kg", "cbm-qty"];
      var waNum = "{wa_clean}";
      var interacted = false;

      function calc() {{
        var l = Math.max(0, parseFloat(document.getElementById("cbm-l").value) || 0);
        var w = Math.max(0, parseFloat(document.getElementById("cbm-w").value) || 0);
        var h = Math.max(0, parseFloat(document.getElementById("cbm-h").value) || 0);
        var kg = Math.max(0, parseFloat(document.getElementById("cbm-kg").value) || 0);
        var qty = Math.max(0, parseInt(document.getElementById("cbm-qty").value, 10) || 0);

        var unitCbm = (l * w * h) / 1000000;
        var totalCbm = unitCbm * qty;
        var totalKg = kg * qty;

        var rec = "LCL Shipment";
        if (totalCbm >= 15 && totalCbm <= 28) rec = "1 x 20GP (" + Math.round((totalCbm / 28) * 100) + "% full)";
        else if (totalCbm > 28 && totalCbm <= 58) rec = "1 x 40GP (" + Math.round((totalCbm / 58) * 100) + "% full)";
        else if (totalCbm > 58 && totalCbm <= 68) rec = "1 x 40HQ (" + Math.round((totalCbm / 68) * 100) + "% full)";
        else if (totalCbm > 68) rec = Math.ceil(totalCbm / 68) + " x 40HQ";

        var max20 = unitCbm > 0 ? Math.floor(28 / unitCbm) : 0;
        var max40hq = unitCbm > 0 ? Math.floor(68 / unitCbm) : 0;

        document.getElementById("cbm-total").textContent = totalCbm.toFixed(2) + " CBM";
        document.getElementById("cbm-weight").textContent = Math.round(totalKg).toLocaleString() + " kg";
        document.getElementById("cbm-rec").textContent = rec;
        document.getElementById("cbm-max").textContent = max20.toLocaleString() + " / " + max40hq.toLocaleString() + " ctns";

        var msg = "Hi {brand_esc}, I used your CBM calculator: " + qty + " cartons (" + l + "x" + w + "x" + h + "cm), total " + totalCbm.toFixed(2) + " CBM / " + Math.round(totalKg) + " kg (" + rec + "). Could you share a formal FOB/CIF quote?";
        var cta = document.getElementById("cbm-wa-cta");
        cta.href = waNum ? ("https://wa.me/" + waNum + "?text=" + encodeURIComponent(msg)) : "#contact";
      }}

      ids.forEach(function(id) {{
        document.getElementById(id).addEventListener("input", function() {{
          calc();
          if (!interacted) {{
            interacted = true;
            window.dataLayer = window.dataLayer || [];
            window.dataLayer.push({{ event: "b2b_tool_interact", tool_name: "cbm_calculator" }});
          }}
        }});
      }});

      document.getElementById("cbm-wa-cta").addEventListener("click", function() {{
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({{ event: "b2b_tool_rfq_handoff", tool_name: "cbm_calculator" }});
      }});

      calc();
    }})();
  </script>
</div>
"""


def render_moq_quote_estimator(brand: str, product: str, whatsapp: str, accent: str) -> str:
    brand_esc = html.escape(brand)
    prod_esc = html.escape(product)
    wa_clean = "".join(ch for ch in whatsapp if ch.isdigit())
    return f"""<!-- {brand_esc} — Tiered MOQ & Instant Quote Estimator (Zero-Dependency Embed) -->
<div class="b2b-quote-widget" id="b2b-quote-widget">
  <style>
    .b2b-quote-widget {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 720px; margin: 24px auto; padding: 24px; border: 1px solid #e2e8f0; border-radius: 12px; background: #ffffff; color: #0f172a; box-sizing: border-box; }}
    .b2b-quote-widget * {{ box-sizing: border-box; }}
    .b2b-quote-widget h3 {{ margin: 0 0 6px; font-size: 20px; font-weight: 700; }}
    .b2b-quote-widget p.sub {{ margin: 0 0 18px; font-size: 14px; color: #475569; }}
    .b2b-q-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin-bottom: 16px; }}
    .b2b-q-field label {{ display: block; font-size: 12px; font-weight: 600; color: #334155; margin-bottom: 4px; }}
    .b2b-q-field input, .b2b-q-field select {{ width: 100%; padding: 10px 12px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 14px; background: #fff; }}
    .b2b-q-box {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 16px; margin: 16px 0; }}
    .b2b-q-metric span {{ display: block; font-size: 12px; color: #64748b; }}
    .b2b-q-metric strong {{ display: block; font-size: 22px; color: #0f172a; margin-top: 2px; }}
    .b2b-q-btn {{ display: inline-block; padding: 12px 20px; border-radius: 8px; font-size: 14px; font-weight: 600; text-decoration: none; background: {accent}; color: #ffffff; }}
    .b2b-q-note {{ font-size: 12px; color: #64748b; margin-top: 12px; }}
  </style>

  <h3>Instant Wholesale Estimate — {prod_esc}</h3>
  <p class="sub">Adjust quantity and customization options to preview indicative factory-direct pricing tiers.</p>

  <div class="b2b-q-grid">
    <div class="b2b-q-field">
      <label for="q-qty">Order Quantity (pcs)</label>
      <input id="q-qty" type="number" min="100" step="50" value="500">
    </div>
    <div class="b2b-q-field">
      <label for="q-custom">OEM / Customization</label>
      <select id="q-custom">
        <option value="0">Standard Stock Spec (+$0.00/pc)</option>
        <option value="0.8">Custom Logo / Laser Engraving (+$0.80/pc)</option>
        <option value="2.2">Full OEM Color &amp; Retail Box (+$2.20/pc)</option>
      </select>
    </div>
    <div class="b2b-q-field">
      <label for="q-term">Preferred Incoterm</label>
      <select id="q-term">
        <option value="FOB">FOB (Factory Nearest Port)</option>
        <option value="EXW">EXW (Ex-Works Factory)</option>
        <option value="CIF">CIF (Sea Freight to Your Port)</option>
        <option value="DDP">DDP (Door-to-Door Delivered)</option>
      </select>
    </div>
  </div>

  <div class="b2b-q-box">
    <div class="b2b-q-metric"><span>Indicative Unit Price</span><strong id="q-unit">$12.50 / pc</strong></div>
    <div class="b2b-q-metric"><span>Estimated Subtotal</span><strong id="q-total">$6,250 USD</strong></div>
    <div class="b2b-q-metric"><span>Est. Production Lead Time</span><strong id="q-lead">15-20 days</strong></div>
  </div>

  <a id="q-cta" class="b2b-q-btn" href="#" target="_blank" rel="noopener">Lock In Formal Quote for This Quantity</a>
  <p class="b2b-q-note">* Sample tier values shown — replace tiers in script with your verified factory price matrix. Estimate for reference only; final FOB/CIF/DDP quotation confirmed by {brand_esc}.</p>

  <script>
    (function() {{
      // Replace these sample unit price tiers with your verified factory pricing
      var tiers = [
        {{ min: 100, price: 14.50, lead: "12-15 days" }},
        {{ min: 500, price: 12.50, lead: "15-20 days" }},
        {{ min: 2000, price: 10.80, lead: "20-25 days" }},
        {{ min: 5000, price: 9.40, lead: "25-35 days" }}
      ];
      var waNum = "{wa_clean}";
      var interacted = false;

      function update() {{
        var qty = Math.max(100, parseInt(document.getElementById("q-qty").value, 10) || 100);
        var addon = parseFloat(document.getElementById("q-custom").value) || 0;
        var term = document.getElementById("q-term").value;
        var customText = document.getElementById("q-custom").options[document.getElementById("q-custom").selectedIndex].text;

        var active = tiers[0];
        for (var i = 0; i < tiers.length; i++) {{
          if (qty >= tiers[i].min) active = tiers[i];
        }}
        var unit = active.price + addon;
        var subtotal = unit * qty;

        document.getElementById("q-unit").textContent = "$" + unit.toFixed(2) + " / pc";
        document.getElementById("q-total").textContent = "$" + Math.round(subtotal).toLocaleString() + " USD";
        document.getElementById("q-lead").textContent = active.lead;

        var msg = "Hi {brand_esc}, I'd like a formal " + term + " quote for {prod_esc}: Qty " + qty + " pcs, Option: " + customText + " (Est. $" + unit.toFixed(2) + "/pc).";
        document.getElementById("q-cta").href = waNum ? ("https://wa.me/" + waNum + "?text=" + encodeURIComponent(msg)) : "#contact";
      }}

      ["q-qty", "q-custom", "q-term"].forEach(function(id) {{
        document.getElementById(id).addEventListener("input", function() {{
          update();
          if (!interacted) {{
            interacted = true;
            window.dataLayer = window.dataLayer || [];
            window.dataLayer.push({{ event: "b2b_tool_interact", tool_name: "moq_quote_estimator" }});
          }}
        }});
      }});

      document.getElementById("q-cta").addEventListener("click", function() {{
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({{ event: "b2b_tool_rfq_handoff", tool_name: "moq_quote_estimator" }});
      }});

      update();
    }})();
  </script>
</div>
"""


def render_llms_txt(brand: str, domain: str, product: str) -> str:
    base = domain.rstrip("/")
    return f"""# {brand}

> Direct B2B OEM/ODM manufacturer specializing in {product}. Replace placeholder URLs and specs below with verified factory facts before deploying to {base}/llms.txt.

## Company Overview
- Business Type: Direct Export Manufacturer (OEM / ODM / Wholesale)
- Core Products: {product}
- Supported Incoterms: EXW, FOB, CIF, DDP
- Typical MOQ: [Replace with verified MOQ, e.g., 200 pcs]
- Sample Lead Time: [Replace with verified lead time, e.g., 5-7 business days]
- Export Sales Email: sales@{base.replace("https://", "").replace("http://", "").split("/")[0]}

## Core Product Categories
- [All Products Catalog]({base}/products/): Complete B2B product lineup with material grades, dimensions, and MOQ.
- [{product}]({base}/products/{product.lower().replace(" ", "-")}/): Technical specifications, tolerances, and OEM customization options.

## Capabilities & Quality Control
- [OEM & ODM Custom Manufacturing]({base}/oem-odm/): Custom tooling, private labeling, CAD/STEP drawing review under NDA.
- [Quality Assurance & Certifications]({base}/quality-control/): Inspection workflow and verified compliance documentation.

## Interactive Buyer Tools
- [CBM & Container Load Calculator]({base}/tools/cbm-calculator/): Estimate 20GP / 40GP / 40HQ container utilization.
- [Wholesale Quote Request]({base}/contact/): Direct factory quotation within [12/24] business hours.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate zero-dependency B2B export interactive tools or llms.txt.")
    ap.add_argument("--type", required=True, choices=["cbm-calculator", "moq-quote-estimator", "llms-txt"], help="Asset type to generate")
    ap.add_argument("--brand", default="Your Factory Name", help="Company / Brand name")
    ap.add_argument("--product", default="Custom Industrial Parts", help="Core product name (for quote estimator & llms.txt)")
    ap.add_argument("--domain", default="https://yourdomain.com", help="Website root domain (for llms.txt)")
    ap.add_argument("--whatsapp", default="", help="WhatsApp number with country code, digits only (e.g. 8613800138000)")
    ap.add_argument("--accent", default="#0f62fe", help="Primary brand hex color (default: #0f62fe)")
    ap.add_argument("--output", default="", help="Optional output file path (prints to stdout if omitted)")
    args = ap.parse_args()

    if args.type == "cbm-calculator":
        content = render_cbm_calculator(args.brand, args.whatsapp, args.accent)
    elif args.type == "moq-quote-estimator":
        content = render_moq_quote_estimator(args.brand, args.product, args.whatsapp, args.accent)
    else:
        content = render_llms_txt(args.brand, args.domain, args.product)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(content)
        print(f"Generated {args.type} -> {args.output}")
    else:
        print(content)
    return 0


if __name__ == "__main__":
    sys.exit(main())
