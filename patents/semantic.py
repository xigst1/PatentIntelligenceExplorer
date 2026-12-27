"""Local MiniLM mean pooling, versioned document cache and exact cosine ranking."""

import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np

from patents.retrieval import Hit

MODEL = "sentence-transformers/all-MiniLM-L6-v2"
REVISION = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"
LIMIT = 256


def normalize(matrix):
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    if not np.isfinite(norms).all() or (norms == 0).any():
        raise ValueError("Expected finite nonzero vectors")
    return matrix / norms


class MiniLM:
    identity = f"{MODEL}@{REVISION}:onnx/model.onnx:mean:{LIMIT}:v1"
    dimensions = 384

    def __init__(self):
        import onnxruntime as ort
        from huggingface_hub import hf_hub_download
        from tokenizers import Tokenizer

        def asset(name):
            return hf_hub_download(MODEL, name, revision=REVISION)

        self.tokenizer = Tokenizer.from_file(asset("tokenizer.json"))
        self.tokenizer.padding = None
        self.tokenizer.truncation = None
        self.tokenizer = self.tokenizer.compile()
        self.session = ort.InferenceSession(asset("onnx/model.onnx"),
                                            providers=["CPUExecutionProvider"])

    def encode(self, texts):
        vectors, lengths = [], []
        for start in range(0, len(texts), 8):
            tokens = self.tokenizer.encode_batch(texts[start:start + 8])
            lengths.extend(len(t.ids) for t in tokens)
            size = min(LIMIT, max(len(t.ids) for t in tokens))
            ids = np.zeros((len(tokens), size), dtype=np.int64)
            mask = np.zeros_like(ids)
            for row, token in enumerate(tokens):
                sequence = token.ids
                if len(sequence) > LIMIT:
                    sequence = sequence[:LIMIT-1] + sequence[-1:]  # retain [SEP]
                ids[row, :len(sequence)] = sequence
                mask[row, :len(sequence)] = 1
            states = self.session.run(None, dict(input_ids=ids, attention_mask=mask,
                                                token_type_ids=np.zeros_like(ids)))[0]
            vectors.append(((states * mask[:, :, None]).sum(axis=1) /
                            mask.sum(axis=1, keepdims=True)).astype(np.float32))
        return normalize(np.vstack(vectors)), np.asarray(lengths)


class DenseIndex:
    def __init__(self, documents, encoder, cache_dir: Path):
        self.encoder = encoder
        self.docs = sorted(documents, key=lambda d: d.publication_id)
        ids = [d.publication_id for d in self.docs]
        if not ids or len(set(ids)) != len(ids):
            raise ValueError("Expected distinct, nonempty document collection")
        texts = [d.text for d in self.docs]
        key = hashlib.sha256(json.dumps([encoder.identity, ids, texts]).encode()).hexdigest()
        cache_dir.mkdir(parents=True, exist_ok=True)
        self.path = cache_dir / f"{key}.npz"
        self.cached = self.path.exists()
        if self.cached:
            with np.load(self.path, allow_pickle=False) as data:
                if data["ids"].tolist() != ids or data["model"].item() != encoder.identity:
                    raise ValueError("Cache metadata mismatch")
                matrix, lengths = data["matrix"], data["lengths"]
        else:
            matrix, lengths = encoder.encode(texts)
        if matrix.shape != (len(ids), encoder.dimensions) or lengths.shape != (len(ids),):
            raise ValueError("Unexpected embedding or token count shape")
        self.matrix, self.lengths = normalize(matrix), lengths
        if not self.cached:
            with NamedTemporaryFile(dir=cache_dir, delete=False) as temp:
                np.savez(temp, matrix=matrix, lengths=lengths, ids=ids, model=encoder.identity)
            Path(temp.name).replace(self.path)

    def search(self, query, top_k=5, exclude=()):
        if top_k < 1:
            raise ValueError("top_k must be positive")
        if not query.strip():
            return []
        vector, _ = self.encoder.encode([query])
        scores = self.matrix @ normalize(vector)[0]
        excluded = set(exclude)
        order = sorted((i for i, d in enumerate(self.docs) if d.publication_id not in excluded),
                       key=lambda i: (-scores[i], self.docs[i].publication_id))
        return [Hit(self.docs[i].publication_id, self.docs[i].title, float(scores[i]), rank, "dense")
                for rank, i in enumerate(order[:top_k], 1)]
