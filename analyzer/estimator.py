import json
import re
from typing import Any


def parse_analysis_response(raw_text: str) -> dict[str, Any]:
    """
    Safely extracts and validates JSON payloads returned by Claude,
    stripping markdown fences if present.
    """
    cleaned = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", cleaned, re.DOTALL)
    if fence_match:
        cleaned = fence_match.group(1)

    try:
        parsed = json.loads(cleaned)
        if not isinstance(parsed, dict):
            return {"raw_output": raw_text, "parsed": False}
        parsed["parsed"] = True
        return parsed
    except json.JSONDecodeError:
        return {
            "parsed": False,
            "error": "Model response was not strict JSON",
            "raw_output": raw_text,
        }
      
