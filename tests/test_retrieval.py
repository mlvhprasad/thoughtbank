
from backend.embeddings import search_notes


TOP_K = 3

test_cases = [
    {
        "question": "What am I learning about artificial intelligence?",
        "expected_note_ids": [4, 7, 9]
    },
    {
        "question": "What is machine learning?",
        "expected_note_ids": [4, 7, 9]
    },
    {
        "question": "Which programming language am I studying?",
        "expected_note_ids": [2, 3, 6]
    },
    {
        "question": "What database does ThoughtBank use?",
        "expected_note_ids": [10]
    },
    {
        "question": "Which HTTP methods are used in REST APIs?",
        "expected_note_ids": [11]
    },
    {
        "question": "How do REST APIs commonly exchange data?",
        "expected_note_ids": [11]
    }
]


def evaluate_retrieval():

    recall_scores = []
    precision_scores = []
    reciprocal_ranks = []
    successful_queries = 0

    print("\nTHOUGHTBANK RETRIEVAL EVALUATION")
    print("=" * 55)

    for test in test_cases:

        question = test["question"]
        expected_ids = set(test["expected_note_ids"])

        results = search_notes(question, top_k=TOP_K)

        retrieved_ids = [
            note["note_id"] for note in results
        ]

        retrieved_set = set(retrieved_ids)

        # Find relevant notes retrieved
        relevant_retrieved = retrieved_set.intersection(
            expected_ids
        )

        # Recall@K
        recall = len(relevant_retrieved) / len(expected_ids)

        # Precision@K
        precision = (
            len(relevant_retrieved) / len(retrieved_ids)
            if retrieved_ids else 0
        )

        # Reciprocal rank
        matching_ranks = [
            rank
            for rank, note_id in enumerate(retrieved_ids, start=1)
            if note_id in expected_ids
        ]

        reciprocal_rank = (
            1 / matching_ranks[0]
            if matching_ranks else 0
        )

        if relevant_retrieved:
            successful_queries += 1

        recall_scores.append(recall)
        precision_scores.append(precision)
        reciprocal_ranks.append(reciprocal_rank)

        print(f"\nQuestion: {question}")
        print(f"Expected IDs: {sorted(expected_ids)}")
        print(f"Retrieved IDs: {retrieved_ids}")
        print(f"Recall@{TOP_K}: {recall:.2%}")
        print(f"Precision@{TOP_K}: {precision:.2%}")
        print(f"Reciprocal Rank: {reciprocal_rank:.4f}")

    total = len(test_cases)

    mean_recall = sum(recall_scores) / total
    mean_precision = sum(precision_scores) / total
    mrr = sum(reciprocal_ranks) / total
    hit_rate = successful_queries / total

    print("\n" + "=" * 55)
    print("FINAL EVALUATION RESULTS")
    print("=" * 55)

    print(f"Total queries: {total}")
    print(f"Queries with a relevant result: {successful_queries}/{total}")
    print(f"Hit Rate@{TOP_K}: {hit_rate:.2%}")
    print(f"Recall@{TOP_K}: {mean_recall:.2%}")
    print(f"Precision@{TOP_K}: {mean_precision:.2%}")
    print(f"MRR: {mrr:.4f}")


if __name__ == "__main__":
    evaluate_retrieval()
