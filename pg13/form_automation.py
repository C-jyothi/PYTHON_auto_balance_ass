
from playwright.sync_api import sync_playwright
from datetime import datetime
import csv
import os

# Sample document path
file_path = os.path.abspath("sample.txt")

try:

    with sync_playwright() as p:

        # Step 1: Open browser
        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        # Step 2: Open practice form
        page.goto("https://formy-project.herokuapp.com")

        # Step 3: Enter personal details
        page.locator("#firstName").fill("Anu")
        page.locator("#lastName").fill("Kumar")
        page.locator("#userEmail").fill("anu@example.com")

        # Step 4: Select gender
        page.locator("label[for='gender-radio-2']").click()

        # Step 5: Enter mobile number
        page.locator("#userNumber").fill("9876543210")

        # Step 6: Select date of birth
        page.locator("#dateOfBirthInput").click()

        page.locator(".react-datepicker__month-select").select_option("4")
        page.locator(".react-datepicker__year-select").select_option("2000")
        page.locator(".react-datepicker__day--015:not(.react-datepicker__day--outside-month)").click()

        # Step 7: Enter subjects
        page.locator("#subjectsInput").fill("English")
        page.locator("#subjectsInput").press("Enter")

        # Step 8: Select hobbies
        page.locator("label[for='hobbies-checkbox-2']").click()

        # Step 9: Upload document
        page.locator("#uploadPicture").set_input_files(file_path)

        # Step 10: Enter address
        page.locator("#currentAddress").fill("Kochi, Kerala")

        # Step 11: Select state
        page.locator("#state").click()
        page.get_by_text("NCR", exact=True).click()

        # Step 12: Select city
        page.locator("#city").click()
        page.get_by_text("Delhi", exact=True).click()

        # Step 13: Submit form
        page.locator("#submit").click()

        # Step 14: Verify submission
        page.wait_for_selector(".modal-content")

        message = page.locator(".modal-title").inner_text()

        print("Submission Result:", message)

        # Step 15: Take screenshot
        page.screenshot(path="submission.png", full_page=True)

        # Step 16: Save submission result
        with open("submission_report.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Record ID",
                "Status",
                "DateTime"
            ])

            writer.writerow([
                1,
                "Successful",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ])

        print("Screenshot saved successfully!")
        print("Submission report saved successfully!")

        browser.close()

except Exception as e:

    print("Error occurred:", e)
