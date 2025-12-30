from pydantic import BaseModel
from typing import List

class SignalInput(BaseModel):
    asset_id: str
    signal: List[float]
