from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import math

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = [
    "I love programming",
    "I enjoy coding",
    "The weather is sunny"
]

embeddings = model.encode(sentences)

for i in range(1, len(sentences)):

    similarity = model.similarity(embeddings[0], embeddings[i]).item()
    angle = math.degrees(math.acos(similarity))
    print("Sentence: ", sentences[i])
    print("Similarity: ", round(similarity, 2))
    print("Angle: ", round(angle, 2))

points = PCA(n_components=2).fit_transform(embeddings)

plt.scatter(points[:, 0], points[:, 1])

for i, sentence in enumerate(sentences):
    plt.annotate(sentence, points[i])

plt.title("Text Embeddings")
plt.show()
