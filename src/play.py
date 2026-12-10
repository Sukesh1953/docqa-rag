from src.chunking import chunk_text

text = "abcdefghijklmnopqrstuvwxy"

for number, chunk in enumerate(chunk_text(text, 10, 3), start=1):
    print(f"chunk {number}: {chunk}")