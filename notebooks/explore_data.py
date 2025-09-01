import pandas as pd
from pathlib import Path

# Go up one level (from notebooks/ to project root)
script_dir = Path(__file__).resolve().parent
project_root = script_dir.parent
p = project_root / "data"

print("Looking for CSVs in:", p.resolve())
files = list(p.glob("*.csv"))
print("Found files:", [f.name for f in files])

for f in sorted(files):
    print('FILE:', f.name)
    df = pd.read_csv(f)
    print(df.head(3).to_string())
    print('\n' + '-'*50 + '\n')
