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
save_products_to_json(all_products, "products.json")

vectors = create_embeddings("products.json")
save_vectors_to_json(vectors, "vectors.json")
upload_vectors_to_pinecone()
