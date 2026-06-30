from backend.ai.embedding import get_embedding

text = "Python Backend Engineer"

embedding = get_embedding(text)

print(len(embedding))