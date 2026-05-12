import chromadb
from uuid import uuid4
from app.services.embedding_service import create_embedding

chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(
    name="documents"
)


def add_document(title: str, content: str, category: str):
    document_id = str(uuid4())

    embedding = create_embedding(content)

    collection.add(
        ids=[document_id],
        embeddings=[embedding],
        documents=[content],
        metadatas=[
            {
                "title": title,
                "category": category
            }
        ]
    )

    return {
        "id": document_id,
        "title": title,
        "category": category,
        "message": "Document added successfully"
    }


def search_documents(query: str, limit: int = 3, category: str | None = None):
    query_embedding = create_embedding(query)

    where_filter = None

    if category:
        where_filter = {
            "category": category
        }

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=limit,
        where=where_filter
    )

    response = []

    for i in range(len(results["ids"][0])):
        response.append({
            "id": results["ids"][0][i],
            "content": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return response


def get_all_documents():
    return collection.get()


def delete_all_documents():
    all_docs = collection.get()

    if all_docs["ids"]:
        collection.delete(ids=all_docs["ids"])

    return {
        "message": "All documents deleted successfully"
    }