import os
import chromadb
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
from backend.utils.config import CHROMA_DB_DIR
from backend.rag.embeddings import get_embed_model

def ingest_documents(data_dir: str):
    if not os.path.exists(data_dir):
        print(f"Data directory {data_dir} does not exist.")
        return

    documents = SimpleDirectoryReader(data_dir).load_data()
    if not documents:
        print("No documents found to ingest.")
        return

    db = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    chroma_collection = db.get_or_create_collection("rag_collection")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    
    embed_model = get_embed_model()
    
    VectorStoreIndex.from_documents(
        documents, 
        storage_context=storage_context, 
        embed_model=embed_model
    )
    print("Ingestion complete.")
