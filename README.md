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

# Crossly MCP Space

A Gradio app and MCP server for [Crossly](https://crossly.net), the crosslisting platform for resellers. It reads a
Crossly store: inventory, listings on eBay, Poshmark, Mercari, Depop, Etsy and other marketplaces, orders, sales and
open offers, plus marketplace connection health. All tools are read-only.

The Space stores no credentials. Each caller brings their own Crossly personal access token
([create one](https://crossly.net/settings/api/tokens/new); a free account is enough).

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

The MCP endpoint is `https://crossly-crossly-mcp.hf.space/gradio_api/mcp/`. Send your token as a header:

```json
{
  "mcpServers": {
    "crossly-hf": {
      "url": "https://crossly-crossly-mcp.hf.space/gradio_api/mcp/",
      "headers": { "X-Crossly-Token": "crossly_pat_live_..." }
    }
  }
}
```

For the full Crossly API (crossposting, repricing, delisting, answering offers, shipping) use Crossly's hosted MCP
server instead: `https://crossly.net/mcp` with OAuth sign-in. See https://crossly.net/docs/mcp-agent.

## Run locally

```bash
pip install -r requirements.txt
python app.py   # UI at http://127.0.0.1:7860, MCP at /gradio_api/mcp/
```

## Links

- Source: https://github.com/crossly-dev/crossly-hf-space
- Crossly MCP server: https://github.com/crossly-dev/crossly-mcp
- Support: support@crossly.net · Privacy: https://crossly.net/legal/privacy · Terms: https://crossly.net/legal/terms

MIT licensed.
