import os
import sys

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.rag.ingest import ingest_documents

if __name__ == "__main__":
    raw_data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "raw"))
    print(f"Starting ingestion from: {raw_data_dir}")
    ingest_documents(raw_data_dir)
