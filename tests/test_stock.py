from stock import units_needed, reorder_quantity, reorder_report, format_units


def test_units_needed_covers_the_days():
    assert units_needed(4, 3) == 12


def test_partial_units_round_up():
    assert units_needed(2.5, 5) == 13
    assert reorder_quantity(2.5, 3, on_hand=0) == 13


def test_reorder_subtracts_stock_on_hand():
    assert reorder_quantity(4, 3, on_hand=5) == 15


def test_reorder_never_negative():
    assert reorder_quantity(1, 2, on_hand=10) == 0


def test_reorder_adds_safety_stock_days():
    assert reorder_quantity(3, 2, on_hand=0) == 12
    assert reorder_quantity(3, 2, on_hand=0, safety_days=0) == 6


def test_report_lists_the_parts():
    assert reorder_report("SKU-1", 4, 3, 5) == {"sku": "SKU-1", "lead_time_units": 12, "on_hand": 5, "reorder": 15}


def test_format_units():
    assert format_units(1) == "1 unit"
    assert format_units(7) == "7 units"
