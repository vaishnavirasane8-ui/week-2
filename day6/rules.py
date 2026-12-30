from messages import words, show_score

BAD_WORDS = ["free", "winner", "prize"]

def is_spam(text):
    for word in words(text):
        if word in BAD_WORDS:
            return True
    return False

if __name__ == "__main__":
    show_score("Rules", is_spam)
