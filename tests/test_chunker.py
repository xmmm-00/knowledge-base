from app.rag.chunker import chunk
def test_chunk_sizes():
    doc = {"doc_id": "d1", "text": "段落一。" * 400, "meta": {"source": "a"}}    
    chunks = chunk(doc, size=500, overlap=50)
    assert len(chunks) > 1
    assert all(len(c["text"]) <= 700 for c in chunks)