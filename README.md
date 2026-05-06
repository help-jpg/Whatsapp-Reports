# 📊 Shopify Daily WhatsApp Report

Automatically sends a Shopify daily sales report to your WhatsApp every morning at **9:00 AM IST** using GitHub Actions (free) + CallMeBot (free).

---

## 📁 Folder Structure

```
shopify-whatsapp-report/
├── shopify_report.py                   ← Main script
├── requirements.txt                    ← Python dependencies
├── README.md                           ← This file
└── .github/
    └── workflows/
        └── shopify_report.yml          ← GitHub Actions schedule
```

---

## 🚀 Setup Steps

### 1. Activate CallMeBot (one time only)
Send this message on WhatsApp to **+34 644 60 35 72**:
```
I allow callmebot to send me messages
```
You will receive your **API key** back in a few seconds.

---

### 2. Get your Shopify API Token
1. Go to Shopify Admin → **Settings → Apps → Develop apps**
2. Click **Create an app** → give it any name
3. Click **Configure Admin API scopes**
4. Enable `read_orders` → Save
5. Click **Install app** → Copy the **Admin API access token**

---

### 3. Upload this folder to GitHub
1. Go to [github.com](https://github.com) → **New repository** (can be private)
2. Upload all files keeping the same folder structure
3. Make sure `.github/workflows/shopify_report.yml` is in the right place

---

### 4. Add GitHub Secrets
Go to your repo → **Settings → Secrets and variables → Actions → New repository secret**

Add these 4 secrets:

| Secret Name        | Value                                 |
|--------------------|---------------------------------------|
| `SHOPIFY_STORE`    | `yourstore.myshopify.com`             |
| `SHOPIFY_TOKEN`    | Your Admin API access token           |
| `CALLMEBOT_PHONE`  | Your number with country code e.g. `911234567890` |
| `CALLMEBOT_APIKEY` | The key CallMeBot sent you            |

---

### 5. Test it manually
Go to your repo → **Actions** tab → **Shopify Daily WhatsApp Report** → **Run workflow**

If everything is set up correctly, you'll get a WhatsApp message within seconds!

---

## 📱 Sample WhatsApp Message

```
📊 Shopify Daily Report
📅 05 May 2026

🛒 Total Orders: 42
✅ Paid Orders: 39
❌ Cancelled: 3
💰 Revenue: ₹1,24,500.00

🏆 Top Products:
  1. Blue Cotton Kurta (18 sold)
  2. Linen Palazzo Set (11 sold)
  3. Printed Dupatta (7 sold)
  4. Embroidered Top (5 sold)
  5. Silk Saree (3 sold)
```

---

## ⏰ Schedule
Runs every day at **9:00 AM IST** (3:30 AM UTC). To change the time, edit the `cron` value in `.github/workflows/shopify_report.yml`.
