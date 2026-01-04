"""
Search implementation for fastmcp documentation.
Downloads fastmcp docs, indexes with minsearch, and provides search functionality.
"""
import os
import zipfile
import urllib.request
import minsearch

# Configuration
ZIP_URL = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
ZIP_FILE = "fastmcp-main.zip"
EXTRACT_DIR = "fastmcp-main"

def download_if_not_exists():
    """Download the fastmcp repo zip if it doesn't exist."""
    if not os.path.exists(ZIP_FILE):
        print(f"Downloading {ZIP_URL}...")
        urllib.request.urlretrieve(ZIP_URL, ZIP_FILE)
        print(f"Downloaded to {ZIP_FILE}")
    else:
        print(f"{ZIP_FILE} already exists, skipping download")

def extract_md_files():
    """Extract and read all .md and .mdx files from the zip."""
    documents = []
    
    with zipfile.ZipFile(ZIP_FILE, 'r') as zip_ref:
        for file_info in zip_ref.infolist():
            filename = file_info.filename
            # Only process .md and .mdx files
            if filename.endswith('.md') or filename.endswith('.mdx'):
                # Remove the first part of the path (fastmcp-main/)
                parts = filename.split('/', 1)
                if len(parts) > 1:
                    clean_filename = parts[1]
                else:
                    clean_filename = filename
                
                # Skip empty filenames
                if not clean_filename:
                    continue
                    
                # Read content
                with zip_ref.open(file_info) as f:
                    content = f.read().decode('utf-8', errors='ignore')
                
                documents.append({
                    'filename': clean_filename,
                    'content': content
                })
                print(f"Added: {clean_filename}")
    
    return documents

def build_index(documents):
    """Build a minsearch index from the documents."""
    index = minsearch.Index(
        text_fields=['content', 'filename'],
        keyword_fields=['filename']
    )
    index.fit(documents)
    return index

def search(index, query, num_results=5):
    """Search the index and return top results."""
    results = index.search(query, num_results=num_results)
    return results

def main():
    # Step 1: Download the zip file
    download_if_not_exists()
    
    # Step 2: Extract and read md/mdx files
    documents = extract_md_files()
    print(f"\nTotal documents indexed: {len(documents)}")
    
    # Step 3: Build the search index
    index = build_index(documents)
    
    # Step 4: Test search with "demo" query
    print("\n--- Search Results for 'demo' ---")
    results = search(index, "demo")
    for i, result in enumerate(results, 1):
        print(f"{i}. {result['filename']}")

if __name__ == "__main__":
    main()
