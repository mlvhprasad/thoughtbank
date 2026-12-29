
from backend.rag import ask_question

test_questions = [
    "What am I learning about artificial intelligence?",
    "What is machine learning?",
    "Which programming language am I studying?",
    "What database does ThoughtBank use?",
    "Which HTTP methods are used in REST APIs?",
    "What is the capital of Japan?",
    "What is the population of Japan?"
]

for question in test_questions:
    print("\n" + "=" * 60)
    print("QUESTION:", question)

    result = ask_question(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    if result["sources"]:
        for source in result["sources"]:
            print(
                f"- Note {source['note_id']}: "
                f"{source['title']} "
                f"(Similarity: {source['similarity']})"
            )
    else:
        print("No sources found.")
