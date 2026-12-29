
import unittest
from unittest.mock import patch

from backend.orchestrator import run_workflow


class TestOrchestrator(unittest.TestCase):

    def setUp(self):
        self.notes = [
            {
                "note_id": 9,
                "title": "Machine learning",
                "content": "Machine learning learns patterns from data.",
                "similarity": 0.85
            }
        ]

    @patch("backend.orchestrator.generate_response")
    @patch("backend.orchestrator.execute_tool")
    def test_successful_workflow(self, mock_tool, mock_llm):
        mock_tool.return_value = self.notes
        mock_llm.return_value = (
            "Machine learning learns patterns from data."
        )

        result = run_workflow("What is machine learning?")

        self.assertIn("Machine learning", result["answer"])
        self.assertEqual(len(result["sources"]), 1)
        self.assertEqual(result["sources"][0]["note_id"], 9)

    @patch("backend.orchestrator.execute_tool")
    def test_no_relevant_notes(self, mock_tool):
        mock_tool.return_value = []

        result = run_workflow("What is the capital of Japan?")

        self.assertEqual(result["sources"], [])
        self.assertIn(
            "don't have enough information",
            result["answer"]
        )

    @patch("backend.orchestrator.generate_response")
    @patch("backend.orchestrator.execute_tool")
    def test_llm_unavailable(self, mock_tool, mock_llm):
        mock_tool.return_value = self.notes
        mock_llm.side_effect = RuntimeError("Ollama unavailable")

        result = run_workflow("What is machine learning?")

        self.assertEqual(result["error"], "llm_unavailable")
        self.assertEqual(len(result["sources"]), 1)


if __name__ == "__main__":
    unittest.main()
