# Gradio demo (run locally)

A small Gradio app that exposes seven read-only Crossly tools over MCP by calling the Crossly API with your own
personal access token. It is an example only; the Hugging Face Space itself is a static page.

```bash
pip install -r requirements.txt
python app.py   # UI at http://127.0.0.1:7860, MCP at http://127.0.0.1:7860/gradio_api/mcp/
```

Point an MCP client at `http://127.0.0.1:7860/gradio_api/mcp/` and send your token in the `X-Crossly-Token` header
([create a token](https://crossly.net/guides/personal-access-tokens)).

For the full Crossly toolset use the hosted server at `https://crossly.net/mcp`.
