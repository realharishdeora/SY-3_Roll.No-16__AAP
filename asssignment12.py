import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import zscore

# Create sample dataset
data = {
    'Age': [24, 27, 22, 32, 29, 25, 100],
    'Salary': [50000, 60000, 52000, 58000, 62000, 55000, 600000]
}

df = pd.DataFrame(data)

# Display first few records
print("Dataset:")
print(df.head())

# Descriptive Statistics
print("\nDescriptive Statistics:")
print(df.describe())

print("Mean:", df['Age'].mean())
print("Median:", df['Age'].median())
print("Mode:", df['Age'].mode()[0])
print("Standard Deviation:", df['Age'].std())
print("Variance:", df['Age'].var())
print("Minimum:", df['Age'].min())
print("Maximum:", df['Age'].max())

# Histogram
plt.hist(df['Age'], bins=5, edgecolor='black')
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# Box Plot
sns.boxplot(y=df['Age'])
plt.title("Box Plot of Age")
plt.show()

# Scatter Plot
plt.scatter(df['Age'], df['Salary'])
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

# Correlation Matrix
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Matrix")
plt.show()

# Handling Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

df = df.fillna(df.mean(numeric_only=True))

# Detecting Outliers using Z-score
df['Age_zscore'] = zscore(df['Age'])
df['Salary_zscore'] = zscore(df['Salary'])

print("\nDataset with Z-scores:")
print(df)

# Removing Outliers
df_cleaned = df[
    (df['Age_zscore'].abs() <= 3) &
    (df['Salary_zscore'].abs() <= 3)
]

print("\nCleaned Dataset:")
print(df_cleaned)

# Capping Outliers
def cap_values(series):
    upper = series.mean() + 3 * series.std()
    lower = series.mean() - 3 * series.std()
    return series.clip(lower, upper)

df['Age_capped'] = cap_values(df['Age'])
df['Salary_capped'] = cap_values(df['Salary'])

print("\nCapped Dataset:")
print(df[['Age_capped', 'Salary_capped']])

# Save Cleaned Dataset
df_cleaned.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")