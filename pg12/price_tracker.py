
import requests
import csv
from bs4 import BeautifulSoup
from datetime import datetime
import os

# Step 1: Get product URL from user
url = input("Enter product URL: ")

try:

    # Step 2: Fetch webpage
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=10
    )

    response.raise_for_status()

    # Step 3: Read HTML using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 4: Extract product details
    name_tag = soup.find("h1")
    price_tag = soup.find(class_="price_color")
    availability_tag = soup.find(class_="availability")

    # Check whether product details exist
    if not name_tag or not price_tag:
        print("Product information not found!")

    else:
        # Extract product name
        product_name = name_tag.text.strip()

        # Extract and convert price
        price_text = price_tag.text.strip()
        product_price = float(
            price_text.replace("Â", "").replace("£", "").strip()
        )

        # Extract availability
        if availability_tag:
            product_availability = availability_tag.text.strip()
        else:
            product_availability = "Not available"

        # Step 5: Get current date and time
        date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        file_name = "price_history.csv"

        # Step 6: Check previous price
        previous_price = None

        if os.path.exists(file_name):

            with open(file_name, "r", newline="", encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:
                    if row["URL"] == url:
                        previous_price = float(row["Price"])

        # Step 7: Compare prices
        print("\nProduct:", product_name)
        print("Current Price:", product_price)
        print("Availability:", product_availability)

        if previous_price is not None:

            print("Previous Price:", previous_price)

            difference = product_price - previous_price

            if difference > 0:
                print("Status: Price Increased")

            elif difference < 0:
                print("Status: Price Decreased")

            else:
                print("Status: Price Unchanged")

            print("Price Change:", difference)

        else:
            print("Status: First price recorded")

        # Step 8: Save price history
        file_exists = os.path.exists(file_name)

        with open(file_name, "a", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Product",
                    "Price",
                    "Availability",
                    "URL",
                    "DateTime"
                ])

            writer.writerow([
                product_name,
                product_price,
                product_availability,
                url,
                date_time
            ])

        print("\nPrice history saved successfully!")

except requests.exceptions.RequestException:
    print("Unable to access the webpage!")

except (ValueError, KeyError) as e:
    print("Error details:", e)

except Exception as e:
    print("Unexpected error:", e)
