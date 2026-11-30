import pandas as pd

# Load dataset (since data_cleaning.py is inside the 'archive' folder)
df = pd.read_csv("archive/netflix_titles.csv")

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Missing values report
print("\nMISSING VALUES REPORT:")
missing_values = df.isnull().sum()

for column, count in missing_values.items():
    if count > 0:
        print(column, ":", count)

# --- Next steps to continue cleaning ---

# 1. Drop exact duplicate rows if any exist
df = df.drop_duplicates()

# 2. Fill missing text fields just like in harish_intern.py
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# 3. Clean whitespace and parse date_added
df["type"] = df["type"].str.strip()
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")

# 4. Verify remaining missing values and save cleaned CSV
print("\nREMAINING MISSING VALUES:")
print(df.isnull().sum())

df.to_csv("archive/cleaned_netflix_titles.csv", index=False)
print("\nSaved cleaned dataset to archive/cleaned_netflix_titles.csv")