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

from transformers import pipeline
from langchain_core.tools import tool

model = pipeline(
    "text-generation",
    model="HuggingFaceTB/SmolLM2-1.7B-Instruct",
    device=0
)

@tool
def square(n: int):
    """Calculate square."""
    return n * n

query = input("Enter query: ")

prompt = f"Extract the number from: {query}. Return only the number."

response = model(
    [{"role": "user", "content": prompt}],
    max_new_tokens=10,
    return_full_text=False,
    do_sample=False
)[0]["generated_text"]

n = int(response.strip())

print("Selected Tool: square")
print("Argument:", n)

permission = input("Approve (yes/no): ")

if permission.lower() == "yes":
    print("Result:", square.invoke({"n": n}))
else:
    print("Permission denied.")