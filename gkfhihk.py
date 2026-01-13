import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

delivery = pd.read_csv("deliveries.csv")
match = pd.read_csv("matches.csv")

df = pd.merge(delivery,match, left_on="match_id", right_on="id", how="left")

print(df.head(5))
print(df.shape)
print(df.info())
print(df.isnull().sum())

sns.heatmap(df.isnull().sum().to_frame(), annot=True)
plt.show()

df.fillna(df.select_dtypes(include="number").median(), inplace=True)

df_important = df.drop(columns=["date", "city"])

print(df_important)