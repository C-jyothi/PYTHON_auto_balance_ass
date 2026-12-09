
from playwright.sync_api import sync_playwright
import csv

# Step 1: Ask user for job title
search_job = input("Enter job title to search: ").lower()

jobs = []

with sync_playwright() as p:

    # Step 2: Open browser
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    # Step 3: Open practice website
    page.goto("https://the-internet.herokuapp.com/tables")

    # Step 4: Extract table rows
    rows = page.locator("#table1 tbody tr").all()

    for row in rows:

        columns = row.locator("td").all_text_contents()

        job = {
            "Job Title": columns[0],
            "Company": columns[1],
            "Location": columns[2],
            "Email": columns[3]
        }

        # Step 5: Apply search filter
        if search_job in job["Job Title"].lower():
            jobs.append(job)

    browser.close()

# Step 6: Remove duplicates
unique_jobs = []

seen = set()

for job in jobs:

    identifier = job["Job Title"] + job["Company"]

    if identifier not in seen:
        unique_jobs.append(job)
        seen.add(identifier)

# Step 7: Save CSV
if unique_jobs:

    with open("job_listings.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=unique_jobs[0].keys())

        writer.writeheader()
        writer.writerows(unique_jobs)

    print("\nJobs collected:", len(unique_jobs))
    print("Job listings saved successfully!")

else:
    print("No matching records found!")
