import csv
from pathlib import Path

DEFAULT_HEADERS = ["Date", "Category", "Amount", "Description"]

def ensure_csv_exists(csv_path: str | Path) -> Path:
    csv_path = Path(csv_path)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    if not csv_path.exists():
        # crée un fichier vide avec en-têtes
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(DEFAULT_HEADERS)
    return csv_path

def log_expense(csv_path: str | Path, date: str, category: str, amount: float, description: str) -> None:
    csv_path = ensure_csv_exists(csv_path)
    with csv_path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])