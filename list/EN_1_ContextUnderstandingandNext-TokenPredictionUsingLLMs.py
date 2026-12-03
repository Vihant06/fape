from transformers import pipeline
import torch

model = pipeline("text-generation",
                 model="HuggingFaceTB/SmolLM2-1.7b-Instruct", device=0)

prompts = [
    "The opposite of warm is",
    "The sun rises in the",
]

for prompt in prompts:

    inputs = model.tokenizer(prompt, return_tensors="pt").to("cuda")

    with torch.no_grad():
        logits = model.model(**inputs).logits[0, -1]

    probs = torch.softmax(logits, dim=-1)
    values, indices = torch.topk(probs, 5)

    print("Prompt: ", prompt)

    for v, i in zip(values, indices):
        print(model.tokenizer.decode(i.item()), round(v.item(), 4))

    output = model([{"role": "user", "content": prompt}],
                   max_new_tokens=20,
                   do_sample=False,
                   return_full_text=False
                   )

    print("Response:", output[0]["generated_text"])
