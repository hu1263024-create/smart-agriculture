
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Starter agriculture knowledge base.
# You can expand this with verified agricultural documents.

KNOWLEDGE_BASE = [
    "Rice grows well in warm climates and generally requires abundant water.",
    "Wheat grows best in cool weather during its growing season.",
    "Cotton requires warm temperatures and well-drained soil.",
    "Maize requires nitrogen, phosphorus, potassium and adequate moisture.",
    "Chickpea is a pulse crop that can tolerate relatively dry conditions.",
    "Soil pH affects nutrient availability and crop growth.",
    "Nitrogen supports leaf and vegetative growth.",
    "Phosphorus supports root development and flowering.",
    "Potassium helps plants regulate water and improve stress tolerance.",
    "Excessive irrigation can cause waterlogging and root damage.",
    "Crop rotation can help improve soil health and manage pests.",
    "Plant diseases should be confirmed before applying pesticides."
]

class AgricultureRAG:

    def __init__(self):
        self.encoder = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        embeddings = self.encoder.encode(
            KNOWLEDGE_BASE,
            convert_to_numpy=True
        ).astype("float32")

        faiss.normalize_L2(embeddings)

        self.index = faiss.IndexFlatIP(
            embeddings.shape[1]
        )

        self.index.add(embeddings)

    def retrieve(self, question, top_k=3):

        query_embedding = self.encoder.encode(
            [question],
            convert_to_numpy=True
        ).astype("float32")

        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(
            query_embedding,
            min(top_k, len(KNOWLEDGE_BASE))
        )

        results = []

        for index in indices[0]:
            if index >= 0:
                results.append(KNOWLEDGE_BASE[index])

        return results

    def get_context(self, question):

        results = self.retrieve(question)

        return "\n".join(results)
