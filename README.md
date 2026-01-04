# AI Dev Tools Zoomcamp MCP Server

This is a Model Context Protocol (MCP) server created for the AI Dev Tools Zoomcamp. It facilitates interactions between LLMs and various external tools.

## Features

- **Web Scraping**: Scrape and convert web pages to markdown using Jina Reader.
- **Documentation Search**: Search the FastMCP documentation for relevant information.
- **Math**: Perform simple addition calculations.

## Installation

This project uses `uv` for dependency management.

1.  **Install `uv`**:
    ```bash
    pip install uv
    ```

2.  **Sync dependencies**:
    ```bash
    uv sync
    ```

## Usage

### Running the Server

To run the MCP server:

```bash
uv run main.py
```

### MCP Configuration

Add the following to your MCP configuration file (e.g. `.agent/mcp.json`):

```json
{
  "mcpServers": {
    "demo": {
      "command": "uv",
      "args": [
        "--directory",
        ".",
        "run",
        "python",
        "main.py"
      ]
    }
  }
}
```

### Example Script

You can run the example script to count occurrences of "data" on DataTalks.club:

```bash
uv run count_data.py
```
