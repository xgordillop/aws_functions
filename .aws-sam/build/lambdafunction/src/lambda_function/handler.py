import json
from typing import Any, Dict

def handler(event: Dict[str, Any] | None, context: Any) -> Dict[str, Any]:
    name = (event or {}).get("name", "world")
    body = {"hello": name}
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
