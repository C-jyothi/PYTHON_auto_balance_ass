
from playwright.sync_api import sync_playwright
import csv

# Step 1: Test login credentials
username = "tomsmith"
password = "SuperSecretPassword!"

with sync_playwright() as p:

    # Step 2: Open browser
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    # Step 3: Open login page
    page.goto("https://the-internet.herokuapp.com/login")

    # Step 4: Enter username and password
    page.locator("#username").fill(username)
    page.locator("#password").fill(password)

    # Step 5: Click login
    page.locator("button[type='submit']").click()

    # Step 6: Verify login
    message = page.locator("#flash").inner_text()

    if "You logged into a secure area!" in message:

        print("Login successful!")

        # Step 7: Extract authenticated page information
        heading = page.locator("h2").inner_text()

        print("Page Heading:", heading)

        # Step 8: Save extracted data
        with open("login_report.csv", "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            writer.writerow(["Username", "Page Heading", "Status"])

            writer.writerow([username, heading, "Success"])

        print("Report saved successfully!")

        # Step 9: Logout
        page.locator("a[href='/logout']").click()

        print("Logged out successfully!")

    else:

        print("Login failed!")
        print(message)

    browser.close()
