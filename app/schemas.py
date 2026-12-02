from pydantic import BaseModel, Field
class AskRequest(BaseModel):
 question: str = Field(min_length=2, max_length=500)
 top_k: int = 8
class Cite(BaseModel):
 chunk_id: str
 source: str
 section: str = ""
 score: float = 0.0
class AskResponse(BaseModel):
 answer: str
 cites: list[Cite] = []
 latency_ms: int = 0