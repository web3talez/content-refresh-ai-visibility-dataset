"""Load the public outcome table and print group counts. Python standard library."""
import csv
import json
from collections import Counter
from pathlib import Path

root=Path(__file__).resolve().parents[1]
with(root/'data/articles.csv').open(newline='')as handle:
    articles=list(csv.DictReader(handle))
print(json.dumps({'articles':len(articles),'movement_groups':dict(Counter(r['movement_group']for r in articles))},indent=2))
