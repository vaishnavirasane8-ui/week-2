import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

texts = [
    "Hello World!",
    "Generative AI is amazing.",
    "Python is easy to learn.",
    "Tokenization converts text into tokens."
]

for text in texts:
    tokens = encoding.encode(text)

    print("\nOriginal Text:", text)
    print("Tokens:", tokens)
    print("Token Count:", len(tokens))