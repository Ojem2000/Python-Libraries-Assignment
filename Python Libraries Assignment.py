import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url: str, default_name="downloaded_image.jpg") -> str:
    """Extract filename from URL, or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else default_name

def is_duplicate(filepath: str, content: bytes) -> bool:
    """Check if a file with identical content already exists."""
    if not os.path.exists(filepath):
        return False
    
    with open(filepath, "rb") as f:
        existing_content = f.read()
    return hashlib.md5(existing_content).hexdigest() == hashlib.md5(content).hexdigest()

def fetch_image(url: str):
    """Fetch and save an image from the given URL with Ubuntu spirit."""
    try:
        os.makedirs("Fetched_Images", exist_ok=True)  # Community: organize storage
        
        # Request with respectful headers
        headers = {"User-Agent": "UbuntuImageFetcher/1.0 (Respectful Client)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Ensure it’s actually an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ The URL does not point to an image: {content_type}")
            return
        
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Avoid duplicates
        if is_duplicate(filepath, response.content):
            print(f"✓ Duplicate detected, not saved again: {filename}")
            return
        
        # Save file
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    urls = input("Please enter one or more image URLs (separate by space): ").split()
    
    if not urls:
        print("✗ No URLs provided. Exiting gracefully.")
        return
    
    for url in urls:
        fetch_image(url)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
