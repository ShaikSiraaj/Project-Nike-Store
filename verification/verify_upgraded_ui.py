from playwright.sync_api import sync_playwright

def run_cuj(page):
    # 1. Main Page
    page.goto("http://localhost:8000/Main.html")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/upgraded_main.png")

    # 2. Shoes Page
    page.goto("http://localhost:8000/shoes.html")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/upgraded_shoes.png")

    # 3. Bag Page
    page.goto("http://localhost:8000/bag.html")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/upgraded_bag.png")

    # 4. About Page
    page.goto("http://localhost:8000/About.html")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/upgraded_about.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(record_video_dir="verification/videos")
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
