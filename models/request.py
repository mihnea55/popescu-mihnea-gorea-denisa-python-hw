from pydantic import BaseModel
from typing import List

class OperationRequest(BaseModel):
    operation: str  # "pow", "fib", "fact"
    args: List[int]
