import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
population_df = pd.read_csv('https://codefinity-content-media-v2.s3.eu-west-1.amazonaws.com/courses/47339f29-4722-4e72-a0d4-6112c70ff738/population.csv')
# Setting the label for each region and its percentage
plt.pie(population_df['Population'], labels=population_df['Region'], autopct='%1.1f%%')
plt.show()
sns.load_dataset()