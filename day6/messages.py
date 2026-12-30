# Example messages for Day 6. They are invented. Don't change this file.

# Example messages for Day 6

SPAM = [
    "You are a winner claim your prize now",
    "Free recharge click this link now",
    "Your account is blocked click to verify",
    "Claim your free gift today only",
    "Verify your bank account now or it is blocked",
    "Lucky winner click here for your prize",
]

NORMAL = [
    "Are you free for lunch today",
    "The meeting is at ten in the office",
    "Please send the report today",
    "Your order is ready at the shop",
    "Can you call me after the meeting",
    "I am free after ten",
]

TEST = [
    ("Claim your prize", True),
    ("Your bank account is blocked verify it", True),
    ("Click this link to verify", True),
    ("You are a lucky winner", True),
    ("I am free for the meeting today", False),
    ("Please send me the prize list for the office", False),
    ("Can you send your order today", False),
    ("Your account report is ready now", False),
]

def words(text):
    return text.lower().split()

def show_score(name, decide):
    right = 0
    for text, truth in TEST:
        answer = decide(text)
        mark = "ok   " if answer == truth else "WRONG"
        right += answer == truth
        print(f"{mark} {'spam  ' if answer else 'normal'}  {text}")
    print(f"{name}: {right} of {len(TEST)} right")
