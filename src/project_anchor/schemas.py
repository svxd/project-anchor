CANONICAL_COLUMNS = [
    "date",
    "amount",
    "transaction_type",
    "category_raw",
    "category_norm",
    "account",
    "description",
    "currency",
    "source",
]


REQUIRED_COLUMNS = [
    "date",
    "amount",
    "transaction_type",
]


def validate_required_columns(columns: list[str]) -> None:
    missing = set(REQUIRED_COLUMNS) - set(columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
