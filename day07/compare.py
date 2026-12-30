import tiktoken

text = "Generative AI helps people work smarter."

encodings = ["cl100k_base", "p50k_base"]

for encoding_name in encodings:
    encoding = tiktoken.get_encoding(encoding_name)

    tokens = encoding.encode(text)

    print("\nEncoding:", encoding_name)
    print("Text:", text)
    print("Tokens:", tokens)
    print("Token Count:", len(tokens))