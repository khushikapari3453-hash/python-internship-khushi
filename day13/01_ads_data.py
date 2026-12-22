import sys
import os
sys.path.append(r"D:\PythonPackages")

import pandas as pd
import numpy as np

file_path=os.path.join(os.path.dirname(__file__),"ads_data.csv")

df=pd.read_csv(file_path)
print("DATA INFORMATION:")
df.info()

print("DATA DESCRIPTION:")
print(df.describe())

top5=df.groupby("campaign")["clicks"].sum().sort_values(ascending=False).head(5)
print("TOP 5 CAMPAIGN BY CLICKS:")
print(top5)

avg_cps=df["spend"].sum()/df["clicks"].sum()
print("AVERAGE CPS:",round(avg_cps,2))

df['CPC'] = np.where(df['clicks'] > 0,df['spend'] / df['clicks'],0)

df['CTR'] = (df['clicks'] / df['impressions']) * 100

df['cost_per_conversion'] = np.where(df['conversions'] > 0,df['spend'] / df['conversions'],0)

zero_conversion=df[df["conversions"]==0]

print("ROW WITH ZERO CONVERSION:")
print(zero_conversion)

df.to_csv("ads_data_updates.csv",index=False)