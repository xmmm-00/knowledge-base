import chromadb, pathlib
from app.rag.loader import load
from app.rag.chunker import chunk
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

# 初始化嵌入函数，HF镜像环境变量提前在powershell执行：$env:HF_ENDPOINT="https://hf-mirror.com"
ef = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="data/index")
col = client.get_or_create_collection(
    name="kb_store",
    embedding_function=ef
)

def index_all(raw_dir="data/raw"):
    total_docs = total_chunks = 0
    for p in pathlib.Path(raw_dir).iterdir():
        if p.suffix.lower() not in {".pdf", ".docx", ".md", ".txt"}:
            continue
        doc = load(p)
        chunks = chunk(doc)
        col.upsert(ids=[c["chunk_id"] for c in chunks],
                   documents=[c["text"] for c in chunks],
                   metadatas=[c["meta"] for c in chunks])
        total_docs += 1
        total_chunks += len(chunks)
        print(f"{p.name}: {len(chunks)} chunks")
    print(f"TOTAL docs={total_docs} chunks={total_chunks}")

if __name__ == "__main__":
    index_all()
