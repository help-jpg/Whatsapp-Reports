import requests
import os
from datetime import datetime, timedelta, timezone

# ── Config (set these as GitHub Secrets) ──────────────────────────────────────
SHOPIFY_STORE    = os.environ["SHOPIFY_STORE"]       # e.g. mystore.myshopify.com
SHOPIFY_TOKEN    = os.environ["SHOPIFY_TOKEN"]       # Admin API access token
CALLMEBOT_PHONE  = os.environ["CALLMEBOT_PHONE"]     # e.g. 911234567890
CALLMEBOT_APIKEY = os.environ["CALLMEBOT_APIKEY"]    # API key from CallMeBot

# ── Date range: yesterday (full day) ──────────────────────────────────────────
today     = datetime.now(timezone.utc).date()
yesterday = today - timedelta(days=1)
date_from = f"{yesterday}T00:00:00Z"
date_to   = f"{yesterday}T23:59:59Z"

# ── Fetch orders from Shopify ─────────────────────────────────────────────────
def fetch_orders():
    url = f"https://{SHOPIFY_STORE}/admin/api/2024-01/orders.json"
    headers = {"X-Shopify-Access-Token": SHOPIFY_TOKEN}
    params  = {
        "status":          "any",
        "created_at_min":  date_from,
        "created_at_max":  date_to,
        "limit":           250,
        "fields":          "id,total_price,financial_status,line_items,cancel_reason"
    }
    resp = requests.get(url, headers=headers, params=params)
    resp.raise_for_status()
    return resp.json().get("orders", [])

# ── Build the report summary ──────────────────────────────────────────────────
def build_report(orders):
    total_orders  = len(orders)
    total_revenue = sum(float(o["total_price"]) for o in orders)
    paid_orders   = sum(1 for o in orders if o["financial_status"] == "paid")
    cancelled     = sum(1 for o in orders if o.get("cancel_reason"))

    # Top products by quantity sold
    product_counts = {}
    for order in orders:
        for item in order.get("line_items", []):
            name = item["title"]
            qty  = item["quantity"]
            product_counts[name] = product_counts.get(name, 0) + qty

    top_products = sorted(product_counts.items(), key=lambda x: x[1], reverse=True)[:5]

    report_date = yesterday.strftime("%d %b %Y")
    lines = [
        f"📊 *Shopify Daily Report*",
        f"📅 {report_date}",
        f"",
        f"🛒 Total Orders: *{total_orders}*",
        f"✅ Paid Orders: *{paid_orders}*",
        f"❌ Cancelled: *{cancelled}*",
        f"💰 Revenue: *₹{total_revenue:,.2f}*",
        f"",
        f"🏆 *Top Products:*",
    ]

    if top_products:
        for i, (name, qty) in enumerate(top_products, 1):
            short_name = name[:30] + "…" if len(name) > 30 else name
            lines.append(f"  {i}. {short_name} ({qty} sold)")
    else:
        lines.append("  No sales yesterday.")

    return "\n".join(lines)

# ── Send WhatsApp message via CallMeBot ───────────────────────────────────────
def send_whatsapp(message):
    url = "https://api.callmebot.com/whatsapp.php"
    params = {
        "phone":  CALLMEBOT_PHONE,
        "text":   message,
        "apikey": CALLMEBOT_APIKEY
    }
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    print("✅ WhatsApp message sent!")
    print(f"Response: {resp.text}")

# ── Main ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"Fetching Shopify orders for {yesterday}...")
    orders = fetch_orders()
    report = build_report(orders)
    print("\n--- Report Preview ---")
    print(report)
    print("----------------------\n")
    send_whatsapp(report)
