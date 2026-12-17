import time

from datasets import load_dataset

dataset = load_dataset("allenai/c4", "en", split="train", streaming=True)
start = time.monotonic()
count = 0
for _ in dataset:
    count +=1
    if time.monotonic() - start > 10.0:
        break

elapsed = time.monotonic() - start
token_per_second = count / elapsed
print(f"Exemplos processados: {count} em {elapsed:.2f}s ({count / elapsed:.1f} ex/s)")