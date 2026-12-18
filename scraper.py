from playwright.sync_api import sync_playwright
import time

# The 19 target URLs from Lockly's website
urls = [
    "https://lockly.com/",
    "https://lockly.com/pages/about-lockly",
    "https://www.support.lockly.com/faq/",
    "https://lockly.com/pages/lockly-home-app",
    "https://lockly.com/blogs/lockly-news",
    "https://lockly.com/blogs/all",
    "https://www.locklypro.com/",
    "https://lockly.com/pages/airbnb-vrbo",
    "https://lockly.com/pages/stores",
    "https://lockly.referralcandy.com/",
    "https://lockly.com/pages/heroes-discount",
    "https://lockly.com/policies/shipping-policy",
    "https://lockly.com/pages/limited-warranty",
    "https://lockly.com/policies/refund-policy",
    "https://lockly.com/pages/installation",
    "https://www.support.lockly.com/contact-us/",
    "https://lockly.com/policies/privacy-policy",
    "https://lockly.com/policies/terms-of-service",
    "https://lockly.com/pages/our-patents"
]

print("🚀 Starting automated scraping... Please wait.")

with sync_playwright() as p:
    # Launch a hidden browser
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    # Open the text file to save the data
    with open("knowledge_base.txt", "w", encoding="utf-8") as f:
        for url in urls:
            try:
                page.goto(url)
                time.sleep(2) # Wait 2 seconds for the page to load fully
                
                # Extract all visible text from the page
                text = page.inner_text("body")
                
                # Write it to our file with a clear header
                f.write(f"--- SOURCE: {url} ---\n")
                f.write(text + "\n\n")
                print(f"✅ Scraped: {url}")
                
            except Exception as e:
                print(f"❌ Failed to scrape {url}: {e}")
                
    browser.close()

print("🎉 Finished! All data saved to knowledge_base.txt")
