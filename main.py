from data_cleaner import *

df = load_file("students.csv")

print("Shape:", get_shape(df))
print("\nNull info:\n", get_null_info(df))
print("\nStats:\n", get_numeric_stats(df))
print("\nTop values:\n", get_top_values(df))

df = clean_data(df)
print("\nCleaned:\n", df.head())