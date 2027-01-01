# CabalSpy MCP Server: KOL, Smart Money, Deployer, Sniper & Insider Data for AI Agents

[![MCP Registry](https://img.shields.io/badge/MCP_Registry-xyz.cabalspy%2Fwallet--tracker-blueviolet?style=flat-square)](https://registry.modelcontextprotocol.io/v0/servers?search=xyz.cabalspy)
[![CabalSpy KOL & Smart Money MCP server – quality and maintenance score on Glama](https://glama.ai/mcp/servers/CabalSpy/CabalSpy-MCP-Server/badges/score.svg)](https://glama.ai/mcp/servers/CabalSpy/CabalSpy-MCP-Server)
[![MCP](https://img.shields.io/badge/MCP-compatible-blueviolet?style=flat-square)](https://modelcontextprotocol.io/)
[![Chains](https://img.shields.io/badge/chains-6-brightgreen?style=flat-square)](#chain-coverage)
[![Tools](https://img.shields.io/badge/tools-62-brightgreen?style=flat-square)](#tools)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

**Ask Claude, Cursor or any MCP client who is behind a token.** The CabalSpy MCP server connects AI assistants to [CabalSpy](https://www.cabalspy.xyz/), the labeled wallet API: KOLs, smart money, whales, token deployers (devs), snipers and insiders on **Solana, BNB Chain, Base, Ethereum, Robinhood Chain and Elysium**. 62 read-only tools, no code needed.

> *"Who created this token, and do that dev's coins usually bond?"* · *"Was it sniped, and do the snipers still hold?"* · *"What are Solana KOLs buying right now?"* · *"How many insiders hold it?"*

| Data | What you get | Chains |
|---|---|---|
| **[KOL API](https://www.cabalspy.xyz/kol-api/)** | 3,400+ KOL wallets with name, picture and X profile: live trades, holdings, PnL, win rate, leaderboards | all 6 |
| **[Smart Money API](https://www.cabalspy.xyz/smart-money-api/)** | 3,200+ smart money wallets, picked by their on-chain track record, with the same data | all 6 |
| **Whale wallets** | 25+ whales with trades, holdings and PnL | Solana |
| **[Token Deployer API](https://www.cabalspy.xyz/deployer-api/)** | The dev behind any token: 546,000+ deployer wallets and 3.3M+ launches with tier, bond rate, rug ratio, linked wallets, dev sells and almost bonded tokens | all except Elysium |
| **[Sniper API](https://www.cabalspy.xyz/sniper-api/)** | 37,000+ sniper wallets that buy within 3 seconds of a token's first trade: PnL, win rate, entry speed, hold time, and the first buyers of any token | all except Elysium |
| **[Insider API](https://www.cabalspy.xyz/insider-api/)** | How many insiders hold a token and how much of the supply they own | all 6 (supply share: not Elysium) |
| **Token data** | Holders, trades, buy pressure, price and market cap of any token that tracked wallets trade | all 6 |
| **[Signals](https://www.cabalspy.xyz/use-cases/kol-signals/)** | Cluster buys, entries and exits of KOL and smart money wallets | all 6 |
| **[Bundle detection](https://www.cabalspy.xyz/use-cases/kol-bundle-detection/)** | KOLs that buy together with hidden side wallets | Solana |
| **[Crypto Calls API](https://www.cabalspy.xyz/calls-api/)** | Curated token calls with measured 24-hour performance | Solana, BNB Chain, Ethereum, Robinhood Chain |
| **[CabalSpy ID](https://www.cabalspy.xyz/cabalspy-id/)** | Verified traders: X account, proven wallets, KOL badge, and token theses with the author's live position | all 6 |

Tier and bond rate exist on Solana, BNB Chain and Robinhood Chain, almost bonded tokens too. Snipers are tracked since December 29, 2026.

CabalSpy data runs in production at Axiom, Genius Terminal, Trojan and o1.exchange.

- **Remote endpoint:** `https://mcp.cabalspy.xyz/mcp`
- **Transport:** Streamable HTTP
- **Auth:** per-user API key via the `X-CabalSpy-Key` header — or none at all, see [Try it without a key](#try-it-without-a-key)
- **Free test key:** 1000 requests at [apidashboard.cabalspy.xyz](https://apidashboard.cabalspy.xyz/)
- **Pricing:** [cabalspy.xyz/pricing](https://www.cabalspy.xyz/pricing/)
- **Website:** [cabalspy.xyz/mcp](https://www.cabalspy.xyz/mcp/) — setup guide for Claude, Cursor and VS Code
- **Trade what you find:** [CabalSpy Terminal](https://app.cabalspy.xyz/)

## Chain coverage

| Chain | Identifier | Currency | Wallet types |
|---|---|---|---|
| Solana | `solana` | SOL | kol, smart, whale |
| Base | `base` | ETH | kol, smart |
| BNB Chain | `bnb` | BNB | kol, smart |
| Ethereum | `eth` | ETH | kol, smart |
| Robinhood Chain | `rh` | ETH | kol, smart |
| Elysium | `elysium` | HYPE | kol, smart |

### KOL tracking on Solana

The deepest coverage of the six. Solana is the only chain with whale wallets and `detect_bundles`, which finds KOL wallets buying through Jito bundles alongside side wallets they control.

> *"Was this token bundled?"* · *"Which whales are accumulating right now?"*

### KOL tracking on Base

Both kol and smart wallets, denominated in ETH. EVM address format.

> *"Which Base smart money wallets are up the most this month?"*

### KOL tracking on BNB Chain

Both kol and smart wallets, denominated in BNB.

> *"What are BNB Chain KOLs buying today?"*

### KOL tracking on Ethereum

Both kol and smart wallets are tracked on mainnet.

> *"Show me the Ethereum KOL leaderboard for the last 7 days."*

### KOL tracking on Robinhood Chain

Robinhood Chain is Robinhood's Ethereum L2 on the Arbitrum Orbit stack, with ETH as the gas token. Both kol and smart wallets are tracked.

> *"How much volume did Robinhood Chain KOLs do in the last 24 hours?"*

### KOL tracking on Elysium

Elysium is the Hyperliquid L2, with HYPE as the native currency. Both kol and smart wallets are tracked. Deployer and sniper tools do not cover it.

> *"Which Elysium KOLs made the most in the last 7 days?"*

## Tools

62 tools: 47 covering the full CabalSpy v1 API (including the curated calls, token deployers and snipers) and 15 for CabalSpy ID. All read-only.

### Wallets
| Tool | What it does |
|---|---|
| `lookup_wallet` | Identify an address across all chains and wallet types |
| `get_wallet_tracker` | Realized PnL, win rate, volume, trade counts for one wallet |
| `get_leaderboard` | Top wallets by performance for a chain, type and period |
| `list_wallets` | Browse all tracked wallets for a chain and type |
| `get_wallet_history` | Lifetime trading history, paginated, per token. With `category` the swaps and transfers of the wallet |
| `get_wallet_holdings` | Current onchain positions, read live |
| `get_pnl_calendar` | Daily and monthly realized profit and loss |
| `get_wallet_connections` | Wallets that trade the same tokens |
| `compare_wallets` | Up to 100 wallets in one request |

### Tokens
| Tool | What it does |
|---|---|
| `get_token_stats` | Who traded a token, buying pressure, entries |
| `get_token_holders` | Who still holds it, with market cap |
| `get_token_transactions` | Individual buys and sells with fees, most recent first. With `category` swaps and transfers |
| `compare_tokens` | Up to 100 tokens in one request |
| `detect_bundles` | Jito bundle detection with confidence and evidence. Solana only |

### Market activity
| Tool | What it does |
|---|---|
| `get_recent_trades` | The live feed with fees, optionally windowed to the last N minutes. With `category` swaps and transfers |
| `get_activity_metrics` | Trade count, unique wallets and volume over up to 24 hours |
| `get_signals` | Cluster, entry and exit signals |
| `get_signal_history` | Past signals for backtesting |
| `get_analytics` | Volume trend, most traded, win rate, top performers |
| `get_calls` | The curated CabalSpy calls with trigger wallets and 24 h performance |
| `get_call_stats` | Hit rates of the calls per chain and tier |

### Token deployers
| Tool | What it does |
|---|---|
| `get_token_deployer` | Who created a token, the dev's tier and bond rate, and whether the dev still holds |
| `get_deployer_profile` | A dev's full record: tier, bond rate, launches, ATHs, own trading, creator fees, funding, KOL buys |
| `get_deployer_tokens` | All tokens a dev created, with bonding status, market, distribution and the dev's position |
| `get_deployer_activity` | Launches, migrations, dev buys and sells, transfers and fee claims |
| `get_deployer_leaderboard` | The best devs per chain, by tier, migrations, bond rate or recent bonds |
| `get_deployer_feed` | Recent launches and migrations with the dev behind each, filterable by tier |
| `get_almost_bonded_tokens` | Tokens close to completing their bonding curve, with speed and the dev behind them |
| `get_deployer_history` | How a dev's rating developed day by day |
| `get_linked_deployers` | Other dev wallets funded by the same wallet |
| `get_deployer_best_tokens` | The best bonded tokens of highly rated devs |
| `get_deployer_stats` | Launches, bond rate and rugs of a whole chain |

### Snipers
| Tool | What it does |
|---|---|
| `get_sniper_leaderboard` | The best snipers of a chain by PnL, ROI, win rate, snipes or volume |
| `get_sniper_profile` | One sniper: speed, holding time, size, PnL, habits and where its money came from |
| `get_sniper_snipes` | Every token a sniper bought at launch, with entry, totals, holding and PnL |
| `get_sniper_activity` | Buys and sells of snipers, for a chain, wallet, token or dev |
| `get_sniper_calendar` | A sniper's results day by day |
| `get_linked_snipers` | Snipers that probably belong to the same operator |
| `get_sniper_stats` | How many launches of a chain get sniped, and how the snipers do |
| `get_token_snipers` | Who sniped a token, how much supply they hold and who sold |
| `get_token_first_buyers` | The first 100 buyers of a token with role, holding and PnL |
| `get_token_sniper_chart` | Supply held and volume traded by a token's snipers over time |
| `get_deployer_snipers` | Wallets that snipe the same dev again and again |
| `get_tokens_snipers_batch` | The sniper summary of up to 50 tokens in one request |
| `classify_wallets` | Is a wallet a sniper, KOL, smart money or dev, up to 100 in one request |

Sniper data starts on 2026-12-29 and covers Solana, BNB Chain, Base, Ethereum and Robinhood Chain.

### CabalSpy ID (SocialFi)
| Tool | What it does |
|---|---|
| `csid_profile` | Verified identity by X handle, CSID id, X id or wallet: X account, Telegram, KOL badge, verified wallets per chain, 7-day activity |
| `csid_wallet_owner` | Who proved ownership of a wallet (1 to 100 addresses), or `verified: false` |
| `csid_kols` | KOLs with a reviewed CabalSpy ID badge, per chain |
| `csid_token_theses` | Holder sentiment for one token: bull/bear summary and theses with each author's live position and PnL |
| `csid_latest_theses` | Newest theses across all tokens |
| `csid_user_theses` | Every thesis one person posted |
| `csid_thesis` | One thesis with its replies |
| `csid_leaderboard` | Your instance's verified traders ranked by volume, PnL, win rate or trades (all CabalSpy ID users on Enterprise) |

`csid_profile`, `csid_wallet_owner` and `csid_kols` use the CabalSpy API and work on the keyless demo with sandbox identities only (try `csid_sandbox_kol`). The theses and leaderboard tools use the [CabalSpy ID Data API](https://docs.cabalspy.xyz/cabalspy-id): they need your own key, enabled for CabalSpy ID, and a CabalSpy ID instance — create one (free plan available) at [apidashboard.cabalspy.xyz/csid](https://apidashboard.cabalspy.xyz/csid). Theses are global: every key reads the theses of every platform. If your account has several instances, pass `instance` (the client_id) or set an `X-CSID-Instance` header on the connection.

### White-label (your platform's own users)

For platforms that keep their own login and import their users into a CabalSpy ID instance ([white-label](https://docs.cabalspy.xyz/cabalspy-id/white-label)). Users are addressed by your own user id (`external_id`). Read-only: creating, importing and deleting users stays in the Data API.

| Tool | What it returns |
|---|---|
| `csid_platform_user` | One of your users by your own user id: wallets with their trust status, X/Telegram/KOL badge, trading stats per chain, latest trades |
| `csid_platform_leaderboard` | Your platform's users ranked on one chain by PnL, volume, win rate or trades, each with your user id |
| `csid_competitions` | Your trading and callout competitions (`kind`); with an id the rules, every rule change and the current standings |

They need your own key and a CabalSpy ID instance, like the theses tools.

### Callouts

Callouts are an extra of [CabalSpy ID](https://docs.cabalspy.xyz/cabalspy-id), switched on per instance on request ([contact@cabalspy.xyz](mailto:contact@cabalspy.xyz)). A user calls a token; the price and market cap are stamped and tracked every minute for the first 24 hours (then scored on candles), after that every 5 minutes while the token is active, until it spends 24 hours in a row below a $10k market cap. Each callout is scored by `score_x`, its peak multiple. Read-only: making and removing callouts stays in the Data API.

| Tool | What it returns |
|---|---|
| `csid_callouts` | The latest callouts of your platform, or for one token (`chain` + `mint`: who called it and how it did), or for one user (`external_id` or `csid_id`): token, author, call time, market cap at the call, now/peak multiple, `score_x`, tracking phase |
| `csid_callout_leaderboard` | Your best callers for 6h, 1d, 7d or 30d, sorted by average, median, best or summed peak multiple, hit rate or count; filter by chain and `min_callouts` |
| `csid_callout_stats` | One user's track record per period: callouts, average/median/best peak multiple, hit rate, average multiple now |

Without the extra they return `feature_not_enabled` with a hint to ask for it.

### Copy trading

[Copy trading](https://docs.cabalspy.xyz/cabalspy-id/copy-trading) turns every trade of a trader in a user's Trade Feed into a ready-to-execute instruction (token, chain, side, amount in USD or share of the position to sell, price limit). Your platform executes it with the user's own wallet and reports it back as executed, failed or skipped; CabalSpy never holds keys and never trades. An instruction still pending after 120 seconds reads as `expired`. Available on every CabalSpy ID instance (no extra needed); users need the `trade_feed` consent. Read-only: changing copy settings and reporting status stays in the Data API.

| Tool | What it returns |
|---|---|
| `csid_copy_trading` | `view=instructions` (default): the latest copy instructions of your platform or of one user (`external_id` or `csid_id`), filter by `status` (pending, executed, failed, skipped, expired). `view=settings`: one user's copy settings per trader (enabled, mode, amount/percent, cap, sides, slippage, managed by another platform) |

### Onboarding
| Tool | What it does |
|---|---|
| `get_started` | Keyless demo, free key, pricing, coverage and the data caveats |
| `get_api_status` | Health and what the API currently covers |

## Questions it answers

- *"Who are the best performing Solana KOLs today?"*
- *"Was this token launch bundled?"*
- *"What are KOLs buying right now?"*
- *"Who is still holding this token, and who already sold?"*
- *"Which wallets trade similar tokens to this address?"*
- *"Compare these five wallets over 30 days."*
- *"What do verified holders think about $BONK?"*
- *"Who owns wallet HHTNJXn5zDoVtbnRpYVwr7tKmnMs94cMPsu8gK2aLG9X?"*
- *"Is @CabalSpySol a verified trader, and which wallets does he use?"*
- *"Which KOLs are verified on Base?"*
- *"What are verified traders posting about right now?"*

## Try it without a key

Connect to `https://mcp.cabalspy.xyz/mcp` with no key and every CabalSpy tool still works, on the public demo (for CabalSpy ID: `csid_profile`, `csid_wallet_owner` and `csid_kols`, on sandbox identities):

- 20 requests per IP per day (shared with the demo REST API and WebSocket)
- data delayed 15 minutes, at most 5 rows per list
- every result carries a `demo` block, so the model knows the data is not live

When the 20 are used up, tools return `demo_limit_reached`. A [free test key](https://apidashboard.cabalspy.xyz/) gives 1000 real-time requests; set it as shown below and the limits go away.

## Connecting

### claude.ai (web)

The web connector cannot send custom headers — it only speaks OAuth. Put the key in the URL instead:

```
https://mcp.cabalspy.xyz/mcp?api_key=your_key
```

Settings → Connectors → Add custom connector, paste that URL, and leave the OAuth client fields **empty**. Filling them starts an OAuth flow this server does not implement, and you get a 404 on `/authorize`.

### Claude Desktop

Claude Desktop reads a config file, so the header works and is preferred:

```json
{
  "mcpServers": {
    "cabalspy": {
      "type": "http",
      "url": "https://mcp.cabalspy.xyz/mcp",
      "headers": { "X-CabalSpy-Key": "your_key" }
    }
  }
}
```

### Cursor, VS Code and others

```json
{
  "mcpServers": {
    "cabalspy": {
      "type": "http",
      "url": "https://mcp.cabalspy.xyz/mcp",
      "headers": { "X-CabalSpy-Key": "your_key" }
    }
  }
}
```

## Built for depth

CabalSpy does not return samples. A 30-day wallet report covers every token the wallet touched, every
trade, and the full PnL curve — routinely tens of thousands of data points. That depth is why trading
terminals run on this data.

A language model works within a context window, so this server delivers that depth in a shape a model
can actually reason about. Every summary block comes through complete: period stats, win-rate
distribution, holder counts, PnL totals, profiles. Long detail lists are shortened, and the response
states exactly how many entries were left out, so a model never mistakes an excerpt for the whole
picture.

Responses that already fit are returned untouched.

Need every row? That is what the [SDKs](#also-available-as-an-sdk) and the REST API are for. Nothing
is lost here, it is one call away.

## Data notes the model is given

A model that guesses about data semantics will state something confidently wrong. So the tool
descriptions spell out how to read the numbers:

- **Market cap is available on every chain, unrealized PnL is not.** Token tools return market cap
  everywhere; unrealized PnL and entry market cap can be null outside Solana.
- **`realized_pnl` is sales minus purchases.** A wallet that has bought and not yet sold therefore
  shows its open position as negative. `still_holding` tells the two apart.
- **`lookup_wallet` searches every chain.** EVM addresses are identical across chains, so a wallet
  tracked on several returns the first match; pass a chain to the other tools when you need a
  specific one.
- **Bundle detection is Solana-native**, because it reads Jito bundles.
- **Theses can only be written by holders.** Each one carries the author's position (holding or
  sold, invested, PnL); `private` means the author holds the token but keeps trading details private.
- **Demo identities are sandbox fixtures**, marked `sandbox: true`. They are never real people.

## Security

The key is read from the `X-CabalSpy-Key` header where the client can send one, and from an
`api_key` query parameter where it cannot. It is then forwarded to the CabalSpy API as an
`Authorization: Bearer` header, never as a query parameter.

The query parameter path is a deliberate compromise: claude.ai's web connector offers no way to
set a header and expects OAuth, so without it the server is unusable there. The cost is that the
key appears in the reverse proxy's access log. Keep those logs short, and prefer the header in
every client that supports one.

The key is never accepted as a tool argument, so a model can neither see it nor write it into a
transcript. Every tool is annotated `readOnlyHint`; none of them modifies state. The CabalSpy ID
tools send the same key to the CabalSpy ID Data API (`api-id.cabalspy.xyz`); what a key may see
(own instance, global on Enterprise) is decided there, not here.

## Self-hosting

`mcp.cabalspy.xyz` runs the code in this repository. To run your own instance instead:

```bash
docker build -t cabalspy-mcp .
docker run -p 8081:8081 cabalspy-mcp
```

Settings: `CABALSPY_API_BASE` (default `https://api.cabalspy.xyz`), `CSID_API_BASE` (default `https://api-id.cabalspy.xyz`), `MCP_HOST`, `MCP_PORT`. The systemd unit in `cabalspy-mcp.service` shows a hardened setup.

To run it locally over stdio instead of HTTP, for example from Claude Desktop without the hosted server:

```json
{
  "mcpServers": {
    "cabalspy": {
      "command": "python",
      "args": ["/path/to/MCP_server.py", "--stdio"],
      "env": { "CABALSPY_API_KEY": "YOUR_API_KEY" }
    }
  }
}
```

Install the dependencies first with `pip install -r requirements.txt`. Without `CABALSPY_API_KEY` the tools run on the public demo.

## Contributing

```bash
pip install -r requirements.txt
python3 test_server.py
```

The suite starts a mock API and exercises every tool, the auth paths, the client-side guards, the
error translation and the response shaping. It needs no API key and no network.

## FAQ

### What is a KOL wallet?

KOL stands for Key Opinion Leader: a trader or crypto personality whose token calls move markets. CabalSpy tracks their onchain wallets with a public identity attached — name, avatar, Twitter and Telegram handle — so a call can be checked against what the wallet actually did.

### How is smart money different from a KOL?

A KOL is identified by influence, a smart money wallet by track record. KOL trades carry social signal, smart money trades carry statistical signal. Both are wallet types on the same tools, so you can ask for either or merge them.

### What does bundle detection do?

On Solana, KOL wallets often buy through Jito bundles together with side wallets they control, which hides the true size of their position. `detect_bundles` groups those wallets, reports a confidence score and exposes the evidence: matching fees, block index, adjacency to the KOL transaction.

### Does it stream live data?

No, and it should not. MCP is request and response; a model cannot read a feed while it is answering. `get_recent_trades` and `get_activity_metrics` give you the current picture as a snapshot. For a genuine live stream, use the [WebSocket gateway](https://docs.cabalspy.xyz) with one of the SDKs.

### Do I need an API key?

Not to try it: the keyless demo covers every CabalSpy tool and the CabalSpy ID identity tools. For live data, use your own key: a free test key with 1000 requests is at [apidashboard.cabalspy.xyz](https://apidashboard.cabalspy.xyz/). The CabalSpy ID theses and leaderboard tools additionally need a CabalSpy ID instance on that account. Call `get_started` from inside your assistant and it will hand you the links.

## Also available as an SDK

If you are writing code rather than asking questions, the same API is available as [`cabalspy` on npm](https://www.npmjs.com/package/cabalspy), [PyPI](https://pypi.org/project/cabalspy/) and [crates.io](https://crates.io/crates/cabalspy), including the WebSocket streams this server deliberately does not expose.

## Repository

| File | Purpose |
|---|---|
| `MCP_server.py` | the server (deployed as `cabalspy_mcp.py`) |
| `tests/` | offline tests for the CabalSpy ID and sniper tools (`pytest`), no key or network needed |
| `server.json` | MCP registry entry |
| `glama.json` | Glama directory listing |
| `smithery-config-schema.json` | config schema shown to Smithery users |
| `Dockerfile` | self-hosting and directory sandboxes |
| `SECURITY.md` | how to report a vulnerability |
| `cabalspy-mcp.service` | hardened systemd unit |


## License

MIT
