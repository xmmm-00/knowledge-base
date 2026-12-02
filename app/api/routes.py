from fastapi import APIRouter
from app.schemas import AskRequest, AskResponse, Cite
router = APIRouter()
@router.get("/health")
def health():
 return {"status": "ok", "service": "knowledge-base"}
@router.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
 return AskResponse(
 answer="（假数据）这是占位回答：" + req.question,
 cites=[Cite(chunk_id="c1", source="demo.pdf", section="1.1", score=0.9)],
 latency_ms=12,
 )