import json
from sentence_transformers import SentenceTransformer


def create_embeddings(inputFile="products.json"):
    all_products = []
    all_text = []
    vectors = []
    # load products from JSON file
    with open(inputFile, "r", encoding = "utf-8") as f:
        all_products = json.load(f)

    model = SentenceTransformer("BAAI/bge-small-en-v1.5")
    for i,product in enumerate(all_products):
        text = f"""Title: {product["title"]}
    Category: {product["category"]}
    Price: {product["price"]}
    Rating: {product["rating"]}
    Reviews: {product["reviews"]}
    Snippet: {product["snippet"]}
    Source: {product["source"]}
    """
        all_text.append(text)
        embedding = model.encode(text,normalize_embeddings=True).tolist()
        metadata = {
        k: ("" if v is None else v)
        for k, v in product.items()
        } # to avoid storing None values in metadata
        vectors.append({
            "id": str(i),
            "values": embedding,
            "metadata": metadata
        })
    return vectors

def save_vectors_to_json(vectors, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(vectors, f, indent=4)

if __name__ == "__main__":
    vectors = create_embeddings("products.json")
    save_vectors_to_json(vectors, "vectors.json")