
from playwright.sync_api import sync_playwright, TimeoutError

with sync_playwright() as p:

    # Step 1: Launch Chromium browser
    browser = p.chromium.launch(headless=False)

    # Step 2: Open a new browser page
    page = browser.new_page()

    # Step 3: Open Cricbuzz
    print("Opening Cricbuzz...")
    page.goto(
        "https://www.cricbuzz.com/",
        wait_until="domcontentloaded"
    )

    # Step 4: Identify the live score elements
    selector = 'a[href^="/live-cricket-scores/"] span[class~="w-1/2"]'

    try:
        # Wait for score elements to appear
        page.wait_for_selector(selector, timeout=30000)

        # Extract all matching scores
        scores = page.locator(selector).all_inner_texts()

        print("\n===== CRICBUZZ LIVE SCORES =====")

        if scores:
            for score in scores:
                print(score.strip())
        else:
            print("No live scores available.")

    except TimeoutError:
        print("No live score elements found within 30 seconds.")
        print("There may be no live match or the page may be slow.")

    # Step 5: Capture screenshot
    page.screenshot(path="score.png", full_page=True)

    print("\nScreenshot saved successfully as score.png")

    # Step 6: Keep browser open
    input("\nPress Enter to close the browser...")

    # Step 7: Close browser
    browser.close()

    print("Browser closed successfully.")

