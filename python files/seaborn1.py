import seaborn as sns
import matplotlib.pyplot as plt
# Setting the style
sns.set_style('darkgrid')
# Setting the palette
sns.set_palette('magma')
# Setting the context
sns.set_context('paper')
# Loading a built-in dataset of the Titanic passengers
titanic_df = sns.load_dataset('titanic')
sns.countplot(data=titanic_df, x='class')
plt.show()