from playwright.sync_api import sync_playwright
import time

# Target the actual support and FAQ pages
urls = [
    "https://www.support.lockly.com/faq/",
    "https://lockly.com/pages/limited-warranty",
    "https://lockly.com/policies/refund-policy",
    "https://lockly.com/pages/installation"
]

print("🚀 Starting targeted FAQ scraping...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    clean_data = []
    
    for url in urls:
        try:
            print(f"Scraping: {url}")
            page.goto(url)
            time.sleep(3) # Wait for dynamic content to load
            
            # Extract all text, but we will clean it aggressively
            text = page.inner_text("body")
            
            # Split into lines and clean
            lines = text.split('\n')
            for line in lines:
                line = line.strip()
                # Keep only lines that look like actual sentences or questions
                # Must be longer than 30 chars, not just a menu item
                if len(line) > 30 and not line.startswith(('http', '©', 'All rights', 'Privacy', 'Terms')):
                    clean_data.append(line)
                    
        except Exception as e:
            print(f"Failed {url}: {e}")
            
    browser.close()

# Remove duplicates while preserving order
seen = set()
unique_data = []
for item in clean_data:
    if item not in seen:
        seen.add(item)
        unique_data.append(item)

# Save to a new, highly curated file
with open("curated_knowledge_base.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(unique_data))

print(f"✅ Done! Saved {len(unique_data)} clean lines to curated_knowledge_base.txt")
