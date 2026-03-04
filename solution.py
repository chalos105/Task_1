import pandas as pd


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    empty_df = pd.DataFrame([])

    def valid_label(label):
        if not isinstance(label, str) or not label: return False

        for char in label:
            if not (char.isalpha() or char == '_'): return False

        return True

    if not valid_label(new_column): return empty_df

    for char in role:
        if not (char.isalpha() or char == '_' or char.isspace() or char in "+-*"): return empty_df

    columns = role.replace('+', ' ').replace('-', ' ').replace('*', ' ')

    for column in columns.split():
        if not valid_label(column):
            return empty_df
        if column not in df.columns:
            return empty_df

    result_df = df.copy()
    result_df[new_column] = result_df.eval(role)
    return result_df
