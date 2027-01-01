# Changelog

## 2.11.0 — 2027-01-01

- `get_recent_trades`, `get_token_transactions` and `get_wallet_history` take `category` (swap, transfer, liquidity, other) and then return these wallet moves instead of trades.
- Trades carry `category`, `subcategory`, `paid_with`, `paid_amount`, `network_fee`, `tip`, `platform_fee` and `value_without_fees`. They are null for older trades.

## 2.10.0 — 2027-01-01

- **Sniper tools** (solana, bnb, base, eth, rh), read-only. A sniper is a wallet whose first buy of a token lands within 3 seconds of the token's first trade. Tracked since 2026-12-29:
  - `get_sniper_leaderboard`, `get_sniper_profile`, `get_sniper_snipes`, `get_sniper_activity`, `get_sniper_calendar`, `get_linked_snipers`, `get_sniper_stats` — snipers of a chain and single wallets.
  - `get_token_snipers`, `get_token_first_buyers`, `get_token_sniper_chart`, `get_tokens_snipers_batch` — who bought a token first, what they hold and when they sold.
  - `get_deployer_snipers` — wallets that snipe the same dev again and again.
  - `classify_wallets` — is a wallet a sniper, KOL, smart money or dev, up to 100 per request.
- The server instructions and `get_started` mention the sniper tools.

- Five more deployer tools: `get_almost_bonded_tokens`, `get_deployer_history`, `get_linked_deployers`, `get_deployer_best_tokens`, `get_deployer_stats`.
- Elysium and market cap on every chain in the server instructions and `get_started`.

## 2.9.0 — 2026-12-15

- **Token deployer tools** (solana, bnb, base, eth, rh), read-only:
  - `get_token_deployer` — who created a token, the dev's tier and bond rate, the dev's position in the token and their other tokens.
  - `get_deployer_profile` — tier with reasons, launch and bonding stats, ATH performance, the dev's own trading, creator fees, funding source, KOL and smart money buys.
  - `get_deployer_tokens` — the tokens a dev created, filterable by status, paginated.
  - `get_deployer_activity` — launches, migrations, dev buys and sells, transfers and fee claims.
  - `get_deployer_leaderboard` — the best devs per chain and period.
  - `get_deployer_feed` — recent launches and migrations with the dev behind each.
- The server instructions and `get_started` mention the deployer tools.

## 2.8.2 — 2026-12-08

- Clearer descriptions for ten tools (`get_leaderboard`, `get_signal_history`, `get_signals`, `compare_tokens`, `compare_wallets`, `get_wallet_connections`, `list_wallets`, `get_wallet_holdings`, `get_pnl_calendar`, `get_recent_trades`): each now says what it returns, in which order, and which sibling tool to use instead. `get_leaderboard` states that it ranks by USD trading volume, and `get_signal_history` that it records which signals fired, not how the tokens performed afterwards.
- `get_wallet_connections` and `get_signal_history` now return no more entries than `limit` asks for.

## 2.8.1 — 2026-12-08

- Runs over stdio with `python MCP_server.py --stdio` (or `MCP_TRANSPORT=stdio`), for local clients and directory build checks. The key comes from `CABALSPY_API_KEY`; without one the tools use the public demo. The hosted server is unchanged.
- Repository: Dependabot for pip and GitHub Actions, CodeQL code scanning, security policy.

## 2.8.0 — 2026-11-15

- `get_token_transactions` takes `since` (ISO 8601, Unix seconds or milliseconds) to return only trades from that time on; a check that finds no new trade costs no credits. It also takes `cursor` for paging, and its description mentions the market cap at each trade.
- `get_token_holders` takes `cursor` for paging. Market cap and price are described as available on every chain, not only Solana.
- `get_signals` no longer says Smart Money signals are unavailable on Ethereum; they are.
- The server instructions no longer contain an email address: for `feature_not_enabled` they tell the model that the platform can request callouts from CabalSpy. The error itself still carries the contact.
- `server.json`: title, icon and repository for the MCP registry.

## 2.7.0 — 2026-11-01

- **Copy trading tool** for CabalSpy ID instances, read-only: `csid_copy_trading`.
  - `view=instructions` (default) — the latest copy instructions of your platform or of one user (`external_id` or `csid_id`), optionally by `status` (pending, executed, failed, skipped, expired): trader, side, token, chain, mint, amount in USD (buys) or share to sell (sells), price and price limit, and what your platform reported back (executed amount, tx signature, note).
  - `view=settings` — one user's copy settings per trader in their Trade Feed: enabled, mode, amount/percent, cap, sides, slippage and whether another platform manages copying of that trader.
- `consent_required` (403) is passed through with a hint that the user has to grant the `trade_feed` consent, instead of the generic auth answer.
- `get_started`, the server instructions and the README describe copy trading.

## 2.6.0 — 2026-10-31

