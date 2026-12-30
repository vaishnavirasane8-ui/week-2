
from messages import SPAM, NORMAL, words, show_score

def count_words(messages):
    counts = {}

    for message in messages:
        for word in words(message):
            counts[word] = counts.get(word, 0) + 1

    return counts


def score(text, spam_counts, normal_counts):
    total = 0

    for word in words(text):
        total = total + spam_counts.get(word, 0) - normal_counts.get(word, 0)

    return total


if __name__ == "__main__":
    spam_counts = count_words(SPAM)
    normal_counts = count_words(NORMAL)

    show_score(
        "Learned",
        lambda text: score(text, spam_counts, normal_counts) > 0
    )
