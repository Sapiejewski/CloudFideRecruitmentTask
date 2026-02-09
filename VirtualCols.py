import pandas as pd
import re


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()

    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pd.DataFrame()

    for col in df.columns:
        if not re.fullmatch(r'[a-zA-Z_]+', str(col)):
            return pd.DataFrame()

    tokens = re.split(r'\s*([+\-*])\s*', role.strip())

    if len(tokens) < 3 or len(tokens) % 2 == 0:
        return pd.DataFrame()

    columns = [tokens[i].strip() for i in range(0, len(tokens), 2)]
    operators = [tokens[i] for i in range(1, len(tokens), 2)]

    for col in columns:
        if not re.fullmatch(r'[a-zA-Z_]+', col):
            return pd.DataFrame()
        if col not in df.columns:
            return pd.DataFrame()
        if not pd.api.types.is_numeric_dtype(df[col]):
            return pd.DataFrame()

    for op in operators:
        if op not in ('+', '-', '*'):
            return pd.DataFrame()

    result_df = df.copy()
    try:
        result_df[new_column] = result_df.eval(role)
    except Exception:
        return pd.DataFrame()

    return result_df