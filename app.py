"""Crossly MCP Space.

A thin Gradio front end over the Crossly REST API (https://crossly.net/api/v1). Every function below is also an MCP
tool: Gradio serves them at /gradio_api/mcp/ because the app launches with mcp_server=True.

The Space holds no credentials. Each caller sends their own Crossly personal access token, either in the token box
(web UI) or as the `X-Crossly-Token` header (MCP clients).
"""

from __future__ import annotations

import json
import os

import gradio as gr
import requests

API = os.environ.get("CROSSLY_API_BASE", "https://crossly.net/api").rstrip("/")
TIMEOUT = 30


def _token(token: str | None, request: gr.Request | None) -> str:
    if token and token.strip():
        return token.strip()
    if request is not None:
        header = request.headers.get("x-crossly-token") or ""
        if header.strip():
            return header.strip()
        auth = request.headers.get("authorization") or ""
        if auth.lower().startswith("bearer crossly_pat_"):
            return auth[7:].strip()
    raise gr.Error(
        "No Crossly token. Paste a personal access token (crossly_pat_live_...) or send it as the X-Crossly-Token "
        "header. Create one at https://crossly.net/settings/api/tokens/new"
    )


def _call(method: str, path: str, token: str, params: dict | None = None, body: dict | None = None) -> str:
    clean = {k: v for k, v in (params or {}).items() if v not in (None, "", 0)}
    res = requests.request(
        method,
        f"{API}{path}",
        params=clean,
        json=body,
        headers={"Authorization": f"Bearer {token}", "User-Agent": "crossly-hf-space/1.0", "Accept": "application/json"},
        timeout=TIMEOUT,
    )
    try:
        data = res.json()
    except ValueError:
        data = {"status": res.status_code, "body": res.text[:2000]}
    if res.status_code >= 400:
        return json.dumps({"error": True, "status": res.status_code, "detail": data}, indent=2)
    return json.dumps(data, indent=2)


def get_store(token: str = "", request: gr.Request = None) -> str:
    """Show the Crossly account and store the token belongs to (name, plan, environment).

    Args:
        token: Crossly personal access token. Leave empty when sending the X-Crossly-Token header.
    """
    return _call("GET", "/v1/me", _token(token, request))


def find_inventory(query: str = "", limit: int = 20, token: str = "", request: gr.Request = None) -> str:
    """Search inventory items by title, SKU or brand, with quantities and where each item is listed.

    Args:
        query: Text to search for (title, SKU, brand). Empty lists the newest items.
        limit: How many items to return (1-100).
        token: Crossly personal access token. Leave empty when sending the X-Crossly-Token header.
    """
    return _call("GET", "/v1/inventory", _token(token, request), {"search": query, "limit": max(1, min(int(limit), 100))})


def list_listings(status: str = "", platform: str = "", limit: int = 20, token: str = "", request: gr.Request = None) -> str:
    """List listings across marketplaces, optionally filtered by status and marketplace.

    Args:
        status: Listing status filter, for example active, sold, draft or ended. Empty for all.
        platform: Marketplace filter, for example ebay, poshmark, mercari, depop or etsy. Empty for all.
        limit: How many listings to return (1-100).
        token: Crossly personal access token. Leave empty when sending the X-Crossly-Token header.
    """
    return _call(
        "GET",
        "/v1/listings",
        _token(token, request),
        {"status": status, "platform": platform, "limit": max(1, min(int(limit), 100))},
    )


def list_orders(status: str = "", limit: int = 20, token: str = "", request: gr.Request = None) -> str:
    """List recent orders with prices, fees, buyer and shipping status.

    Args:
        status: Order status filter, for example awaiting_shipment or shipped. Empty for all.
        limit: How many orders to return (1-100).
        token: Crossly personal access token. Leave empty when sending the X-Crossly-Token header.
    """
    return _call("GET", "/v1/orders", _token(token, request), {"status": status, "limit": max(1, min(int(limit), 100))})


def sales_summary(days: int = 30, token: str = "", request: gr.Request = None) -> str:
    """Sales, units, revenue, fees and net profit for the last N days, overall and by marketplace.

    Args:
        days: Number of days to cover (1-365).
        token: Crossly personal access token. Leave empty when sending the X-Crossly-Token header.
    """
    tok = _token(token, request)
    params = {"days": max(1, min(int(days), 365))}
    summary = json.loads(_call("GET", "/v1/analytics/summary", tok, params))
    by_platform = json.loads(_call("GET", "/v1/analytics/by-platform", tok, params))
    return json.dumps({"summary": summary, "by_platform": by_platform}, indent=2)


def list_offers(limit: int = 20, token: str = "", request: gr.Request = None) -> str:
    """List open buyer offers waiting on a reply. Read-only: this Space never answers offers.

    Args:
        limit: How many offers to return (1-100).
        token: Crossly personal access token. Leave empty when sending the X-Crossly-Token header.
    """
    return _call("GET", "/v1/offers", _token(token, request), {"limit": max(1, min(int(limit), 100))})


def marketplace_health(token: str = "", request: gr.Request = None) -> str:
    """Which marketplace connections are healthy and which need the seller to sign in again.

    Args:
        token: Crossly personal access token. Leave empty when sending the X-Crossly-Token header.
    """
    return _call("GET", "/v1/connections/health", _token(token, request))


TOOLS = [get_store, find_inventory, list_listings, list_orders, sales_summary, list_offers, marketplace_health]

with gr.Blocks(title="Crossly MCP") as demo:
    gr.Markdown(
        "# Crossly MCP\n"
        "Read a [Crossly](https://crossly.net) reselling store: inventory, listings on eBay, Poshmark, Mercari, Depop "
        "and Etsy, orders, sales and offers. Every tool here is read-only and also served as an MCP tool at "
        "`/gradio_api/mcp/`. For the full API (crossposting, repricing, delisting, answering offers) use Crossly's "
        "hosted MCP server at `https://crossly.net/mcp`."
    )
    token_box = gr.Textbox(label="Crossly personal access token", type="password", placeholder="crossly_pat_live_...")
    for fn in TOOLS:
        with gr.Tab(fn.__name__):
            inputs = []
            if fn in (find_inventory,):
                inputs = [gr.Textbox(label="query"), gr.Number(label="limit", value=20, precision=0)]
            elif fn is list_listings:
                inputs = [
                    gr.Textbox(label="status"),
                    gr.Textbox(label="platform"),
                    gr.Number(label="limit", value=20, precision=0),
                ]
            elif fn is list_orders:
                inputs = [gr.Textbox(label="status"), gr.Number(label="limit", value=20, precision=0)]
            elif fn is sales_summary:
                inputs = [gr.Number(label="days", value=30, precision=0)]
            elif fn is list_offers:
                inputs = [gr.Number(label="limit", value=20, precision=0)]
            out = gr.Code(language="json", label="Result")
            gr.Button("Run").click(fn, inputs=inputs + [token_box], outputs=out, api_name=fn.__name__)

if __name__ == "__main__":
    demo.launch(mcp_server=True)
