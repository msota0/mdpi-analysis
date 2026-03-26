"""
Run this locally:  python diagnose_authors.py
It prints the raw author dict for the first 3 publications so we can see
exactly what keys and nesting the affiliations use.
"""

import pandas as pd
import json

df = pd.read_pickle("um_publications_2018_2025.pkl")

print(f"Total rows: {len(df)}")
print(f"Columns: {df.columns.tolist()}\n")

for i, row in df.head(5).iterrows():
    authors = row.get("authors", [])
    print(f"=== Publication {i}: {str(row.get('title',''))[:60]} ===")
    if not isinstance(authors, list):
        print(f"  authors is type: {type(authors)}")
        continue
    print(f"  Author count: {len(authors)}")
    for j, author in enumerate(authors[:3]):   # first 3 authors only
        print(f"  Author {j+1} type: {type(author)}")
        if isinstance(author, dict):
            print(f"  Author {j+1} keys: {list(author.keys())}")
            # Print full dict as JSON for inspection
            try:
                print(f"  Author {j+1} data: {json.dumps(author, default=str, indent=4)}")
            except Exception:
                print(f"  Author {j+1} data (repr): {repr(author)}")
        else:
            print(f"  Author {j+1} repr: {repr(author)}")
    print()