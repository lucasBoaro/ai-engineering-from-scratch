import os

from datasets import load_dataset

dataset = load_dataset("nyu-mll/glue", "mrpc", split="train")

parquet_file = "mrpc_train.parquet"
csv_file = "mrpc_train.csv"

dataset.to_parquet(parquet_file)
dataset.to_csv(csv_file, index=False)

parquet_size = os.path.getsize(parquet_file)
csv_size = os.path.getsize(csv_file)
reduction = (1 - parquet_size / csv_size) * 100

print(f"CSV:     {csv_size / 1024:.2f} KB")
print(f"Parquet: {parquet_size / 1024:.2f} KB")
print(f"Diferença: {reduction:.1f}% menor em Parquet")