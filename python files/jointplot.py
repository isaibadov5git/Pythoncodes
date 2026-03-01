import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
url = 'https://codefinity-content-media-v2.s3.eu-west-1.amazonaws.com/courses/47339f29-4722-4e72-a0d4-6112c70ff738/weather_data.csv'
# Loading the dataset with the average yearly temperatures in Boston and Seattle
weather_df = pd.read_csv(url, index_col=0)
# Create a joinplot with the correct arguments
sns.jointplot(data=weather_df, x='Boston', y='Seattle', kind='reg')
plt.show()