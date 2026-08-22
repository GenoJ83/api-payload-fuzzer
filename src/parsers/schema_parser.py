import json
from typing import Dict, Any

class FuzzSchemaParser:
    @staticmethod
    def parse_fields(schema_json: str) -> Dict[str, str]:
        obj = json.loads(schema_json)
        return {k: type(v).__name__ for k, v in obj.items()}
