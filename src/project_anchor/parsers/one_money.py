from pathlib import Path

import pandas as pd

from project_anchor.schemas import CANONICAL_COLUMNS

RAW_REQUIRED_COLUMNS = [
    "ДАТА",
    "СУММА",
    "ТИП",
]


def parse_one_money_csv(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)

    missing = set(RAW_REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    rename_map = {
        "ДАТА": "date",
        "СУММА": "amount",
        "ТИП": "transaction_type",
        "КАТЕГОРИЯ": "category_raw",
        "СЧЕТ": "account",
        "КОММЕНТАРИЙ": "description",
        "ВАЛЮТА": "currency",
    }
    df = df.rename(columns=rename_map)

    for column in CANONICAL_COLUMNS:
        if column not in df.columns:
            df[column] = None

    df["category_norm"] = df["category_raw"]
    df["source"] = "one_money"

    return df[CANONICAL_COLUMNS]
