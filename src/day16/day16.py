#Task 1
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

np.random.seed(42)

heights = np.random.normal(loc=170, scale=10, size=1000)

income = np.random.exponential(scale=50000, size=1000)

scores = 100 - np.random.exponential(scale=10, size=1000)

heights = pd.Series(heights)
income = pd.Series(income)
scores = pd.Series(scores)

plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
sns.histplot(heights, kde=True)
plt.title("Normal Distribution (Heights)")

plt.subplot(1,3,2)
sns.histplot(income, kde=True)
plt.title("Right-Skewed (Income)")

plt.subplot(1,3,3)
sns.histplot(scores, kde=True)
plt.title("Left-Skewed (Easy Exam Scores)")

plt.tight_layout()
plt.show()

print("Heights:")
print("Mean:", heights.mean())
print("Median:", heights.median())
print()

print("Income:")
print("Mean:", income.mean())
print("Median:", income.median())
print()

print("Scores:")
print("Mean:", scores.mean())
print("Median:", scores.median())

































#Task 2
import pandas as pd
import numpy as np

np.random.seed(42)

data = np.random.normal(loc=50, scale=10, size=1000)

data = np.append(data, [150, -20, 200])

df = pd.DataFrame(data, columns=["value"])

mu = df["value"].mean()
sigma = df["value"].std()

print("Mean (μ):", mu)
print("Standard Deviation (σ):", sigma)

df["z_score"] = (df["value"] - mu) / sigma

outliers = df[np.abs(df["z_score"]) > 3]

print("\nStatistical Outliers (|Z| > 3):")
print(outliers)

print("\nTotal Outliers Found:", len(outliers))


























#Task 3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)

original_data = np.random.exponential(scale=2, size=10000)

plt.figure(figsize=(12,4))

plt.subplot(1,2,1)
sns.histplot(original_data, kde=True)
plt.title("Original Data (Right-Skewed)")

sample_means = []

for i in range(1000):
    sample = np.random.choice(original_data, size=30)
    sample_means.append(np.mean(sample))

sample_means = pd.Series(sample_means)

plt.subplot(1,2,2)
sns.histplot(sample_means, kde=True)
plt.title("Distribution of Sample Means (n=30)")

plt.tight_layout()
plt.show()

print("Original Data Mean:", np.mean(original_data))
print("Mean of Sample Means:", np.mean(sample_means))
print("Standard Deviation of Sample Means:", np.std(sample_means))

