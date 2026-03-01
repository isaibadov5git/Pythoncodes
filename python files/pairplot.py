import seaborn as sns
import matplotlib.pyplot as plt
# Loading the dataset with data about three different iris species
iris_df = sns.load_dataset('iris')
# Setting the hue parameter to 'species'
sns.pairplot(iris_df, hue='species', height=2, aspect=0.8)
plt.show()
print(iris_df)