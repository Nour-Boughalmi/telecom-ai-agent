# rag/pipeline.py
import os
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from pypdf import PdfReader


class RAGPipeline:
    """Pipeline RAG simple : indexation de docs + recherche sémantique."""

    COLLECTION_NAME = "telecom_docs"
    EMBED_MODEL = "all-MiniLM-L6-v2"
    CHUNK_SIZE = 800
    CHUNK_OVERLAP = 100

    def __init__(self, docs_dir=None, db_dir=None):
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.docs_dir = docs_dir or os.path.join(base, "data", "docs")
        db_path       = db_dir   or os.path.join(base, "data", "chroma")

        self.embed_fn = SentenceTransformerEmbeddingFunction(self.EMBED_MODEL)
        self.db = chromadb.PersistentClient(path=db_path)
        self.collection = self.db.get_or_create_collection(
            name=self.COLLECTION_NAME,
            embedding_function=self.embed_fn
        )

    def ingest(self) -> int:
        """Lit les fichiers du dossier docs/ et les indexe dans ChromaDB."""
        chunks, ids, metas = [], [], []
        chunk_id = 0

        for filename in os.listdir(self.docs_dir):
            filepath = os.path.join(self.docs_dir, filename)
            text = self._read_file(filepath, filename)
            if not text:
                continue

            for chunk in self._split(text):
                chunks.append(chunk)
                ids.append(f"chunk_{chunk_id}")
                metas.append({"source": filename})
                chunk_id += 1

        if chunks:
            self.collection.upsert(documents=chunks, ids=ids, metadatas=metas)

        return len(chunks)

    def _read_file(self, filepath: str, filename: str) -> str:
        if filename.endswith(".pdf"):
            reader = PdfReader(filepath)
            return "\n".join(p.extract_text() or "" for p in reader.pages)
        if filename.endswith((".txt", ".md")):
            with open(filepath, encoding="utf-8") as f:
                return f.read()
        return ""

    def _split(self, text: str) -> list:
        chunks, start = [], 0
        while start < len(text):
            end = min(start + self.CHUNK_SIZE, len(text))
            chunks.append(text[start:end].strip())
            start += self.CHUNK_SIZE - self.CHUNK_OVERLAP
        return [c for c in chunks if len(c) > 50]

    def query(self, question: str, k: int = 3) -> str:
        results = self.collection.query(query_texts=[question], n_results=k)
        docs  = results.get("documents", [[]])[0]
        metas = results.get("metadatas", [[]])[0]

        if not docs:
            return "Aucun document pertinent trouvé dans la base de connaissances."

        parts = []
        for doc, meta in zip(docs, metas):
            source = meta.get("source", "inconnu")
            parts.append(f"[Source : {source}]\n{doc}")

        return "\n\n---\n\n".join(parts)

    @property
    def doc_count(self) -> int:
        return self.collection.count()
    