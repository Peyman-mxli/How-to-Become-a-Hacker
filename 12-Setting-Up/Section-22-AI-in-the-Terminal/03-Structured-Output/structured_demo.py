"""Synthetic structured response; no generated commands executed."""
import argparse
import json
import lmstudio as lms

SCHEMA = {
    "type": "object",
    "properties": {"summary": {"type": "string"}, "status": {"type": "integer"}},
    "required": ["summary", "status"],
    "additionalProperties": False,
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model_id")
    args = parser.parse_args()
    result = lms.llm(args.model_id).respond(
        "Summarize this fictional record: training-service HTTP status=401. "
        "Return the observed status as an integer, not a diagnosis.",
        response_format=SCHEMA,
        config={"maxTokens": 256, "temperature": 0.1},
    )
    data = result.parsed
    if not isinstance(data, dict) or set(data) != {"summary", "status"}:
        raise ValueError("Unexpected response shape")
    if type(data["status"]) is not int or data["status"] != 401:
        raise ValueError("Status does not match source evidence")
    if not isinstance(data["summary"], str) or not data["summary"].strip():
        raise ValueError("Missing summary")
    print(json.dumps(data, indent=2))
    print("Review summary manually for factual accuracy.")

if __name__ == "__main__":
    main()
