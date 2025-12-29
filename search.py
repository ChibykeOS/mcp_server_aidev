import os
import requests
import zipfile
import io
import re
from minsearch import Index

def download_and_index():
    zip_url = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
    zip_path = "fastmcp_main.zip"
    
    if not os.path.exists(zip_path):
        print("Downloading ZIP...")
        response = requests.get(zip_url)
        response.raise_for_status()
        with open(zip_path, "wb") as f:
            f.write(response.content)
    
    documents = []
    with zipfile.ZipFile(zip_path, 'r') as zf:
        for file_info in zf.infolist():
            if file_info.filename.endswith(('.md', '.mdx')):
                # Remove the first part of the path
                # e.g., "fastmcp-main/docs/getting-started/welcome.mdx" -> "docs/getting-started/welcome.mdx"
                parts = file_info.filename.split('/')
                if len(parts) > 1:
                    filename = '/'.join(parts[1:])
                else:
                    filename = file_info.filename
                
                with zf.open(file_info) as f:
                    content = f.read().decode('utf-8')
                
                documents.append({
                    "filename": filename,
                    "content": content
                })
    
    # Initialize and fit minsearch
    # Following https://github.com/alexeygrigorev/minsearch
    index = Index(
        text_fields=["content"],
        keyword_fields=["filename"]
    )
    index.fit(documents)
    return index

if __name__ == "__main__":
    index = download_and_index()
    results = index.search(
        query="demo",
        num_results=5
    )
    
    if results:
        print(f"First result filename: {results[0]['filename']}")
    else:
        print("No results found.")
