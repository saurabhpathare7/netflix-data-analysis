import pandas as pd

def clean_data(df):
    # Convert date
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

    # Fill missing values
    df['director'].fillna('Unknown', inplace=True)
    df['cast'].fillna('Unknown', inplace=True)
    df['country'].fillna('Unknown', inplace=True)

    # Extract year & month
    df['year_added'] = df['date_added'].dt.year
    df['month_added'] = df['date_added'].dt.month

    return df