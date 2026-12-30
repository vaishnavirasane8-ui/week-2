import os
import tiktoken

required_files = [
    "tiny_tokenizer.py",
    "tokens.py",
    "texts.py",
    "compare.py",
    "window.py",
    "check_day07.py",
    "token-report.md"
]

print("DAY 07 PROJECT CHECK")
print("-" * 30)

all_ok = True

for file in required_files:
    if os.path.exists(file):
        print(f"[PASS] {file} exists")
    else:
        print(f"[FAIL] {file} missing")
        all_ok = False

try:
    encoding = tiktoken.get_encoding("cl100k_base")
    print("[PASS] tiktoken is installed")
except Exception as error:
    print("[FAIL] tiktoken error:", error)
    all_ok = False

print("-" * 30)

if all_ok:
    print("DAY 07 COMPLETED SUCCESSFULLY!")
else:
    print("PLEASE CHECK MISSING FILES.")