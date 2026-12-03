from transformers import pipeline

model = pipeline(
    "text-generation",
    model="HuggingFaceTB/SmolLM2-1.7B-Instruct",
    device=0
)

prompt = """
A student wants to travel from the college entrance to the laboratory.
Route A: 200m, 5 minutes, high congestion, stairs.
Route B: 300m, 4 minutes, low congestion, accessible.
Route C: 400m, 8 minutes, medium congestion, accessible.
Use Tree-of-Thoughts reasoning:
1. Explore all three routes.
2. Evaluate distance, time, congestion and accessibility.
3. Eliminate the less suitable routes.
4. Expand the promising routes by suggesting improvements.
5. Select the best route with justification.
Perform each step and show its result.
Do not repeat the instructions.
"""

response = model(
    [{"role": "user", "content": prompt}],
    max_new_tokens=512,
    do_sample=False,
    return_full_text=False
)[0]["generated_text"]

print(response)
