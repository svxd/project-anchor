import pytest

from project_anchor.parsers.one_money import parse_one_money_csv
from project_anchor.schemas import CANONICAL_COLUMNS


def test_parse_one_money_csv_columns_order():
    path = "data/samples/one_money_sample.csv"
    df = parse_one_money_csv(path)

    assert list(df.columns) == CANONICAL_COLUMNS


def test_parse_one_money_csv_source():
    path = "data/samples/one_money_sample.csv"
    df = parse_one_money_csv(path)

    assert (df["source"] == "one_money").all()


def test_parse_one_money_csv_missing_amount(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("ДАТА,ТИП\n01.06.2026,Расход\n", encoding="utf-8")

    with pytest.raises(ValueError):
        parse_one_money_csv(path)


def test_parse_one_money_csv_missing_optional_category(tmp_path):
    path = tmp_path / "without_category.csv"
    path.write_text(
        "ДАТА,СУММА,ТИП\n01.06.2026,1200,Расход\n",
        encoding="utf-8",
    )

    df = parse_one_money_csv(path)

    assert list(df.columns) == CANONICAL_COLUMNS
    assert df["category_raw"].isna().all()
    assert df["category_norm"].isna().all()
    assert (df["source"] == "one_money").all()
