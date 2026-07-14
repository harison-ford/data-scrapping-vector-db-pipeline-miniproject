# Shopping search with a vector DB

Mini-project that scrapes Google Shopping products, embeds them, stores the vectors in Pinecone, and lets you search with normal English queries instead of exact keywords.

## What it does

1. Pulls product listings from Google Shopping via SerpAPI (laptops, headphones, keyboards, mice, monitors, smartphones, smartwatches, books, backpacks, shoes).
2. Builds text embeddings with `BAAI/bge-small-en-v1.5` (384 dimensions).
3. Upserts vectors + product metadata into a Pinecone index.
4. At query time, Groq (`llama-3.1-8b-instant`) parses your question into a semantic query and optional filters (price, rating), runs the vector search, then formats the hits into shopping-style recommendations.

## Stack

- Python
- SerpAPI (Google Shopping)
- sentence-transformers
- Pinecone
- Groq

## Setup

1. Install dependencies:

```bash
pip install serpapi python-dotenv sentence-transformers pinecone groq
```

2. Get a [SerpAPI](https://serpapi.com/) account, create an API key, and save it for `.env`. The free plan gives **250 API calls / month**. This project uses one call per product category during ingest (10 categories ≈ 10 calls for a full `main.py` run).

3. Copy `.env.example` to `.env` and fill in your keys:

```
SERPAPI_KEY=...
PINECONE_API_KEY=...
PINECONE_INDEX_NAME=products
GROQ_API_KEY=...
GROQ_MODEL_NAME=llama-3.1-8b-instant
```

Use `products` as the index name — the upload step expects that name, and search reads `PINECONE_INDEX_NAME`, so they need to match.

4. In the Pinecone console, create an index named `products` with:
   - Dimensions: **384**
   - Metric: **cosine**

The first run will download the embedding model from Hugging Face, which can take a minute.

## How to run

**Step 1 — ingest**

```bash
python main.py
```

This scrapes the products, writes `products.json` and `vectors.json`, and uploads everything to Pinecone. Wait until it finishes successfully (you should see a “Done!” message).

**Step 2 — search**

```bash
python search.py
```

Type a query when prompted, for example:

```
comfortable running shoes under $80 with good ratings
```

It prints the parsed semantic query, any filters, and a short list of recommendations based on what’s in the index.

## Project layout

| File | Role |
|------|------|
| `main.py` | Runs the full ingest pipeline |
| `get_products.py` | Scrapes products with SerpAPI |
| `create_embeddings.py` | Builds embeddings from product text |
| `upload_to_pinecone.py` | Upserts vectors into Pinecone |
| `search.py` | Interactive search over the index |
| `.env.example` | Template for API keys and config |

## Notes

- You need working SerpAPI, Pinecone, and Groq keys. SerpAPI’s free tier is capped at 250 calls/month; ingest uses one call per category.
- `products.json` / `vectors.json` are gitignored, so after a fresh clone you need a successful `main.py` run before `search.py` will have anything to query (unless you’ve already populated the Pinecone index).
