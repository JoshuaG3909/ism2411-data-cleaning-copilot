# Data Cleaning Module
# The purpose is to  provide functions for loading and cleaning data using pandas.
# The goal is to facilitate data preprocessing tasks by providing reusable functions.

import pandas as pd


# Function: load_data
# Load a CSV file into a pandas DataFrame.
# What: Load data from a specified CSV file path.
# Why: To read data from a CSV file for further processing.
def load_data(file_path):
    loading_data_df = pd.read_csv(file_path)
    return loading_data_df


# Function: clean_column_names
# Standardize column names by converting them to lowercase and replacing spaces with underscores.
# What: Clean and standardize column names in a DataFrame.
# Why: To ensure consistency and ease of access to DataFrame columns.
def clean_column_names(raw_df):
    raw_df.columns = raw_df.columns.str.strip().str.lower().str.replace(' ', '_')

    text_cols = ['prodname', 'category']
    for col in text_cols:
        if col in raw_df.columns:
            raw_df[col] = raw_df[col].str.strip().str.title()
    return raw_df

# Funciton: missing_values_handler
# Handle missing values in a DataFrame by either dropping or filling them.
# What: Manage missing data in a DataFrame.
# Why: To prepare the data for analysis by addressing missing values.
def missing_values_handler(cleaned_df):
    cleaned_df = cleaned_df.copy()
    for col in cleaned_df.columns:
        if cleaned_df[col].dtype == 'object':
            cleaned_df[col] = cleaned_df[col].fillna('unknown')
        else:
            cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())
    return cleaned_df

# Function: remove_invalid_rows
# Remove rows with invalid data based on specified criteria.
# What: Clean a DataFrame by removing rows that do not meet certain validity conditions.
# Why: To ensure data quality by eliminating invalid entries.
def remove_invalid_rows(clean_df):
    clean_df = clean_df.copy()
    for col in ['qty', 'price']:
        if col in clean_df.columns:
            clean_df[col] = pd.to_numeric(clean_df[col].astype(str).str.replace('"','').str.strip(), errors='coerce')
            clean_df = clean_df[clean_df[col] >= 0]
    clean_df = clean_df.dropna(subset=['qty', 'price'])
    return clean_df
        

# Added main block to run the pipeline directly
# What: Execute the data cleaning pipeline.
# Why: To provide a convenient way to run the cleaning process.
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = remove_invalid_rows(df_clean)
    df_clean = missing_values_handler(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())



