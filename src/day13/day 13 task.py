#Task 1
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


df = pd.read_csv("housing.csv")

plt.figure(figsize=(8,5))
sns.histplot(df["Price"], kde=True)
plt.title("Distribution of Housing Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()


skewness = df["Price"].skew()
kurtosis = df["Price"].kurt()

print("Skewness of Price:", skewness)
print("Kurtosis of Price:", kurtosis)

df["Price_log"] = np.log(df["Price"])

plt.figure(figsize=(8,5))
sns.countplot(x=df["City"])
plt.title("Count of Houses by City")
plt.xticks(rotation=45)
plt.show()


#Task 2
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("housing_size_price.csv")


plt.figure(figsize=(8,5))
sns.scatterplot(x=df["SquareFoot"], y=df["Price"])
plt.title("SquareFoot vs Price")
plt.xlabel("SquareFoot")
plt.ylabel("Price")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x=df["LocationType"], y=df["Price"])
plt.title("LocationType vs Price")
plt.xticks(rotation=45)
plt.show()

print("\n===== SAMPLE INSIGHTS =====")
print("1. Price is increasing with square foot & location Type(positive correlation)")
print("2. LocatiionType Urban shows higher low price range.")

#Task 3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('housing_size_price.csv')
sns.set(style='whitegrid')

#Correlation
correlation = df.corr(numeric_only=True)
sns.heatmap(correlation, annot =True, cmap='coolwarm')
plt.show()

# Box-Plot 
sns.boxplot(df['Price'])
plt.show()

corr_matrix = df.corr(numeric_only=True)
print("\nCorrelation Matrix:")
print(corr_matrix)
print("\n Numerical Summary")
print(df.describe())
 
