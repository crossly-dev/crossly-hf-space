---
title: Crossly MCP
emoji: 🛍️
colorFrom: gray
colorTo: green
sdk: static
app_file: index.html
pinned: false
license: mit
short_description: Crossly MCP server for AI agents
tags:
  - mcp-server
  - ecommerce
  - reselling
  - crosslisting
---

<p align="center">
  <a href="https://crossly.net"><img src="https://crossly.net/logo.png" alt="Crossly" height="64"></a>
</p>

<h1 align="center">Crossly MCP server</h1>

<p align="center">Connect an AI agent to a Crossly reselling store: inventory, listings, orders and offers.</p>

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

This Space is a static page ([`index.html`](index.html)) that explains how to connect an AI agent to
[Crossly](https://crossly.net), the crosslisting platform for resellers.

The MCP server itself is hosted by Crossly at **https://crossly.net/mcp** (Streamable HTTP, sign in with Crossly via
OAuth, or send a personal access token). You can also run it locally with `npx -y @crossly/mcp` and `CROSSLY_PAT`.
See the [MCP guide](https://crossly.net/docs/mcp-agent) and [crossly-dev/crossly-mcp](https://github.com/crossly-dev/crossly-mcp).

## Gradio example

[`examples/gradio`](examples/gradio) keeps a small read-only Gradio app that exposes seven Crossly tools over MCP.
It is an example to run locally, not part of the Space.

## Links

- Source: https://github.com/crossly-dev/crossly-hf-space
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
