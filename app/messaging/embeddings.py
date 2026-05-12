from sentence_transformers import SentenceTransformer


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def generate_embedding(message: str):

    embedding = model.encode(message)

    return embedding.tolist()