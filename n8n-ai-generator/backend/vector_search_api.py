from fastapi import APIRouter, Query
import chromadb
from sentence_transformers import SentenceTransformer

router = APIRouter()
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("n8n_nodes")
model = SentenceTransformer('all-MiniLM-L6-v2')

@router.get("/search_nodes")
def search_nodes(query: str = Query(...)):
    embedding = model.encode(query)
    results = collection.query(
        query_embeddings=[embedding.tolist()],
        n_results=5
    )
    return results
