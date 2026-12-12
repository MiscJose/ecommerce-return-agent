# --- Business rules ---
RETURN_WINDOW_DAYS = 30
# Strictly over this price goes to the manager.
MANAGER_PRICE_THRESHOLD = 300

# --- Models ---
EMBEDDING_MODEL = "text-embedding-3-small"
# Must match vector(1536) in backend/db/retrieval.sql. Not overridable.
EMBEDDING_DIMENSIONS = 1536

# --- Agent tuning ---
SEARCH_TOP_K = 3
