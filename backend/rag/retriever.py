import chromadb
from llama_index.core import VectorStoreIndex, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.storage.storage_context import StorageContext
from backend.utils.config import CHROMA_DB_DIR
from backend.rag.embeddings import get_embed_model

# Initialize module-level dependencies ONCE
try:
    print("Initializing ChromaDB retriever...")
    _db = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    _chroma_collection = _db.get_or_create_collection("rag_collection")
    _vector_store = ChromaVectorStore(chroma_collection=_chroma_collection)
    _storage_context = StorageContext.from_defaults(vector_store=_vector_store)
    _embed_model = get_embed_model()
    
    Settings.embed_model = _embed_model
    
    _index = VectorStoreIndex.from_vector_store(
        vector_store=_vector_store,
        storage_context=_storage_context,
        embed_model=_embed_model
    )
    _retriever = _index.as_retriever(similarity_top_k=3)
    print("Retriever initialized successfully.")
except Exception as e:
    print(f"Failed to initialize retriever: {e}")
    _retriever = None

def query_rag(query: str) -> str:
    if not _retriever:
        return ""
        
    try:
        nodes = _retriever.retrieve(query)
        print(f"[RAG] Retrieved {len(nodes)} chunks for query: '{query}'")
        for i, n in enumerate(nodes):
            print(f"[RAG Chunk {i+1}] {n.get_content()[:100]}...")
            
        context = "\n".join([n.get_content() for n in nodes])
        return context
    except Exception as e:
        print(f"Error querying RAG: {e}")
        return ""
