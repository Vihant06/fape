from transformers import pipeline
from langchain_core.tools import tool


@tool
def square(n: int):
    """Calculate square."""
    return n * n


n = input("Enter Number: ")

permission = input("Permission to the Square tool (yes/no): ")

if permission.lower() == "yes":
    result = square.invoke({"n": n})
    print("Result: ", result)
else:
    print("Permission denied. Tool execution blocked.")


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
