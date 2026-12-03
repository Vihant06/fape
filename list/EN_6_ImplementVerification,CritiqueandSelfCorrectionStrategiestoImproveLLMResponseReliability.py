from transformers import pipeline

model = pipeline(
    "text-generation",
    model="HuggingFaceTB/SmolLM2-1.7B-Instruct",
    device=0
)


def generate(prompt):
    return model(
        prompt,
        max_new_tokens=100,
        do_sample=False,
        return_full_text=False
    )[0]["generated_text"]


query = "What is 15% of 240?"

# 1. Initial Answer
answer = generate(f"Answer this question: {query}")

# 2. Verification
verify = generate(f"""
Question: {query}
Answer: {answer}
Verify whether the answer is correct.
""")

# 3. Critique
critique = generate(f"""
Question: {query}
Answer: {answer}
Verification: {verify}
Identify any mistakes in the answer.
""")

# 4. Self-Correction
corrected = generate(f"""
Question: {query}
Answer: {answer}
Feedback: {critique}
Provide the corrected final answer.
""")

print("Initial Answer:", answer)
print("Verification:", verify)
print("Critique:", critique)
print("Corrected Answer:", corrected)
