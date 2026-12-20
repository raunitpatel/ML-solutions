import pandas as pd


def profile(df: pd.DataFrame) -> dict:
    """
    A first look at `df` as a dict with the keys
      n_rows, n_cols, missing, n_duplicate_rows, numeric, categorical
    (see the Statement for what each one holds).
    """
    n_rows,n_cols = df.shape
    missing = {col: int(df[col].isna().sum()) for col in df.columns}
    n_duplicate_rows = int(df.duplicated().sum())
    
    num_df = df.select_dtypes(include="number", exclude="bool")
    numeric = {
      col: {
          "mean": float(num_df[col].mean()),
          "std": float(num_df[col].std()),
          "min": float(num_df[col].min()),
          "max": float(num_df[col].max()),
      }
      for col in num_df.columns
    }
    
    cat_df = df.drop(columns=num_df.columns)
    categorical = {}
    for col in cat_df.columns:
        counts = cat_df[col].dropna().value_counts()
        counts = counts[counts > 0]
        if counts.empty:
            categorical[col] = {"n_unique": 0, "top": None, "top_count": 0}
        else:
            best = counts.max()
            top = min(counts[counts == best].index.tolist())
            categorical[col] = {
                "n_unique": int(len(counts)),
                "top": top,
                "top_count": int(best),
            }


    return {
        "n_rows": n_rows,
        "n_cols": n_cols,
        "missing": missing,
        "n_duplicate_rows": n_duplicate_rows,
        "numeric": numeric,
        "categorical": categorical
    }
