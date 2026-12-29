from sentence_transformers import SentenceTransformer

from backend.database import get_all_notes
from backend.vector_store import (
    load_index,
    rebuild_and_save_index,
    search_index
)


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embedding(text):
    return model.encode(text)


def search_notes(query, top_k=5):

    # Load existing FAISS index
    index, note_ids = load_index()

    # Build an index if one does not exist
    if index is None:
        index, note_ids = rebuild_and_save_index()

    # Generate query embedding
    query_embedding = generate_embedding(query)

    # Search FAISS
    search_results = search_index(
        query_embedding,
        index,
        note_ids,
        top_k
    )

    # Retrieve matching notes from SQLite
    notes = get_all_notes()

    notes_by_id = {
        note["id"]: note for note in notes
    }

    results = []

    for item in search_results:
        note = notes_by_id.get(item["note_id"])

        if note is None:
            continue

        results.append({
            "note_id": note["id"],
            "title": note["title"],
            "content": note["content"],
            "similarity": item["similarity"]
        })

    return results


if __name__ == "__main__":

    query = input("Search your ThoughtBank: ")

    results = search_notes(query)

    if not results:
        print("No matching notes found.")

    for result in results:
        print("\nNote ID:", result["note_id"])
        print("Title:", result["title"])
        print("Content:", result["content"])
        print("Similarity:", round(result["similarity"], 4))