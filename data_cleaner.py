import pandas as pd

def load_file(file_path):
    if file_path.endswith('.csv'):
        return pd.read_csv(file_path)
    elif file_path.endswith('.json'):
        return pd.read_json(file_path)
    elif file_path.endswith('.txt'):
        return pd.read_csv(file_path, sep='\t')
    elif file_path.endswith('.xlsx'):
        return pd.read_excel(file_path)

def get_shape(df):
    return df.shape

def get_null_info(df):
    return df.isnull().sum()

def get_numeric_stats(df):
    return df.describe()

def get_top_values(df):
    result = {}
    for col in df.select_dtypes(include='object'):
        result[col] = df[col].value_counts().head(3)
    return result

def clean_data(df):
    df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

    df = df.drop_duplicates()

    for col in df.select_dtypes(include='number'):
        df[col] = df[col].fillna(df[col].mean())

    return df