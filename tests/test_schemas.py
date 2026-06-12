import pytest

from src.project_anchor.schemas import validate_required_columns


def test_validate_required_columns_success() -> None:
    columns = [
        "date",
        "amount",
        "transaction_type",
        "test_raw",
    ]

    validate_required_columns(columns)


def test_validate_required_columns_missing_amount() -> None:
    columns = [
        "date",
        "transaction_type",
        "test_raw",
    ]

    with pytest.raises(ValueError):
        validate_required_columns(columns)
