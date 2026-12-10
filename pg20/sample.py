
import requests
from bs4 import BeautifulSoup
import hashlib
import json
from datetime import datetime
import os

# Step 1: Enter website URLs
urls = input(
    "Enter website URLs separated by commas: "
).split(",")

# Step 2: Store previous content
file_name = "website_history.json"

if os.path.exists(file_name):

    with open(file_name, "r", encoding="utf-8") as file:
        old_data = json.load(file)

else:
    old_data = {}


# Step 3: Create new data storage
new_data = {}

# Step 4: Visit each website
for url in urls:

    url = url.strip()

    try:

        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=15
        )

        response.raise_for_status()

        # Step 5: Extract webpage content
        soup = BeautifulSoup(response.text, "html.parser")

        heading = soup.find("h1")

        if heading:
            content = heading.text.strip()
        else:
            content = soup.title.text.strip() if soup.title else ""

        # Step 6: Create content fingerprint
        fingerprint = hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

        # Step 7: Compare old and new content
        if url not in old_data:

            print("\nNew website added:", url)

            status = "First Record"

            old_content = "No previous content"

            change_time = ""

        elif old_data[url]["hash"] != fingerprint:

            print("\nCHANGE DETECTED:", url)

            status = "Changed"

            old_content = old_data[url]["content"]

            change_time = str(datetime.now())

            print("Old Content:", old_content)
            print("New Content:", content)

        else:

            print("\nNo changes detected:", url)

            status = "Unchanged"

            old_content = content

            change_time = ""

        # Step 8: Store new content
        new_data[url] = {
            "content": content,
            "hash": fingerprint
        }

        # Step 9: Generate change report
        with open("change_report.txt", "a", encoding="utf-8") as report:

            report.write(
                f"\nURL: {url}\n"
                f"Status: {status}\n"
                f"Old Content: {old_content}\n"
                f"New Content: {content}\n"
                f"Change Time: {change_time}\n"
                "--------------------------\n"
            )

    except requests.exceptions.RequestException as e:

        print("Website unavailable:", url, e)


# Step 10: Save latest website information
with open(file_name, "w", encoding="utf-8") as file:

    json.dump(new_data, file, indent=4)

print("\nWebsite checking completed!")
print("Website history saved!")
print("Change report generated!")
