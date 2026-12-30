import tiktoken

text = "Hello, welcome to Generative AI!"

encoding = tiktoken.get_encoding("cl100k_base")

tokens = encoding.encode(text)

print("Original Text:", text)
print("Tokens:", tokens)
print("Token Count:", len(tokens))

decoded_text = encoding.decode(tokens)

print("Decoded Text:", decoded_text)