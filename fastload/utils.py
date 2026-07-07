from typing import Dict, Any, List

def row_to_dict(headers: List[str], row: List[str]) -> Dict[str, Any]:
    """Convert a CSV row (list) to a dict using headers."""
    return {headers[i]: row[i] for i in range(len(headers))}