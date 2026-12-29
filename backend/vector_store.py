import faiss
import json
import numpy as np

from pathlib import Path

from backend.database import get_all_embeddings


DIMENSION = 384

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

INDEX_PATH = DATA_DIR / "thoughtbank.faiss"
ID_MAP_PATH = DATA_DIR / "note_ids.json"


def build_index():
    stored_embeddings = get_all_embeddings()

    index = faiss.IndexFlatIP(DIMENSION)
    note_ids = []

    if stored_embeddings:
        vectors = []

        for item in stored_embeddings:
            vector = np.array(
                item["embedding"],
                dtype=np.float32
            )

            vectors.append(vector)
            note_ids.append(item["note_id"])

        vectors = np.array(vectors, dtype=np.float32)

        faiss.normalize_L2(vectors)
        index.add(vectors)

    return index, note_ids


def save_index(index, note_ids):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(INDEX_PATH))

    with open(ID_MAP_PATH, "w") as file:
        json.dump(note_ids, file)


def load_index():
    if not INDEX_PATH.exists() or not ID_MAP_PATH.exists():
        return None, []

    index = faiss.read_index(str(INDEX_PATH))

    with open(ID_MAP_PATH, "r") as file:
        note_ids = json.load(file)

    if index.ntotal != len(note_ids):
        raise ValueError("FAISS index and note ID mapping are inconsistent.")

    return index, note_ids


def rebuild_and_save_index():
    index, note_ids = build_index()
    save_index(index, note_ids)

    return index, note_ids


def search_index(query_embedding, index, note_ids, top_k=5):
    if index is None or index.ntotal == 0:
        return []

    query_vector = np.array(
        [query_embedding],
        dtype=np.float32
    )

    faiss.normalize_L2(query_vector)

    scores, positions = index.search(
        query_vector,
        min(top_k, index.ntotal)
    )

    results = []

    for score, position in zip(scores[0], positions[0]):
        if position == -1:
            continue

        results.append({
            "note_id": note_ids[position],
            "similarity": float(score)
        })

    return results


if __name__ == "__main__":
    index, note_ids = rebuild_and_save_index()

    print("FAISS index saved successfully!")
    print("Total vectors:", index.ntotal)
    print("Note IDs:", note_ids)
    print("Index file:", INDEX_PATH)