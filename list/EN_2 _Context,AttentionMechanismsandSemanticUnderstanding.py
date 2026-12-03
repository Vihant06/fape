import torch
from transformers import AutoTokenizer, AutoModel

name = "google-bert/bert-base-uncased"

tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModel.from_pretrained(name, attn_implementation="eager")

sentences = [
    "I deposited money in the bank",
    "I sat near the river bank"
]

embeddings = []

for sentence in sentences:
    inputs = tokenizer(sentence, return_tensors="pt")

    with torch.no_grad():
        output = model(**inputs, output_attentions=True)

    tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])
    index = tokens.index("bank")

    attention = output.attentions[-1][0, :, index].mean(dim=0)
    embeddings.append(output.last_hidden_state[0, index])

    print("Context:", sentence)
    print("Tokens:", tokens)
    print("Attention:", attention)

similarity = torch.cosine_similarity(embeddings[0], embeddings[1], dim=0)
print("Similarity:", similarity.item())
