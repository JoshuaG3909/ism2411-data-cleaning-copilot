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
    raw_df.columns = df.columns.str.lower().str.replace(' ', '_')
    return raw_df

