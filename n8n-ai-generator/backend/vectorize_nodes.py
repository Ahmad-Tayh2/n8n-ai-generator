import os
import json
import chromadb
from sentence_transformers import SentenceTransformer

# Initialize Chroma DB
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("n8n_nodes")

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

data_folder = os.path.join(os.path.dirname(__file__), "data")
all_nodes_path = os.path.join(data_folder, "all_nodes.json")

with open(all_nodes_path, "r") as f:
    nodes = json.load(f)

for node in nodes:
    name = node.get("name")
    description = node.get("description")
    if not name or not description:
        continue
    text = f"{name}\n{description}"
    embedding = model.encode(text)
    collection.add(
        documents=[text],
        embeddings=[embedding.tolist()],
        metadatas=[{"name": name, "path": node.get("path", "") }]
    )

print("Vectorization complete. Nodes are stored in ChromaDB.")
