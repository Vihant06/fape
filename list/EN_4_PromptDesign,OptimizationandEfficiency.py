from transformers import pipeline
import time

model = pipeline("text-generation",
                 model="HuggingFaceTB/SmolLM2-1.7B-Instruct", device=0)

simple_prompt = """find square root of 100 is equals to what ?"""

optimized_prompt = """
if square root of 1 is (1^(1/2)) which is equals to 1
if square root of 81 is (81^(1/2)) which is equals to 9
find value of square root of 100 
Show as: 1. Number
2. Method
3. Calculation
4. Final Answer
"""

prompts = [simple_prompt, optimized_prompt]
for prompt in prompts:
    start = time.time()

    response = model([{"role": "user", "content": prompt}],
                     max_new_tokens=100, do_sample=False, return_full_text=False)[0]["generated_text"]
    stop = time.time()
    print("Prompt: ", prompt)
    print("Response: ", response)
    print("Words: ", len(response.split()))
    print("Tokens: ", len(model.tokenizer.encode(response)))
    print("Total Time: ", round(stop - start, 2), "s")
