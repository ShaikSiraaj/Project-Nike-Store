import os
import subprocess
import time
from playwright.sync_api import sync_playwright

def run_server():
    # Kill any process on port 8000
    try:
        subprocess.run("fuser -k 8000/tcp", shell=True, check=False)
    except:
        pass

    # Start server in Project-N directory
    server_process = subprocess.Popen(
        ["python3", "-m", "http.server", "8000"],
        cwd="Project-N"
    )
    time.sleep(2) # Give it a moment to start
    return server_process

def verify_project_n():
    server = run_server()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. Verify Main Page
        print("Verifying Main Page...")
        page.goto("http://localhost:8000/Main.html")
        page.wait_for_selector("text=Set The Trend")

        # 2. Verify Navigation to Shoes
        print("Navigating to Shoes...")
        page.click("#shoes-link")
        page.wait_for_selector("text=Shoe Store")

        # 3. Verify Product Logic in Shoes
        print("Verifying Shoes logic...")
        # Select second color
        page.locator(".color").nth(1).click()
        # Select 43 size
        page.locator(".size:has-text('43')").click()
        # Open payment modal
        page.click(".productButton")
        # Check order field
        order_val = page.locator("textarea[name='order']").input_value()
        if "43" in order_val or "42" in order_val:
            print(f"Size captured in order: {order_val}")
        else:
            print(f"ERROR: Order field does not contain expected size. Got: {order_val}")

        # 4. Verify Bag Page
        print("Navigating to Bag Page...")
        page.goto("http://localhost:8000/bag.html")
        page.wait_for_selector("text=Bag Store")

        # 5. Verify About Page
        print("Verifying About Page...")
        page.goto("http://localhost:8000/About.html")
        page.wait_for_selector(".copyright")
        copyright_text = page.locator(".copyright").inner_text()
        if "2025" in copyright_text:
            print("Copyright year is correct!")
        else:
            print(f"ERROR: Copyright year is incorrect. Got: {copyright_text}")

        browser.close()

    server.terminate()

if __name__ == "__main__":
    verify_project_n()
