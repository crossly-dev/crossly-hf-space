---
title: Crossly MCP
emoji: 🛍️
colorFrom: indigo
colorTo: pink
sdk: gradio
sdk_version: 6.32.0
app_file: app.py
pinned: false
license: mit
short_description: Read a Crossly reselling store over MCP
tags:
  - mcp-server
  - ecommerce
  - reselling
  - crosslisting
---

<p align="center">
  <a href="https://crossly.net"><img src="https://crossly.net/logo.png" alt="Crossly" height="64"></a>
</p>

<h1 align="center">Crossly MCP Space</h1>

<p align="center">A Gradio app and read-only MCP server for a Crossly reselling store: inventory, listings, orders, sales, offers and marketplace health.</p>

<p align="center">
  <a href="https://crossly.net"><img src="https://raw.githubusercontent.com/crossly-dev/.github/main/badges/mcp-server.svg" alt="mcp server" height="28"></a><br>
  <a href="https://github.com/crossly-dev/crossly-hf-space/actions/workflows/check.yml"><img src="https://github.com/crossly-dev/crossly-hf-space/actions/workflows/check.yml/badge.svg" alt="check" height="20"></a> <a href="https://github.com/crossly-dev/crossly-hf-space/blob/main/LICENSE"><img src="https://img.shields.io/github/license/crossly-dev/crossly-hf-space" alt="License" height="20"></a>
</p>

<p align="center">
  <a href="https://crossly.net/docs">Docs</a> ·
  <a href="https://crossly.net/docs/mcp-agent">Guide</a> ·
  <a href="https://crossly.net/register">Free account</a> ·
  <a href="https://github.com/crossly-dev">All Crossly repos</a>
</p>

A Gradio app and MCP server for [Crossly](https://crossly.net), the crosslisting platform for resellers. It reads a
Crossly store: inventory, listings on eBay, Poshmark, Mercari, Depop, Etsy and other marketplaces, orders, sales and
open offers, plus marketplace connection health. All tools are read-only.

**The hosted Space is not published yet.** `https://crossly-crossly-mcp.hf.space/` does not exist today (it returns
404), so run the app locally as shown below. This page will link the live Space once it is published.

The app stores no credentials. Each caller brings their own Crossly personal access token
([create one](https://crossly.net/settings/api/tokens/new); a free account is enough).

## Quick start

Run it locally, with your own [Crossly personal access token](https://crossly.net/settings/api/tokens/new) (a free account is enough):

```bash
pip install -r requirements.txt
python app.py   # UI at http://127.0.0.1:7860, MCP at /gradio_api/mcp/
```

To connect an MCP client, see [Use it as an MCP server](#use-it-as-an-mcp-server).

## Tools

| Tool | What it does |
| --- | --- |
| `get_store` | The account and store the token belongs to |
| `find_inventory` | Search inventory by title, SKU or brand |
| `list_listings` | Listings filtered by status and marketplace |
| `list_orders` | Recent orders with fees, buyer and shipping status |
| `sales_summary` | Sales, revenue, fees and net profit for the last N days, overall and by marketplace |
| `list_offers` | Open buyer offers (read-only) |
| `marketplace_health` | Which marketplace connections need a fresh sign-in |

## Use it as an MCP server

Start the app locally (see [Quick start](#quick-start)); the MCP endpoint is then
`http://127.0.0.1:7860/gradio_api/mcp/`. Send your token as a header:

```json
{
  "mcpServers": {
    "crossly-hf": {
      "url": "http://127.0.0.1:7860/gradio_api/mcp/",
      "headers": { "X-Crossly-Token": "crossly_pat_live_..." }
    }
  }
}
```

Once the Space is published, the same endpoint will be served from its `hf.space` address. For the full Crossly API (crossposting, repricing, delisting, answering offers, shipping) use Crossly's hosted MCP
server instead: `https://crossly.net/mcp` with OAuth sign-in. See https://crossly.net/docs/mcp-agent.

## Links

- Source: https://github.com/crossly-dev/crossly-hf-space
- Crossly MCP server: https://github.com/crossly-dev/crossly-mcp
- Support: support@crossly.net · Privacy: https://crossly.net/legal/privacy · Terms: https://crossly.net/legal/terms

MIT licensed.

---

<p align="center">
  <a href="https://crossly.net"><img src="https://raw.githubusercontent.com/crossly-dev/.github/main/badges/crossly.svg" alt="Crossly"></a>
</p>
<p align="center">
  <b>Crossly</b>: list once, sell everywhere.<br>
  <a href="https://crossly.net">Website</a> · <a href="https://crossly.net/docs">API docs</a> · <a href="https://github.com/crossly-dev/crossly-sdk">SDK</a> · <a href="https://github.com/crossly-dev/crossly-cli">CLI</a> · <a href="https://github.com/crossly-dev/crossly-mcp">MCP</a> · <a href="https://github.com/crossly-dev">All repos</a>
</p>
