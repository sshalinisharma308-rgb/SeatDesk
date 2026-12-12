import os

from mock_llm import mock_parse_trip_request
from app.schemas.ai import TripQuery


def extract_trip_query(text: str) -> TripQuery:
    mode = os.getenv("LLM_MODE", "mock")

    if mode == "mock":
        reply = mock_parse_trip_request(text)

        if not reply:
            raise ValueError("Unable to understand trip query")

        return TripQuery.model_validate_json(reply)

    raise ValueError("Unsupported LLM mode")