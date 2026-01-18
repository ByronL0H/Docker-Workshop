import sys
import pandas as pd
print("arguments", sys.argv)

month = int(sys.argv[1])
print(f"Running pipeline for month={month}")

df = pd.DataFrame({"Day": [1, 2], "Number of Passanger": [3, 4], "Month":month})
print(df.head())

df.to_parquet(f"output_day_{sys.argv[1]}.parquet")