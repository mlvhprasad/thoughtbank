
from backend.orchestrator import run_workflow


test_cases = [
    {
        "question": "What is machine learning?",
        "expected_keywords": ["patterns", "data", "predictions"],
        "expected_source": 9
    },
    {
        "question": "Which programming language am I studying?",
        "expected_keywords": ["Python"],
        "expected_source": 6
    },
    {
        "question": "What database does ThoughtBank use?",
        "expected_keywords": ["SQLite"],
        "expected_source": 10
    },
    {
        "question": "Which HTTP methods are used in REST APIs?",
        "expected_keywords": ["GET", "POST", "PUT", "DELETE"],
        "expected_source": 11
    }
]


def evaluate_groundedness():

    passed = 0

    print("\nANSWER GROUNDEDNESS EVALUATION")
    print("=" * 55)

    for test in test_cases:

        result = run_workflow(test["question"])

        answer = result["answer"]
        sources = result["sources"]

        keywords_found = all(
            keyword.lower() in answer.lower()
            for keyword in test["expected_keywords"]
        )

        source_found = any(
            source["note_id"] == test["expected_source"]
            for source in sources
        )

        success = keywords_found and source_found

        if success:
            passed += 1

        print(f"\nQuestion: {test['question']}")
        print(f"Expected keywords: {test['expected_keywords']}")
        print(f"Answer: {answer}")
        print(f"Expected source found: {source_found}")
        print(f"Result: {'PASS' if success else 'FAIL'}")

    # Unsupported question test
    result = run_workflow("What is the population of Japan?")

    abstained = (
        not result["sources"]
        and "don't have enough information" in result["answer"].lower()
    )

    if abstained:
        passed += 1

    print("\nUnsupported question test:")
    print(f"Result: {'PASS' if abstained else 'FAIL'}")

    total = len(test_cases) + 1

    print("\n" + "=" * 55)
    print(f"Groundedness checks passed: {passed}/{total}")
    print(f"Pass rate: {passed / total:.2%}")


if __name__ == "__main__":
    evaluate_groundedness()
