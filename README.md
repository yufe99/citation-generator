# ChicagoCitation — Chicago Citation Generator

**Live site: https://chicagocitation.online**

Free Chicago / MLA / APA / Harvard citation generator. Chicago entry, MLA main, APA coverage.

Build: `python3 build.py` -> `site/` static pages (Cloudflare Pages project `citation-generator`, API in `site/functions/`).

Chicago: both systems (Notes & Bibliography full/shortened/bibliography trio, Author-Date), 17th/18th edition switch (book place + et al. thresholds), DOI auto-fill via Crossref, ISBN via Open Library, URL parsed locally only. Verify: `node test_chicago.js` (mocked fetch, no network).

Google sign-in + Waffo checkout (Free unlimited generation; Pro Monthly $4.99/mo, Pro Yearly $39/yr for cloud projects, batch auto-fill, BibTeX export). See `AUTH-PAYMENTS.md`.
