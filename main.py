from get_products import getting_products, save_products_to_json
from create_embeddings import create_embeddings, save_vectors_to_json
from upload_to_pinecone import upload_vectors_to_pinecone

all_products = getting_products([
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
        ])
print("Precuring products & saving to products.json...")
save_products_to_json(all_products, "products.json")

print("Creating embeddings & saving to vectors.json...")
vectors = create_embeddings("products.json")

print("Embeddings created & saved to vectors.json...")
save_vectors_to_json(vectors, "vectors.json")

print("Uploading vectors to Pinecone...")
upload_vectors_to_pinecone()
print("Vectors uploaded to Pinecone...")

print("Done! Now you can use the search.py file to search the Pinecone index!")
