import re
def chunk(doc, size=512, overlap=64):
    text, out, buf = doc["text"], [], ""
    for para in re.split(r"\n{1,}", text):
        para = para.strip()
        if not para:
            continue
        if len(buf) + len(para) > size and buf:
            out.append(buf)
            buf = buf[-overlap:] if overlap else ""
        buf += ("\n" if buf else "") + para
    if buf:
        out.append(buf)
    return [{"chunk_id": f"{doc['doc_id']}-{i}", "text": t,
        "meta": {**doc["meta"], "idx": i, "chars": len(t)}}
        for i, t in enumerate(out)]