from typing import Any

class FuzzMutation:
    def __init__(self, field_name: str, payload_type: str, mutated_value: Any):
        self.field_name = field_name
        self.payload_type = payload_type
        self.mutated_value = mutated_value
