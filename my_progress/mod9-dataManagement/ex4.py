from datasets import load_dataset

dataset = load_dataset("nyu-mll/glue", "mrpc", split="train")

total = len(dataset)

split1 = dataset.train_test_split(test_size=0.3, seed=42)
train_ds = split1["train"]
split2 = split1["test"].train_test_split(test_size=0.5, seed=42)
val_ds = split2["train"]
test_ds = split2["test"]

for name, part in [("train", train_ds), ("val", val_ds), ("test", test_ds)]:
    print(f"{name:5s}: {len(part):4d} exemplos ({len(part) / total * 100:.2f}%)")

print("Soma confere?", len(train_ds) + len(val_ds) + len(test_ds) == total)