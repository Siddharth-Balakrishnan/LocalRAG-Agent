import os
import chromadb
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.vector_stores.chroma import ChromaVectorStore
from backend.utils.config import CHROMA_DB_DIR
from backend.rag.embeddings import get_embed_model

def ingest_documents(data_dir: str):
    if not os.path.exists(data_dir):
        print(f"Data directory {data_dir} does not exist.")
        return

    # 1. Read files (LlamaIndex SimpleDirectoryReader supports txt, pdf, etc.)
    documents = SimpleDirectoryReader(data_dir, required_exts=[".txt", ".pdf"], recursive=True).load_data()
    if not documents:
        print("No documents found to ingest.")
        return
        
    print(f"Loaded {len(documents)} documents.")

    # 2. Chunking strategy
    text_parser = SentenceSplitter(chunk_size=400, chunk_overlap=80)
    nodes = text_parser.get_nodes_from_documents(documents)
    print(f"Created {len(nodes)} chunks.")

    # 3. DB setup
    db = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    chroma_collection = db.get_or_create_collection("rag_collection")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    
    # 4. Generate embeddings and store
    embed_model = get_embed_model()
    
    # Configure global settings temporarily to ensure everything uses it properly
    Settings.embed_model = embed_model
    
    VectorStoreIndex(
        nodes, 
        storage_context=storage_context, 
        embed_model=embed_model
    )
    print("Ingestion complete. Data stored in ChromaDB.")
