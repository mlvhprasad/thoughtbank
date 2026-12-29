
from backend.rag import ask_question


def test_database_source():
    result = ask_question(
        "What database does ThoughtBank use?"
    )

    assert "SQLite" in result["answer"]
    assert len(result["sources"]) > 0

    source_ids = [
        source["note_id"]
        for source in result["sources"]
    ]

    assert 10 in source_ids

    print("PASS: Database answer and source verified.")


if __name__ == "__main__":
    test_database_source()
