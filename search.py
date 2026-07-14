from pinecone import Pinecone
import os
from dotenv import load_dotenv
from groq import Groq
import json
from sentence_transformers import SentenceTransformer

load_dotenv()
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index(os.getenv("PINECONE_INDEX_NAME"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))


query = input("Enter your query: ")

chat_completion = groq_client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": """
You are a query parser for an AI shopping search engine.

Your job is to extract:
1. semantic_query
2. metadata filters

Return ONLY valid JSON.

Metadata schema:
"metadata": {
            "product_id": "16202502264915960190",
            "title": "Converse Chuck Taylor All Star Canvas High Top Shoes",
            "price": "$65.00",
            "extracted_price": 65.0,
            "old_price": "",
            "extracted_old_price": "",
            "rating": 4.8,
            "reviews": 6500,
            "source": "Converse",
            "category": "shoes",
            "product_link": "https://www.google.com/search?ibp=oshop&q=shoes&prds=catalogid:16202502264915960190,productid:2712649234814858613,headlineOfferDocid:7511490650609145805,imageDocid:12642102045820065779,rds:PC_1240562239549283537|PROD_PC_1240562239549283537,gpcid:1240562239549283537,mid:576462867877380148,pvt:a&hl=en&gl=us&udm=28",
            "thumbnail": "https://encrypted-tbn3.gstatic.com/shopping?q=tbn:ANd9GcQgKpNd_8xSIRIzL0r4FBC9mobK4tRnm0D8-OXo34Ndm0GRYCQe9KVLOrXGJRYBwBSkbPa2WL5K",
            "snippet": "",
            "delivery": "Free delivery on $75+",
            "extensions": ""
        }
        (this is example, but it illustrates the metadata fields you can filter on)

Schema:
{
  "semantic_query": string,
  "filters": {
      "extracted_price": {
          "$lte": number
      },
      "rating": {
          "$gte": number
      }
  }
}

Rules:
- If the user specifies a maximum price, use "$lte".
- If the user specifies a minimum rating, use "$gte".
- If there are no filters, return an empty object.
- Do not explain anything.
- Return only JSON.
- Only create metadata filters for exact metadata values or numeric comparisons. Do not use regex, contains, substring, or fuzzy matching. Words like "gaming", "professional", "lightweight", "fast", "comfortable", etc. should remain in the semantic query.
"""
        },
        {
            "role":"user",
            "content": query
        }
    ],
    model=os.getenv("GROQ_MODEL_NAME"),
)

str_reponse = chat_completion.choices[0].message.content
parsed = json.loads(str_reponse)
filters = parsed['filters']
semantic_query = parsed['semantic_query']
print(f"Semantic Query: {semantic_query}")
print(f"Filters: {filters}")

model = SentenceTransformer("BAAI/bge-small-en-v1.5")
embedding = model.encode(semantic_query, normalize_embeddings=True).tolist()

results = index.query(vector=embedding,top_k=10, include_metadata=True, filter=filters)
print(f"Found {len(results.matches)} results.")

# print("Result type: ", type(results))
# print('result: ', results)


products = []
for product in results.matches:
    products.append(product.metadata)

json_products = json.dumps(products, indent=4)
chat_completion = groq_client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": """
You are an assistant that formats shopping search results.

The input is a JSON array of product metadata.

Create a clean shopping recommendation.

For every product include:
- Title
- Price
- Rating
- Reviews
- Store
- Delivery
- Short description

Do not invent information.
Only use the provided JSON.
"""
        },
        {
            "role":"user",
            "content": json_products
        }
    ],
    model=os.getenv("GROQ_MODEL_NAME"),
)

print("Result: \n", chat_completion.choices[0].message.content)