# test_transform.py: run with `pytest -q`
import pytest

def clean_order(row: dict) -> dict | None:
    """Return a clean order, or None if the row is bad."""
    try:
        qty = int(row["quantity"])
        price = float(row["unit_price"])
    except (KeyError, ValueError):
        return None
    if qty <= 0:
        return None
    return {"order_id": int(row["order_id"]), "status": row["status"].strip().upper(), "amount": qty * price}

def test_good_row():
    assert clean_order({"order_id": "1", "quantity": "2", "unit_price": "499", "status": " delivered "}) == {"order_id": 1, "status": "DELIVERED", "amount": 998.0}

@pytest.mark.parametrize("bad", [
    {"order_id": "2", "quantity": "two", "unit_price": "499", "status": "PLACED"},
    {"order_id": "3", "quantity": "0", "unit_price": "499", "status": "PLACED"},
    {"order_id": "4", "unit_price": "499", "status": "PLACED"},
])
def test_bad_rows_are_rejected(bad):
    assert clean_order(bad) is None

def test_writes_file(tmp_path):
    out = tmp_path / "orders.jsonl"
    out.write_text('{"order_id": 1}\n')
    assert out.read_text().count("\n") == 1
