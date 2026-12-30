# Checks learn.py and next_word.py. Don't change this file.
import learn
import next_word

passed = 0


def check(name, run, expected):
    global passed
    try:
        got = run()
    except Exception as error:
        got = f"{type(error).__name__}: {error}"
    if got == expected:
        passed += 1
        print(f"[x] {name}")
    else:
        print(f"[ ] {name}\n    expected {expected}\n    got      {got}")


check("count_words", lambda: learn.count_words(["Win win now", "now or never"]), {"win": 2, "now": 2, "or": 1, "never": 1})
check("score", lambda: learn.score("win lunch today", {"win": 3, "today": 1}, {"lunch": 2, "today": 1}), 1)
check("learn_pairs", lambda: next_word.learn_pairs("a cat and a dog"), {"a": ["cat", "dog"], "cat": ["and"], "and": ["a"]})
print(f"{passed} of 3 functions pass")
