import polars as pl


def load_data(file_path):
    try:
        df = pl.read_csv(file_path)
        return df
    except Exception as e:
        print(f"Error loading file: {e}")
        exit(1)
