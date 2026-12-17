
import pandas as pd

# Load dataset
df = pd.read_csv("Titanic-Dataset.csv")

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df["Cabin"] = df["Cabin"].fillna("Unknown")

# Standardize column names
df.columns = df.columns.str.strip().str.lower()

# Handle outliers using IQR capping
for column in ["age", "fare"]:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    df[column] = df[column].clip(lower, upper)

# Save cleaned dataset
df.to_csv("clean_data.csv", index=False)

print("Data cleaning completed successfully!")
