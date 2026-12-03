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


query = "What is the total cost of 6 books costing Rs. 40 each?"

# 1. Few-Shot Prompting
few_shot = f"""
Question: 3 pens cost Rs. 10 each. Find total cost.
Answer: Rs. 30

Question: 5 bags cost Rs. 100 each. Find total cost.
Answer: Rs. 500

Question: {query}
Answer:
"""

# 2. Structured Reasoning
structured = f"""
Question: {query}

Solve using the following structure:
1. Identify given values.
2. Identify the formula.
3. Perform calculation.
4. Provide final answer.
"""

print("Few-Shot Prompting:", generate(few_shot))
print("\nStructured Reasoning:", generate(structured))
