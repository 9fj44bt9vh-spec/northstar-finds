# NorthStar Finds | Launch and growth playbook

## Current state
This is a working static preview storefront, **not a live commerce business**. Six sample product concepts are illustrative, with unverified prices and costs. Checkout is intentionally disabled. No supplier, payment processor, domain, tax setup, analytics, or fulfillment account is connected.

## Zero-upfront approach
1. Validate the brand name and legal availability before publishing commercially.
2. Use a free static host for the preview, or build the live product catalog directly in Square Online Free. Do not assume GitHub Pages is appropriate for full commercial transactions; use Square-hosted checkout for payments.
3. Register and verify a Square merchant account, then create real items and secure payment links. Replace each product's `checkout_url` and set `approved` to true **only** after supplier, pricing, inventory, returns, and fulfillment are verified. Alternatively recreate the storefront in Square Online for an integrated cart.
4. Select a no-monthly-fee print-on-demand or dropship supplier; confirm cash flow because suppliers may charge before payout settles.
5. Replace `hello@example.com` with a real customer service address, publish privacy, terms, shipping, and returns policies, and review tax obligations and business registration before accepting orders.
6. Remove the `noindex,nofollow` meta tag only after launch readiness, and publish real product detail pages, verified photos, structured Product/Offer markup, and sitemap. Do not mark sample concepts as purchasable in schema.

## Stage 2: Automation
- Enter real last-30-day orders and research-derived popularity/search interest (0-100) in `data/metrics.csv` weekly. Do not present subjective scores as Google Trends data.
- The scheduled GitHub Actions workflow runs `scripts/refresh.py` weekly and updates catalog ranking and `data/review.md`.
- Approved products with checkout links may be displayed as purchasable; unapproved concepts remain unavailable.
- Human review is required for supplier changes, price changes, legal content, and new product activation. No credentials should be stored in the repository.
- To add a true trend feed, connect an authorized provider server-side and document its source, update cadence, and rate limits. This is NOT currently connected.

## Stage 3: Growth operating rules
- Review weekly: impressions, clicks, conversion, orders, refunds, gross margin, fulfillment defects.
- Promote a product only when verified supplier capacity, >=25% modeled contribution margin, and reliable fulfillment are present. Threshold is a management choice, not a guarantee.
- Pause checkout links for stockouts, unverified suppliers, or persistent complaints. Never auto-publish unverified claims or reviews.
- Publish 2 useful category-specific buyer guides per month with direct answers to real customer questions; link to approved products only.
- Experiment with one category at a time. Reinvest only realized profits; avoid paid subscriptions and ads until positive unit economics are established.

## Launch sequence
**Days 1-7:** Validate brand, suppliers, samples if feasible, policies, merchant account, fulfillment and checkout tests.
**Days 8-14:** Replace concepts with 3-6 verified listings, publish product detail pages and search metadata, configure Search Console, test mobile checkout and refunds.
**Days 15-30:** Publish educational buyer guides, collect baseline traffic, refine descriptions and product selection using measured data.
**Days 31-90:** Weekly product scoring; monthly category review; test organic content and referrals; scale only profitable products.

## Profit planning scenario, not forecast
At $50 average order value and 25% net margin, $4,000 net profit needs $16,000 sales or 320 orders/month. At 2% conversion that implies about 16,000 qualified visits/month. Real margin, traffic, refunds, taxes, and conversion may differ substantially. No guaranteed revenue.

## SEO / AEO launch checklist
- Unique, factual product title, description, specifications, price, availability, shipping and return policy per approved SKU.
- Customer-focused FAQs answering direct questions without invented facts.
- Product and Offer JSON-LD only for genuinely purchasable products, validated in Google's Rich Results Test.
- Merchant Center feed and Search Console sitemap after verified domain/site is live.
- Accurate image alt text, accessible headings, internal category links, canonical URLs, page performance checks.

## Technical operation
Preview locally: `python -m http.server 8000` from this directory, then open localhost:8000.
Update scores: `python scripts/refresh.py`.
Host the static preview via GitHub Pages or equivalent. GitHub Actions schedule requires the repository workflow to be enabled; schedules can be delayed. Product updates are based on **provided metrics**, not live marketplace integrations.

## Reference documentation
- Square Free: https://squareup.com/us/en/online-store/plans
- Square payment links: https://squareup.com/help/us/en/article/6692-get-started-with-square-checkout-links
- GitHub Pages: https://docs.github.com/pages/quickstart
- Google product markup: https://developers.google.com/search/docs/appearance/structured-data/merchant-listing
- Google sitemaps: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
