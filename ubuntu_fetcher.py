import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get multiple URLs from user
    urls = input("Please enter image URL(s), separated by commas: ").split(",")
    urls = [u.strip() for u in urls if u.strip()]
    
    # Create directory for fetched images
    os.makedirs("Fetched_Images", exist_ok=True)
    
    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Handle bad HTTP codes
            
            # Check content type is an image
            if "image" not in response.headers.get("Content-Type", ""):
                print(f"✗ Skipped (not an image): {url}")
                continue
            
            # Extract filename from URL or create one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
            filepath = os.path.join("Fetched_Images", filename)
            
            # Prevent duplicate downloads
            if os.path.exists(filepath):
                print(f"⚠ Skipped duplicate: {filename}")
                continue
            
            # Optional: Check file size (skip if too large > 5MB)
            content_length = response.headers.get("Content-Length")
            if content_length and int(content_length) > 5_000_000:
                print(f"✗ Skipped (too large): {filename}")
                continue
            
            # Save image in binary mode
            with open(filepath, "wb") as f:
                f.write(response.content)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
        
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ An error occurred: {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
