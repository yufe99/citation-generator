# ChicagoCitation — Google login + Waffo payments

Built 2026-12-16, deployed to production (https://chicagocitation.online).
Code: `site/functions/_lib/api.js` (adapted from Speech to Text backend),
frontend in `build.py`. KV namespace `citation-generator-kv`
(id in `site/wrangler.toml`, binding `CITE_KV`). `SESSION_SECRET` already
set as a Pages secret (generated, value nowhere in chat/files).

## Canonical offer (pricing / terms / refund / FAQ all aligned)

- Free $0: unlimited Chicago/MLA/APA/Harvard generation, DOI/ISBN
  auto-fill, browser bibliography, copy + TXT export. No sign-up needed.
- Pro Monthly $4.99/mo: 20 cloud projects, batch auto-fill ≤50, BibTeX.
- Pro Yearly $39/yr (best value): unlimited cloud projects, batch ≤200,
  BibTeX, priority support.
- Auto-renew until cancelled; access to end of paid period; 14-day
  full refund (yearly pro-rata after that). Reviewer
  waffotester@gmail.com auto-gets Pro Yearly on login.

## Live state after deploy

- `/api/auth/config` → `sign_in_ready:false` (no OAuth client yet)
- `/api/pay/status` → `environment:"test", ready:false, keysBound:false`
- Pricing buy buttons disabled "Coming soon" until pay status ready;
  they enable automatically, no copy change needed.
- Local API tests passed: anon 401s, Free project save 403
  `pro_required`, Pro Monthly save OK (limit 20), test checkout
  owner-only 403, admin-setup owner-only + honest 503 without key,
  webhook bad signature 401.

## Browser steps still needed (secrets never via chat)

1. Google Cloud Console: create OAuth Web client for
   chicagocitation.online. Authorized JavaScript origin
   `https://chicagocitation.online`; redirect URI
   `https://chicagocitation.online/api/auth/google/callback`.
   Put the client ID in `site/wrangler.toml` (`GOOGLE_CLIENT_ID` var),
   set the client secret with
   `wrangler pages secret put GOOGLE_CLIENT_SECRET --project-name citation-generator`
   (paste in terminal), redeploy, verify `sign_in_ready:true` and a
   real login lands on `/account/` showing Free plan.
2. Waffo: create store "ChicagoCitation" (personal/individual).
   In test mode, set `WAFFO_TEST_PRIVATE_KEY` secret the same way;
   note the store ID (`STO_...`).
3. Signed in as yufe99@gmail.com, open
   `/api/waffo/admin-setup?storeId=STO_xxx` — creates Pro monthly
   $4.99 / yearly $39 test products + webhook
   `https://chicagocitation.online/api/waffo/webhook` (10 events).
   Verify `/api/pay/status` → `ready:true, test_mode:true`.
4. Owner test checkout from /pricing/ (test card), return to
   `/pricing/?waffo_success=1`, confirm `/account/` shows Pro plan +
   expiry + project limit, save a cloud project, batch + BibTeX work.
   Fallback if webhook lags: `/api/pay/reconcile`.
5. Only then submit Waffo audit. After approval: set
   `WAFFO_PRIVATE_KEY` (prod) + `WAFFO_STORE_ID`, flip
   `WAFFO_ENVIRONMENT="prod"` in wrangler.toml, redeploy, run
   admin-setup again, verify `ready:true, mode:"live"` and the live
   checkout opens at $4.99. Test-granted Pro does not carry into prod.

## Update 2026-12-16 22:09
- GOOGLE_CLIENT_ID written to site/wrangler.toml; GOOGLE_CLIENT_SECRET
  already bound as Pages secret (sign_in_ready:true live, OAuth 302 OK).
- Waffo store STO_57OlBGFeDVrGz7lFh8LdXe written as WAFFO_TEST_STORE_ID.
- Production deploy 0661ead2. /api/pay/status: test, ready:false,
  keysBound:false — WAFFO_TEST_PRIVATE_KEY secret still needed, then
  owner admin-setup, then test checkout.
