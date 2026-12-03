from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = [
    "I love coding",
    "I love programming",
    "I love python"
]

query = "Python"

for sentence in sentences:
    if query.lower() in sentence.lower():
        print("Keyword search :", sentence)

embeddings = model.encode(sentences)
query_embeddings = model.encode(query)

scores = model.similarity(query_embeddings, embeddings)[0]

for i in range(len(sentences)):
    print("Semantic Search: ", sentences[i])
    print("Score: ", round(scores[i].item(), 2))

print("Best Match: ", sentences[scores.argmax().item()])
