import random
import sys

TEXT = """
the shop opens at nine . the shop sells tea and snacks .
the customer orders tea . the customer pays at the counter .
the owner opens the shop . the owner makes tea at nine .
the customer orders snacks and pays at nine . the owner sells snacks and tea .
"""


def learn_pairs(text):
    """Which words came after each word? {"shop": ["opens", "sells", "."], ...}"""
    pairs = {}
    all_words = text.split()
    # your part: look at each word and the word right after it
    return pairs


def write(pairs, start, length=12):
    """Start with one word and keep adding a word that followed it in the text."""
    result = [start]
    while len(result) < length and result[-1] in pairs:
        result.append(random.choice(pairs[result[-1]]))
    return " ".join(result)


if __name__ == "__main__":
    pairs = learn_pairs(TEXT)
    print("After 'customer' came:", pairs.get("customer"))
    if len(sys.argv) > 1:
        random.seed(int(sys.argv[1]))
    for _ in range(3):
        print("-", write(pairs, "the"))
