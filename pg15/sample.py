
import requests
import csv

# Function to collect products
def collect_products(url, source):

    products = []

    try:

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        for item in data["products"]:

            product = {
                "Product": item["title"].strip().title(),
                "Brand": item.get("brand", "Unknown"),
                "Price": float(item["price"]),
                "URL": item.get("thumbnail", ""),
                "Source": source
            }

            products.append(product)

        print(source, "data collected successfully!")

    except Exception as e:

        print(source, "failed:", e)

    return products


# Step 1: Collect from three API sources
all_products = []

all_products.extend(
    collect_products("https://dummyjson.com/products/category/laptops", "Source 1")
)

all_products.extend(
    collect_products("https://dummyjson.com/products/category/smartphones", "Source 2")
)

all_products.extend(
    collect_products("https://dummyjson.com/products/category/tablets", "Source 3")
)


# Step 2: Save combined data
if all_products:

    with open("combined_products.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=all_products[0].keys())

        writer.writeheader()
        writer.writerows(all_products)

    print("\nTotal products collected:", len(all_products))
    print("Combined report saved successfully!")

else:
    print("No products collected!")
