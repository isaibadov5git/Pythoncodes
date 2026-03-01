import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
url = 'https://codefinity-content-media-v2.s3.eu-west-1.amazonaws.com/courses/47339f29-4722-4e72-a0d4-6112c70ff738/countries_data.csv'
# Loading the dataset with the countries data
countries_df = pd.read_csv(url, index_col=0)
# Creating a correlation matrix with all numeric variables
correlation_matrix = countries_df.corr(numeric_only=True)
# Creating a heatmap based on the correlation matrix
sns.heatmap(correlation_matrix)
plt.show()
print(correlation_matrix)