import pandas as pd
import matplotlib.pyplot as plt
data={"Day":[1,2,3,4,5],"Temperature":[30,None,25,-5,28]}
df = pd.DataFrame(data)
df["Temperature"].fillna(df["Temperature"].mean(),inplace=True)
plt.plot(df["Day"],df["Temperature"],marker='o',color='orange')
plt.xlabel("Day")
plt.ylabel("Temperature")
plt.title("Temperature Over Days")
plt.grid(True)
plt.show()