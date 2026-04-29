import sys
import pandas as pd

print("arguments", sys.argv) # The user, whilst running the pipeline in CL, this will print their arguments. [0] is always the name of the file

month = int(sys.argv[1]) # The input by the user will be treated as the month

df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df['month'] = month
print(df.head())

df.to_parquet(f"output_day_{sys.argv[1]}.parquet") # saves the data frame into a parquet file

print(f'hello pipleine, month = {month}')