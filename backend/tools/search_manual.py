"""search_manual: top-k manual sections for ONE product, by embedding similarity.

The caller (code, never the model) supplies product_id. The model only chooses the query.
"""
import os
from functools import lru_cache

import psycopg2
from langchain_openai import OpenAIEmbeddings

from config import EMBEDDING_MODEL, EMBEDDING_DIMENSIONS, SEARCH_TOP_K


@lru_cache(maxsize=1)
def _embedder():
    # Created on first use, so importing this module needs no API key.
    return OpenAIEmbeddings(model=EMBEDDING_MODEL, dimensions=EMBEDDING_DIMENSIONS)


def _to_vector_literal(vector):
    return "[" + ",".join(str(x) for x in vector) + "]"


def search_manual(query: str, product_id: int) -> list[dict]:
    if not query.strip():
        raise ValueError("query must not be empty")
    vector = _embedder().embed_query(query)
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT section_id, heading, content FROM manual_sections "
                "WHERE product_id = %s ORDER BY embedding <=> %s::vector LIMIT %s",
                (product_id, _to_vector_literal(vector), SEARCH_TOP_K),
            )
            rows = cur.fetchall()
    finally:
        conn.close()
    return [{"section_id": s, "heading": h, "content": c} for s, h, c in rows]
