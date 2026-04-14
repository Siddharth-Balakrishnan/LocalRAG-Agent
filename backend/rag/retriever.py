import chromadb
from llama_index.core import VectorStoreIndex
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.storage.storage_context import StorageContext
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from backend.utils.config import CHROMA_DB_DIR

def query_rag(query: str) -> str:
    try:
        # 1. Initialize embedding model
        embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en")
        
        # 2. Load Chroma collection
        db = chromadb.PersistentClient(path=CHROMA_DB_DIR)
        chroma_collection = db.get_or_create_collection("rag_collection")
        vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
        
        # 3. Build VectorStoreIndex
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        index = VectorStoreIndex.from_vector_store(
            vector_store=vector_store,
            storage_context=storage_context,
            embed_model=embed_model
        )
        
        # 4. Create retriever
        retriever = index.as_retriever(similarity_top_k=3)
        
        # 5. Return retrieved nodes text
        nodes = retriever.retrieve(query)
        context = "\n".join([n.get_content() for n in nodes])
        return context
    except Exception as e:
        print(f"Error querying RAG: {e}")
        return ""
