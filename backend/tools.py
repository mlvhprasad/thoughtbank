
from backend.embeddings import search_notes


def execute_tool(tool_name, arguments):
    """
    Execute only approved ThoughtBank tools.
    """

    if tool_name == "search_notes":
        query = arguments.get("query")
        top_k = arguments.get("top_k", 3)

        if not isinstance(query, str) or not query.strip():
            raise ValueError("A valid search query is required.")

        if not isinstance(top_k, int) or isinstance(top_k, bool):
            raise ValueError("top_k must be an integer.")

        if not 1 <= top_k <= 10:
            raise ValueError("top_k must be between 1 and 10.")

        return search_notes(query, top_k=top_k)

    raise ValueError(f"Tool '{tool_name}' is not allowed.")
