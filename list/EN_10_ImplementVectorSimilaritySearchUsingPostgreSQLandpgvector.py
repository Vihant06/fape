import psycopg2
from sentence_transformers import SentenceTransformer
from pgvector.psycopg2 import register_vector

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

conn = psycopg2.connect(
    dbname="postgres", user="postgres",
    password="postgres", host="localhost"
)

cur = conn.cursor()

cur.execute("CREATE EXTENSION IF NOT EXISTS vector")
register_vector(conn)

cur.execute("""
CREATE TABLE IF NOT EXISTS documents
(content TEXT, embedding VECTOR(384))
""")

cur.execute("TRUNCATE TABLE documents")

sentences = [
    "I love coding",
    "I love programming",
    "I love Python"
]

for sentence in sentences:
    cur.execute("INSERT INTO documents VALUES (%s, %s)",
                (sentence, model.encode(sentence)))

query = input("Enter query: ")

cur.execute("""
SELECT content, 1 - (embedding <=> %s) AS score
FROM documents ORDER BY score DESC
""", (model.encode(query),))

for sentence, score in cur.fetchall():
    print(sentence, round(score, 2))

conn.commit()
cur.close()
conn.close()
