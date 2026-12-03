import hashlib, pathlib
from pypdf import PdfReader
from docx import Document as Docx

def load(path: pathlib.Path):
    if path.suffix.lower() == ".pdf":
        text = "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
    elif path.suffix.lower() == ".docx":
        text = "\n".join(p.text for p in Docx(str(path)).paragraphs)
    else:
        text = path.read_text(encoding="utf-8", errors="ignore")
        doc_id = hashlib.sha1((str(path) + text[:200]).encode()).hexdigest()[:16]
        return {"doc_id": doc_id, "text": text, "meta": {"source": path.name}}