- **Callouts tools** for CabalSpy ID instances with the callouts extra, all read-only:
  - `csid_callouts` — the latest callouts of your platform, for one token (`chain` + `mint`) or for one user (`external_id` or `csid_id`): token, author, call time, market cap at the call, now/peak multiple, `score_x` and tracking phase.
  - `csid_callout_leaderboard` — your best callers per period (6h/1d/7d/30d), sorted by `avg_peak_x`, `best_peak_x`, `sum_peak_x`, `hit_rate`, `callouts` or `median_peak_x`; `chain`, `min_callouts` and `hit_x` filters.
  - `csid_callout_stats` — one user's callout track record per period.
- `feature_not_enabled` (403) is passed through as its own error with a hint that callouts are switched on per instance on request (contact@cabalspy.xyz), instead of the generic auth answer.
- `csid_competitions` shows callout competitions: `kind` (`trading` or `callouts`) and `min_callouts` / `hit_x` in the list and detail.
- `get_started`, the server instructions and the README describe callouts.

## 2.5.0 — 2026-10-31

- **White-label tools** for platforms that import their own users into a CabalSpy ID instance, all read-only:
  - `csid_platform_user` — one of your users by your own user id (`external_id`): wallets with trust status, X/Telegram/KOL badge, trading stats per chain for a period, latest trades and theses.
  - `csid_platform_leaderboard` — your platform's users ranked on one chain by `pnl_usd`, `pnl`, `volume`, `win_rate` or `trades`; `verified_only` narrows it to payment-verified wallets.
  - `csid_competitions` — your trading competitions (filter by status); with `competition_id` the rules, every rule change and the current standings.
- `get_started` and the server instructions describe white-label.

## 2.4.0 — 2026-10-26

- **Calls:** `get_calls` returns the curated CabalSpy calls (the ones posted in Discord) with their trigger wallets and 24 h performance; `get_call_stats` the hit rates per chain and tier. This version ran on mcp.cabalspy.xyz before it reached this repository.

## 2.3.0 — 2026-10-15

- **CabalSpy ID (SocialFi) tools**, all read-only:
  - `csid_profile` — verified identity by X handle, CSID id, X id or wallet: X account, Telegram, KOL badge, verified wallets per chain, 7-day activity.
  - `csid_wallet_owner` — who proved ownership of 1 to 100 wallets, or `verified: false`.
  - `csid_kols` — KOLs with a reviewed CabalSpy ID badge, per chain.
  - `csid_token_theses` — bull/bear summary and theses for one token, each with the author's live position and PnL; `sort`, `stance`, `scope`, cursor.
  - `csid_latest_theses`, `csid_user_theses`, `csid_thesis` (with replies).
  - `csid_leaderboard` — your instance's verified traders ranked (every CabalSpy ID user on Enterprise).
- Identity tools work on the keyless demo with sandbox identities only. Theses and the leaderboard use the CabalSpy ID Data API (`api-id.cabalspy.xyz`, same key) and need a CabalSpy ID instance; without one they answer `csid_setup_required` / `no_instance` with the setup link.
- Optional `instance` argument, or `X-CSID-Instance` header / `csid_instance` query parameter, for accounts with several instances.
- Ethereum smart money: `eth` now accepts `smart` like the other EVM chains (already live since 2026-10-15).
- New setting `CSID_API_BASE`. User-Agent carries the server version.
- Dockerfile copies `MCP_server.py` (it referenced a file that is not in the repository).
- Offline tests in `tests/` (`pytest`).

## 2.2.0 — 2026-10-07

- Works without a key. A caller with no `X-CabalSpy-Key` now runs on the public demo key instead of getting `missing_api_key`: 20 requests per IP per day, data delayed 15 minutes, at most 5 rows per list.
- Demo results include the API's `demo` block, and the server instructions tell the model to say the data is delayed.
- `demo_limit_reached` is returned as its own error with the link to a free test key, instead of a generic `rate_limited`.
- The caller's IP is forwarded as `X-Real-IP`, so each user has their own demo budget. For it to count, point `CABALSPY_API_BASE` at the API on the same machine (the API trusts the header only from localhost).
- `get_started` describes the demo, including the keyless REST and WebSocket endpoints on `demo-api.cabalspy.xyz`.
- New setting `CABALSPY_DEMO_KEY` (default `demo`).

## 2.1.0 — 2026-10-02

- Token tools (`get_token_stats`, `get_token_holders`, `get_token_transactions`, `detect_bundles`) now return a `trade_url` for Solana tokens: the token page in the [CabalSpy Terminal](https://app.cabalspy.xyz/).
- `get_started` returns the website (`https://www.cabalspy.xyz/mcp/`) and the trading terminal.
- Fixed: `requirements.txt` now pins `mcp<2`. mcp 2.x renamed FastMCP, so a fresh install (including the Dockerfile) failed to start.
- Website and pricing links point to `www.cabalspy.xyz`.

## 2.0.0

- 21 read-only tools covering the full v1 API on Solana, Base, BNB Chain, Ethereum and Robinhood Chain.
