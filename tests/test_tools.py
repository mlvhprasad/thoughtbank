
import unittest

from backend.tools import execute_tool


class TestTools(unittest.TestCase):

    def test_unapproved_tool(self):
        with self.assertRaises(ValueError):
            execute_tool(
                tool_name="delete_all_notes",
                arguments={}
            )


if __name__ == "__main__":
    unittest.main()
