
import requests
import os
import csv
from datetime import datetime
from urllib.parse import urlparse, unquote

# Step 1: List of file URLs
urls = [
    "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
    "https://www.w3schools.com/python/python.txt"
]

# Step 2: Create download folder
folder = "Downloads"

os.makedirs(folder, exist_ok=True)

report = []

# Step 3: Download each file
for url in urls:

    try:

        response = requests.get(url, timeout=15, stream=True)
        response.raise_for_status()

        # Step 4: Get filename from URL
        path = urlparse(url).path
        filename = os.path.basename(unquote(path))

        if not filename:
            filename = "downloaded_file"

        file_path = os.path.join(folder, filename)

        # Step 5: Avoid duplicate downloads
        if os.path.exists(file_path):

            print(filename, "already exists. Skipping.")

            status = "Already Exists"

        else:

            # Step 6: Save downloaded file
            with open(file_path, "wb") as file:

                for chunk in response.iter_content(chunk_size=8192):

                    if chunk:
                        file.write(chunk)

            file_size = os.path.getsize(file_path)

            print(filename, "downloaded successfully!")

            status = "Downloaded"

        file_size = os.path.getsize(file_path) if os.path.exists(file_path) else 0

    except Exception as e:

        print("Download failed:", e)

        filename = "Unknown"
        file_size = 0
        status = "Failed"

    # Step 7: Record download details
    report.append({
        "URL": url,
        "Filename": filename,
        "Status": status,
        "File Size": file_size,
        "DateTime": datetime.now()
    })


# Step 8: Save download report
with open("download_report.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["URL", "Filename", "Status", "File Size", "DateTime"]
    )

    writer.writeheader()
    writer.writerows(report)

print("\nDownload report saved successfully!")
