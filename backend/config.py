# --- Business rules ---
RETURN_WINDOW_DAYS = 30

# --- Models ---
EMBEDDING_MODEL = "text-embedding-3-small"
# Must match vector(1536) in backend/db/retrieval.sql. Not overridable.
EMBEDDING_DIMENSIONS = 1536

# --- Agent tuning ---
SEARCH_TOP_K = 3
