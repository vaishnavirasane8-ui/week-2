def detect_script(text):
    devanagari_count = 0
    english_count = 0

    for char in text:
        if "\u0900" <= char <= "\u097F":
            devanagari_count += 1
        elif char.isascii() and char.isalpha():
            english_count += 1

    total = devanagari_count + english_count

    if total == 0:
        script = "none"
        percentage = 0
    elif devanagari_count == 0:
        script = "english"
        percentage = 0
    elif english_count == 0:
        script = "devanagari"
        percentage = 100
    else:
        script = "mixed"
        percentage = round((devanagari_count / total) * 100)

    return {
        "script": script,
        "devanagari_percent": percentage
    }


if __name__ == "__main__":
    samples = [
        "मला blue shirt हवा",
        "Hello World",
        "नमस्कार मित्रांनो",
        "12345"
    ]

    for message in samples:
        print(message, "=>", detect_script(message))
