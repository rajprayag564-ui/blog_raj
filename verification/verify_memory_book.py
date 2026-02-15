from playwright.sync_api import sync_playwright
import os
import time

def verify_memory_book():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Determine absolute path
        cwd = os.getcwd()
        file_path = f"file://{cwd}/memory-book.html"
        print(f"Navigating to: {file_path}")

        page.goto(file_path)

        # 1. Check Initial State (Cover)
        print("Checking Cover...")
        page.wait_for_selector("h1")
        title = page.locator("h1").inner_text()
        print(f"Title found: {title}")
        assert "My Memory Book" in title

        page.screenshot(path="verification/01_cover.png")
        print("Screenshot 01_cover.png taken.")

        # 2. Open the book
        print("Opening book...")
        page.locator("button", has_text="Open").click()

        # Wait for transition (1s in CSS)
        time.sleep(1.5)

        # Should now see Page 1 content (Leaf 1 Front)
        # Verify content of first memory
        page.screenshot(path="verification/02_page1.png")
        print("Screenshot 02_page1.png taken.")

        # 3. Turn Page (Click Leaf 1)
        print("Turning to Page 2...")
        # We need to click the visible page. Leaf 1 is on top of right stack.
        # ID is leaf-1
        page.locator("#leaf-1").click()
        time.sleep(1.5)

        page.screenshot(path="verification/03_page3.png") # Leaf 1 flipped, revealing Leaf 2 Front (Page 3)
        print("Screenshot 03_page3.png taken.")

        # 4. Turn Page (Click Leaf 2)
        print("Turning to Page 3...")
        page.locator("#leaf-2").click()
        time.sleep(1.5)

        page.screenshot(path="verification/04_page5.png") # Leaf 2 flipped, revealing Leaf 3 Front (Page 5)
        print("Screenshot 04_page5.png taken.")

        # 5. Turn Page (Click Leaf 3)
        print("Turning to Back Cover...")
        page.locator("#leaf-3").click()
        time.sleep(1.5)

        page.screenshot(path="verification/05_back_cover.png") # Leaf 3 flipped, revealing Back Cover
        print("Screenshot 05_back_cover.png taken.")

        # 6. Close Book
        print("Closing book...")
        page.locator("button", has_text="Close Book").click()
        time.sleep(2.0) # wait for cascading close

        page.screenshot(path="verification/06_closed.png")
        print("Screenshot 06_closed.png taken.")

        browser.close()

if __name__ == "__main__":
    verify_memory_book()
