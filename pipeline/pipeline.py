import sys
import pandas as pd

df = pd.DataFrame({'a': [1, 2], 'b': [3, 4]})
month = int(sys.argv[1])
print('hello from pipeline/pipeline.py', file=sys.stderr)
print(df.head(), file=sys.stderr)

df1 = pd.DataFrame({'month': [month]})
print('hello from pipeline/pipeline.py', file=sys.stderr)
print(df1.head(), file=sys.stderr)

df.to_parquet(f"output_{month}.parquet")