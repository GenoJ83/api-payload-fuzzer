from typing import List, Dict, Any
from src.core.fuzz_model import FuzzMutation

class FuzzEngine:
    @staticmethod
    def generate_mutations(field: str, ftype: str) -> List[FuzzMutation]:
        muts = []
        if ftype == "str":
            muts.append(FuzzMutation(field, "null_byte", "\x00"))
            muts.append(FuzzMutation(field, "buffer_overflow", "A" * 1024))
            muts.append(FuzzMutation(field, "sql_injection", "' OR '1'='1"))
        elif ftype in ("int", "float"):
            muts.append(FuzzMutation(field, "max_int", 2147483647))
            muts.append(FuzzMutation(field, "negative", -1))
        return muts
