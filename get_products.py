import serpapi
import os
from dotenv import load_dotenv
import json
def getting_products(category_list=None):
    load_dotenv()
    if category_list is None:
        category_list = [
            "laptop",
            "headphones",
            "keyboards",
            "mice",
            "monitors",
            "smartphones",
            "smartwatches",
            "books",
            "backpack",
            "shoes"
        ]

    all_products = []

    client = serpapi.Client(api_key=os.getenv("SERPAPI_KEY"))
    for i, category in enumerate(category_list):

        results = client.search({
            "engine": "google_shopping",
            "q": category
        })


        # Save ONE raw API response for inspection
        if i == 0:
            with open("raw_response.json", "w", encoding="utf-8") as f:
                json.dump(results.as_dict(), f, indent=4)

        if "error" in results:
            print(f"Error searching '{category}': {results['error']}")
            continue

        shopping_results = results.get("shopping_results", [])
        print(f"{category}: {len(shopping_results)} products")

        for product in shopping_results:
            all_products.append({
                "product_id": product.get("product_id"),      # unique ID (very useful)
                "title": product.get("title"),
                "price": product.get("price"),                # display
                "extracted_price": product.get("extracted_price"),  # numeric price
                "old_price": product.get("old_price"),
                "extracted_old_price": product.get("extracted_old_price"),
                "rating": product.get("rating"),
                "reviews": product.get("reviews"),
                "source": product.get("source"),
                "category": category,
                "product_link": product.get("product_link"),
                "thumbnail": product.get("thumbnail"),
                "snippet": product.get("snippet"),
                "delivery": product.get("delivery"),
                "extensions": product.get("extensions")
            })

    print(f"Collected {len(all_products)} products.")
    return all_products

def save_products_to_json(products, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=4)

if __name__ == "__main__":
    products = getting_products()
    save_products_to_json(products, "products.json")