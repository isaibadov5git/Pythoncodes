import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

data = pd.read_csv("my_data1.csv", sep=';' ,decimal=',')
data_mod = data.copy()
data_mod=data_mod.dropna(axis=1)

#print(data_mod)

data_long = data_mod[["MATH", "PHYSICS", "CHEMSITRY"]].melt(var_name="Subject", value_name="Score")
data_long["Score"] = pd.to_numeric(data_long["Score"], errors="coerce")
print(data_long)

plt.figure(figsize=(12,4))
plt.subplot(2,2,1)
sns.boxplot(x="Subject", y="Score", data=data_long)
plt.title("Score Distributions by Subject")

plt.subplot(2,2,2)
sns.violinplot(x="Subject", y="Score", data=data_long)
plt.title("Score Distributions by Subject")

plt.subplot(2,2,3)
sns.scatterplot(x = "CHEMSITRY", y = "PHYSICS", data=data_mod)
plt.show()
print(np.arange(1,100))
