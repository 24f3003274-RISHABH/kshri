import csv, json, math, os, re
from collections import Counter

STOPWORDS = {"a","an","the","is","are","was","were","in","on","at","to","for","of","and","or","but","with","by","as","it","this","that","from","be","have","has","had","do","does","did","will","would","can","could","should","what","which","who","where","when","why","how"}

def chunk_text(text, chunk_size=400, overlap=60):
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be greater than overlap.")
    if not text or not text.strip():
        return []
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    norm = "\n\n".join(" ".join(p.split()) for p in paragraphs)
    chunks, start, n = [], 0, len(norm)
    while start < n:
        end = min(n, start + chunk_size)
        if end < n:
            for sep in ("\n\n", ". ", "? ", "! ", " "):
                idx = norm.rfind(sep, start + int(chunk_size * 0.4), end)
                if idx != -1:
                    end = idx + len(sep.strip())
                    break
        piece = norm[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= n:
            break
        start = max(start + 1, end - overlap)
    return chunks

def chunk_markdown(md_text, max_chunk_size=600):
    if not md_text or not md_text.strip():
        return []
    sections, title, lines = [], "Introduction", []
    for line in md_text.splitlines():
        if re.match(r"^#{1,4}\s+", line.strip()):
            if lines and "\n".join(lines).strip():
                sections.append((title, "\n".join(lines).strip()))
            title = re.sub(r"^#{1,4}\s+", "", line.strip())
            lines = []
        else:
            lines.append(line)
    if lines and "\n".join(lines).strip():
        sections.append((title, "\n".join(lines).strip()))
    return [{"section": t, "text": f"[{t}] {sub}"} for t, body in sections for sub in chunk_text(body, max_chunk_size, 60)]

class VectorStore:
    def __init__(self, embed_fn=None):
        self.embed_fn, self.records, self._idf, self._avgdl = embed_fn, [], {}, 0.0

    @staticmethod
    def _tokenize(text):
        toks = re.findall(r"[a-z0-9]+", text.lower())
        filt = [t for t in toks if t not in STOPWORDS]
        return filt if filt else toks

    def add_texts(self, texts, metadatas=None, chunk_size=400, overlap=60):
        texts = [texts] if isinstance(texts, str) else texts
        metadatas = [{} for _ in texts] if metadatas is None else ([metadatas for _ in texts] if isinstance(metadatas, dict) else metadatas)
        added = 0
        for d_i, (txt, meta) in enumerate(zip(texts, metadatas)):
            for c_i, ch in enumerate(chunk_text(txt, chunk_size, overlap)):
                m = {**meta, "doc_index": d_i, "chunk_index": c_i}
                self.records.append({"id": len(self.records), "text": ch, "metadata": m, "tokens": self._tokenize(ch), "embedding": self.embed_fn(ch) if self.embed_fn else None})
                added += 1
        self._rebuild_stats()
        return added

    def add_file(self, filepath, chunk_size=400, overlap=60, extra_metadata=None):
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")
        ext = os.path.splitext(filepath)[1].lower()
        meta = {"source": os.path.basename(filepath), "path": filepath, **(extra_metadata or {})}
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            raw = f.read()
        if ext == ".md":
            secs = chunk_markdown(raw, chunk_size)
            return self.add_texts([s["text"] for s in secs], [{**meta, "section": s["section"]} for s in secs], chunk_size + 200, overlap)
        if ext == ".csv":
            rows = list(csv.DictReader(raw.splitlines()))
            return self.add_texts([", ".join(f"{k}: {v}" for k, v in r.items()) for r in rows], [{**meta, "row": i} for i in range(len(rows))], chunk_size, overlap)
        if ext == ".json":
            data = json.loads(raw)
            items = data if isinstance(data, list) else [data]
            return self.add_texts([json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x for x in items], meta, chunk_size, overlap)
        return self.add_texts(raw, meta, chunk_size, overlap)

    def add_directory(self, folder, exts=(".txt", ".md", ".csv", ".json"), chunk_size=400, overlap=60):
        return sum(self.add_file(os.path.join(r, fn), chunk_size, overlap) for r, _, fs in os.walk(folder) for fn in sorted(fs) if fn.lower().endswith(exts))

    def _rebuild_stats(self):
        n = len(self.records)
        if not n:
            self._idf, self._avgdl = {}, 0.0
            return
        df = Counter(t for r in self.records for t in set(r["tokens"]))
        self._avgdl = sum(len(r["tokens"]) for r in self.records) / n
        self._idf = {t: math.log((n - f + 0.5) / (f + 0.5) + 1.0) for t, f in df.items()}

    def _scores(self, query, q_toks):
        bm25, vec, avgdl = {}, {}, self._avgdl or 1.0
        q_c = Counter(q_toks)
        q_v = {t: (c / (len(q_toks) or 1)) * self._idf.get(t, 1.0) for t, c in q_c.items()}
        q_n = math.sqrt(sum(v * v for v in q_v.values())) or 1.0
        q_emb = self.embed_fn(query) if self.embed_fn else None
        qe_n = math.sqrt(sum(v * v for v in q_emb)) or 1.0 if q_emb else 1.0
        for r in self.records:
            toks, tf = r["tokens"], Counter(r["tokens"])
            dl = len(toks) or 1
            bm25[r["id"]] = sum(self._idf.get(t, 0.0) * ((tf[t] * 2.5) / (tf[t] + 1.5 * (0.25 + 0.75 * (dl / avgdl)))) for t in q_toks if t in tf)
            if q_emb and r["embedding"]:
                de_n = math.sqrt(sum(v * v for v in r["embedding"])) or 1.0
                vec[r["id"]] = sum(a * b for a, b in zip(q_emb, r["embedding"])) / (qe_n * de_n)
            else:
                dc = Counter(toks)
                dv = {t: (c / dl) * self._idf.get(t, 1.0) for t, c in dc.items()}
                dn = math.sqrt(sum(v * v for v in dv.values())) or 1.0
                vec[r["id"]] = sum(q_v[t] * dv[t] for t in (set(q_v) & set(dv))) / (q_n * dn)
        return bm25, vec

    def search(self, query, top_k=3, mode="hybrid", where=None, min_score=0.0):
        if not self.records:
            return []
        q_toks = self._tokenize(query)
        bm25, vec = self._scores(query, q_toks)
        cids = [r["id"] for r in self.records if not where or all(r["metadata"].get(k) == v for k, v in where.items())]
        if not cids:
            return []
        if mode in ("bm25", "vector"):
            final = {i: (bm25[i] if mode == "bm25" else vec[i]) for i in cids}
        else:
            br = {i: rk + 1 for rk, i in enumerate(sorted(cids, key=lambda x: bm25[x], reverse=True))}
            vr = {i: rk + 1 for rk, i in enumerate(sorted(cids, key=lambda x: vec[x], reverse=True))}
            mb = max((bm25[i] for i in cids), default=1.0) or 1.0
            final = {i: (0.0 if bm25[i] == 0 and vec[i] == 0 else round(0.7 * (0.5 * (bm25[i] / mb) + 0.5 * vec[i]) + 0.3 * (30 / (60 + br[i]) + 30 / (60 + vr[i])), 4)) for i in cids}
        return [{"id": i, "score": round(final[i], 4), "text": self.records[i]["text"], "metadata": self.records[i]["metadata"]} for i in sorted(cids, key=lambda x: final[x], reverse=True) if round(final[i], 4) >= min_score][:top_k]

    def build_prompt(self, query, top_k=3, mode="hybrid", where=None, system_instruction=None):
        hits = self.search(query, top_k, mode, where)
        inst = system_instruction or "Answer the user question using ONLY the context below. Cite sources like [Source 1]."
        ctx = "No relevant documents found." if not hits else "\n\n".join(f"[Source {idx} | {h['metadata'].get('source', f'Doc #{h[\"id\"]}')} | score={h['score']}]: {h['text']}" for idx, h in enumerate(hits, 1))
        return f"{inst}\n\n### Retrieved Context:\n{ctx}\n\n### User Question:\n{query}\n\n### Grounded Answer:\n"

    def save(self, filepath):
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.records, f, ensure_ascii=False, indent=2)
        return filepath

    @classmethod
    def load(cls, filepath, embed_fn=None):
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        store = cls(embed_fn=embed_fn)
        store.records = data
        store._rebuild_stats()
        return store

    def __len__(self):
        return len(self.records)

def quick_rag(documents, query, top_k=3, chunk_size=400):
    s = VectorStore()
    s.add_texts(documents, chunk_size=chunk_size)
    return s.build_prompt(query, top_k=top_k)
