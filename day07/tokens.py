import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

text = "Generative AI is changing the world."

tokens = encoding.encode(text)

print("Text:", text)
print("Token IDs:", tokens)
print("Total Tokens:", len(tokens))

print("\nIndividual Tokens:")

for token in tokens:
    print(token, "->", encoding.decode([token]))