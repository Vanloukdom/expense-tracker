from datetime import datetime

def validate_date(date_str: str) -> str:
    # lève une erreur si format invalide
    datetime.strptime(date_str, "%Y-%m-%d")
    return date_str

def validate_amount(amount_str: str) -> float:
    amount = float(amount_str)
    if amount < 0:
        raise ValueError("Le montant doit être positif.")
    return amount