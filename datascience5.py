import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

HouseDF = pd.read_csv('USA_Housing.csv')

HouseDF.head()

HouseDF.info()

HouseDF.columns

sns.pairplot(HouseDF)

plt.show()
