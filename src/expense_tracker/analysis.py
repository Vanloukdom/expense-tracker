import pandas as pd
from pathlib import Path
from .storage import ensure_csv_exists, DEFAULT_HEADERS

def load_expenses(csv_path: str | Path) -> pd.DataFrame:
    csv_path = ensure_csv_exists(csv_path)

    # Lire sans header : tes lignes sont des données
    df = pd.read_csv(csv_path, header=None, names=DEFAULT_HEADERS)

    # Nettoyage des colonnes (au cas où)
    df.columns = [c.strip() for c in df.columns]
    return df

def summarize_expenses(df: pd.DataFrame) -> pd.Series:
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)
    summary = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
    return summary