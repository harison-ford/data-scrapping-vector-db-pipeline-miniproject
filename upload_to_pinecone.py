from pinecone import Pinecone
from dotenv import load_dotenv
import json
import os

def load_vectors_from_json(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

def upload_vectors_to_pinecone(): 
    load_dotenv()
    vectors = []
    pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
    index = pc.Index("products") 
    vectors = load_vectors_from_json("vectors.json")
    index.upsert(vectors=vectors)

if __name__ == "__main__":
    vectors = load_vectors_from_json("vectors.json")
    upload_vectors_to_pinecone(vectors)

