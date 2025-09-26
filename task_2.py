import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset (download from Kaggle first and update path)
df = pd.read_csv(r"C:/Users/nanda/OneDrive/Documents/Pratap's Tasks/2/Sample - Superstore.csv/Sample - Superstore.csv", encoding='latin-1')

# 2. Quick look
print(df.shape)
print(df.info())
print(df.head())

# 3. Check for duplicates
print("Duplicates:", df.duplicated().sum())
df.drop_duplicates(inplace=True)

# 4. Handle missing values
print("Missing values:\n", df.isnull().sum())
# Drop rows/ fill values if needed
df = df.dropna()  # or df.fillna(...)

# 5. Convert data types
if 'Order Date' in df.columns:
    df['Order Date'] = pd.to_datetime(df['Order Date'])
if 'Ship Date' in df.columns:
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# 6. Outlier detection (using IQR for numerical columns)
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    outliers = df[(df[col] < (Q1 - 1.5 * IQR)) | (df[col] > (Q3 + 1.5 * IQR))]
    print(f"{col}: {len(outliers)} outliers")

# 7. Summary stats
print(df.describe(include='all'))

# 8. Correlation heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 9. Sales trends over time
if 'Order Date' in df.columns:
    df['YearMonth'] = df['Order Date'].dt.to_period('M')
    sales_trend = df.groupby('YearMonth')['Sales'].sum()
    sales_trend.plot(kind='line', figsize=(12, 6))
    plt.title("Monthly Sales Trend")
    plt.xlabel("Year-Month")
    plt.ylabel("Total Sales")
    plt.show()

# 10. Category-wise analysis
plt.figure(figsize=(8, 5))
sns.barplot(x='Category', y='Sales', data=df, estimator=sum, ci=None)
plt.title("Total Sales by Category")
plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(x='Category', y='Profit', data=df, estimator=sum, ci=None)
plt.title("Total Profit by Category")
plt.show()

# 11. Region-wise performance
plt.figure(figsize=(8, 5))
sns.boxplot(x='Region', y='Profit', data=df)
plt.title("Profit Distribution by Region")
plt.show()
