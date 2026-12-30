import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

text = """
Generative AI is transforming technology.
Python is a popular programming language.
Tokenization helps language models process text.
"""

tokens = encoding.encode(text)

max_tokens = 10

print("Original Text:", text)
print("\nTotal Tokens:", len(tokens))
print("Maximum Token Limit:", max_tokens)

window_tokens = tokens[:max_tokens]

print("\nWindow Tokens:", window_tokens)
print("Window Token Count:", len(window_tokens))

print("\nWindow Text:")
print(encoding.decode(window_tokens))