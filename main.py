import os
import zipfile
import urllib.request
import requests
import minsearch
from fastmcp import FastMCP

mcp = FastMCP("Demo 🚀")

# Global index (lazy loaded)
_search_index = None
ZIP_URL = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
ZIP_FILE = "fastmcp-main.zip"

def _get_search_index():
    """Get or build the search index."""
    global _search_index
    if _search_index is not None:
        return _search_index
    
    # Download if not exists
    if not os.path.exists(ZIP_FILE):
        urllib.request.urlretrieve(ZIP_URL, ZIP_FILE)
    
    # Extract and read md/mdx files
    documents = []
    with zipfile.ZipFile(ZIP_FILE, 'r') as zip_ref:
        for file_info in zip_ref.infolist():
            filename = file_info.filename
            if filename.endswith('.md') or filename.endswith('.mdx'):
                parts = filename.split('/', 1)
                clean_filename = parts[1] if len(parts) > 1 else filename
                if not clean_filename:
                    continue
                with zip_ref.open(file_info) as f:
                    content = f.read().decode('utf-8', errors='ignore')
                documents.append({'filename': clean_filename, 'content': content})
    
    # Build index
    _search_index = minsearch.Index(
        text_fields=['content', 'filename'],
        keyword_fields=['filename']
    )
    _search_index.fit(documents)
    return _search_index

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool
def scrape_web(url: str) -> str:
    """
    Scrape the content of a web page and return it in markdown format.
    Uses Jina Reader to convert web pages to clean markdown.
    
    Args:
        url: The URL of the web page to scrape
        
    Returns:
        The content of the web page in markdown format
    """
    jina_url = f"https://r.jina.ai/{url}"
    response = requests.get(jina_url)
    response.raise_for_status()
    return response.text

@mcp.tool
def search_docs(query: str, num_results: int = 5) -> list[dict]:
    """
    Search the FastMCP documentation for relevant content.
    
    Args:
        query: The search query string
        num_results: Number of results to return (default 5)
        
    Returns:
        List of matching documents with filename and content
    """
    index = _get_search_index()
    results = index.search(query, num_results=num_results)
    return [{'filename': r['filename'], 'content': r['content'][:500] + '...'} for r in results]

if __name__ == "__main__":
    mcp.run()