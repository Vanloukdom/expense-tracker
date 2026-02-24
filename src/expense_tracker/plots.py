import pandas as pd
import matplotlib.pyplot as plt

def plot_expenses_by_category(df: pd.DataFrame) -> None:
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)
    summary = df.groupby("Category")["Amount"].sum()

    if summary.empty:
        print("Aucune dépense à afficher.")
        return

    summary.plot(kind="pie", autopct="%1.1f%%", figsize=(8, 8), title="Expenses by Category")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

def plot_monthly_trends(df: pd.DataFrame) -> None:
    if df.empty:
        print("Aucune dépense à afficher.")
        return

    df = df.copy()
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    df = df.dropna(subset=["Date"])
    if df.empty:
        print("Dates invalides: rien à afficher.")
        return

    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    monthly_summary = df.groupby("Month")["Amount"].sum()

    monthly_summary.plot(kind="bar", figsize=(10, 6), title="Monthly Expense Trends")
    plt.xlabel("Month")
    plt.ylabel("Total Expenses")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()