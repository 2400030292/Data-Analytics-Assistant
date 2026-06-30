import pandas as pd

def get_descriptive_stats(df):
    """Returns basic descriptive statistics of the dataframe."""
    return df.describe()

def get_correlation_matrix(df):
    """Returns the correlation matrix for numeric columns."""
    numeric_df = df.select_dtypes(include=['number'])
    if not numeric_df.empty:
        return numeric_df.corr()
    return None
