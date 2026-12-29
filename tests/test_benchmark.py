
import time
from backend.embeddings import search_notes


test_cases = [
    {
        "question": "What am I learning about artificial intelligence?",
        "expected": [4, 7, 9]
    },
    {
        "question": "What is machine learning?",
        "expected": [4, 7, 9]
    },
    {
        "question": "Which programming language am I studying?",
        "expected": [2, 3, 6]
    },
    {
        "question": "What database does ThoughtBank use?",
        "expected": [10]
    },
    {
        "question": "Which HTTP methods are used in REST APIs?",
        "expected": [11]
    },
    {
        "question": "How do REST APIs commonly exchange data?",
        "expected": [11]
    }
]


def benchmark():

    print("\nTHOUGHTBANK RETRIEVAL BENCHMARK")
    print("=" * 50)

    for top_k in [1, 3, 5]:

        total_recall = 0
        total_precision = 0
        total_time = 0
        hits = 0

        for test in test_cases:

            start = time.perf_counter()

            results = search_notes(
                test["question"],
                top_k=top_k
            )

            elapsed = time.perf_counter() - start
            total_time += elapsed

            retrieved = {
                note["note_id"] for note in results
            }
            expected = set(test["expected"])

            relevant = retrieved.intersection(expected)

            recall = len(relevant) / len(expected)
            precision = (
                len(relevant) / len(retrieved)
                if retrieved else 0
            )

            total_recall += recall
            total_precision += precision

            if relevant:
                hits += 1

        count = len(test_cases)

        print(f"\nTop K = {top_k}")
        print(f"Average Recall: {total_recall / count:.2%}")
        print(f"Average Precision: {total_precision / count:.2%}")
        print(f"Hit Rate: {hits / count:.2%}")
        print(f"Average Retrieval Time: {(total_time / count) * 1000:.2f} ms")


if __name__ == "__main__":
    benchmark()
