from datasets import load_dataset

dataset = load_dataset('nyu-mll/glue', 'mrpc', split = 'train')

print(f'total de exemplos:{len(dataset)}')
print(f'colunas: {dataset.column_names}')

for i in range(5):
    print(f"[{i}] {dataset[i]}")