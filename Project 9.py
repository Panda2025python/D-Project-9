import pandas as pd
import matplotlib.pyplot as plt

df_july = pd.DataFrame({'Day': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],'New Births': [12, 15, 11, 9, 1, 9, 21]})

plt.figure()
plt.bar(df_july['Day'], df_july['New Births'], color='skyblue', width=0.5, edgecolor='black')
plt.title('July Birth Rate')
plt.show()

df_august = pd.DataFrame({'Day': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],'New Births': [17, 5, 2, 11, 1, 8, 29]})

plt.figure()
plt.bar(df_august['Day'], df_august['New Births'], color='salmon', width=0.5, edgecolor='black')
plt.title('August Birth Rate')
plt.show()

df_compare = pd.merge(df_july, df_august, on='Day', suffixes=('_July', '_August'))
df_compare.plot(x='Day', y=['New Births_July', 'New Births_August'], kind='bar', width=0.6)
plt.title('Birth Rate Comparison')
plt.legend(['July', 'August'])
plt.show()