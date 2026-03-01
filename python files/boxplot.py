import pandas as pd
import matplotlib.pyplot as plt
url = 'https://codefinity-content-media-v2.s3.eu-west-1.amazonaws.com/courses/47339f29-4722-4e72-a0d4-6112c70ff738/weather_data.csv'
# Loading the dataset with the average yealy temperatures in Boston and Seattle
weather_df = pd.read_csv(url, index_col=0)
# Creating a box plot for the Seattle temperatures
plt.boxplot(weather_df['Seattle'])
print(sorted(weather_df['Seattle']))
plt.show()
