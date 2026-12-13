from decimal import Decimal

import pytest

from sandboxapp.inventory import Inventory


def make():
    inv = Inventory()
    inv.add("apple", 0.5, 10)
    inv.add("pear", 1.0, 2)
    return inv


def test_add_new_item():
    assert make().quantity("apple") == 10


def test_add_existing_item_sums():
    inv = make()
    inv.add("apple", 0.5, 5)
    assert inv.quantity("apple") == 15


def test_add_updates_price():
    inv = make()
    inv.add("pear", 2.0, 0)
    assert inv.items["pear"].price == 2.0


def test_remove():
    inv = make()
    inv.remove("apple", 3)
    assert inv.quantity("apple") == 7


def test_remove_more_than_in_stock_raises():
    inv = make()
    with pytest.raises(ValueError):
        inv.remove("pear", 3)


def test_remove_more_than_in_stock_leaves_quantity_unchanged():
    inv = make()
    with pytest.raises(ValueError):
        inv.remove("pear", 3)
    assert inv.quantity("pear") == 2


def test_remove_exact_stock_allowed():
    inv = make()
    inv.remove("pear", 2)
    assert inv.quantity("pear") == 0


def test_quantity_missing_is_zero():
    assert make().quantity("kiwi") == 0


def test_remove_zero_of_missing_item_is_noop():
    inv = Inventory()
    inv.remove("ghost", 0)
    assert inv.quantity("ghost") == 0
    assert "ghost" not in inv.items


def test_remove_zero_of_existing_item_leaves_quantity_unchanged():
    inv = make()
    inv.remove("apple", 0)
    assert inv.quantity("apple") == 10


def test_total_value():
    assert make().total_value() == Decimal("7.00")


def test_total_value_avoids_float_imprecision():
    inv = Inventory()
    inv.add("widget", 0.1, 3)
    assert inv.total_value() == Decimal("0.30")


def test_total_value_rounds_half_up_to_cents():
    inv = Inventory()
    inv.add("gadget", 0.125, 1)
    assert inv.total_value() == Decimal("0.13")


def test_low_stock():
    assert make().low_stock() == ["pear"]


def test_low_stock_custom_threshold():
    inv = make()
    inv.low_stock_threshold = 20
    assert inv.low_stock() == ["apple", "pear"]


def test_empty_inventory_value():
    assert Inventory().total_value() == Decimal("0.00")


def test_to_dict_from_dict_round_trip():
    inv = make()
    inv.low_stock_threshold = 3
    restored = Inventory.from_dict(inv.to_dict())
    assert restored == inv


def test_to_dict_shape():
    inv = make()
    data = inv.to_dict()
    assert data == {
        "items": {
            "apple": {
                "name": "apple",
                "price": 0.5,
                "quantity": 10,
                "low_stock_threshold": None,
            },
            "pear": {
                "name": "pear",
                "price": 1.0,
                "quantity": 2,
                "low_stock_threshold": None,
            },
        },
        "low_stock_threshold": 5,
    }


def test_from_dict_missing_key_raises():
    with pytest.raises(ValueError):
        Inventory.from_dict({"items": {}})


def test_from_dict_extra_key_raises():
    with pytest.raises(ValueError):
        Inventory.from_dict({"items": {}, "low_stock_threshold": 5, "extra": 1})


def test_from_dict_non_dict_raises():
    with pytest.raises(ValueError):
        Inventory.from_dict(["items", "low_stock_threshold"])


def test_from_dict_item_data_not_dict_raises():
    with pytest.raises(ValueError):
        Inventory.from_dict(
            {"items": {"apple": "not-a-dict"}, "low_stock_threshold": 5}
        )


def test_from_dict_invalid_item_raises():
    with pytest.raises(ValueError):
        Inventory.from_dict(
            {"items": {"apple": {"name": "apple", "price": 0.5}}, "low_stock_threshold": 5}
        )


def test_per_item_threshold_overrides_default():
    inv = make()
    inv.set_low_stock_threshold("apple", 15)
    assert inv.low_stock() == ["apple", "pear"]


def test_per_item_threshold_does_not_affect_other_items():
    inv = make()
    inv.set_low_stock_threshold("apple", 15)
    inv.set_low_stock_threshold("pear", 1)
    assert inv.low_stock() == ["apple"]


def test_clearing_per_item_threshold_falls_back_to_default():
    inv = make()
    inv.set_low_stock_threshold("apple", 15)
    inv.set_low_stock_threshold("apple", None)
    assert inv.low_stock() == ["pear"]


def test_add_with_threshold_sets_item_threshold():
    inv = Inventory()
    inv.add("apple", 0.5, 10, threshold=15)
    assert inv.items["apple"].low_stock_threshold == 15
    assert inv.low_stock() == ["apple"]


def test_add_existing_item_updates_threshold_when_given():
    inv = make()
    inv.add("apple", 0.5, 0, threshold=1)
    assert inv.items["apple"].low_stock_threshold == 1


def test_add_existing_item_keeps_threshold_when_not_given():
    inv = make()
    inv.set_low_stock_threshold("apple", 1)
    inv.add("apple", 0.5, 1)
    assert inv.items["apple"].low_stock_threshold == 1


def test_merge_sums_quantities_of_shared_item():
    inv = make()
    other = Inventory()
    other.add("apple", 0.5, 4)
    inv.merge(other)
    assert inv.quantity("apple") == 14


def test_merge_adds_new_item_from_other():
    inv = make()
    other = Inventory()
    other.add("kiwi", 2.0, 3)
    inv.merge(other)
    assert inv.quantity("kiwi") == 3
    assert inv.items["kiwi"].price == 2.0


def test_merge_price_conflict_raises():
    inv = make()
    other = Inventory()
    other.add("apple", 0.75, 1)
    with pytest.raises(ValueError):
        inv.merge(other)


def test_merge_price_conflict_leaves_inventory_unchanged():
    inv = make()
    other = Inventory()
    other.add("apple", 0.75, 1)
    with pytest.raises(ValueError):
        inv.merge(other)
    assert inv.quantity("apple") == 10


def test_merge_does_not_mutate_other():
    inv = make()
    other = Inventory()
    other.add("apple", 0.5, 4)
    inv.merge(other)
    assert other.quantity("apple") == 4


def test_search_by_prefix():
    assert make().search("ap") == ["apple"]


def test_search_is_case_insensitive():
    assert make().search("AP") == ["apple"]


def test_search_matches_multiple_sorted():
    inv = make()
    inv.add("apricot", 1.5, 1)
    assert inv.search("ap") == ["apple", "apricot"]


def test_search_empty_prefix_matches_all():
    assert make().search("") == ["apple", "pear"]


def test_search_no_match_returns_empty_list():
    assert make().search("zz") == []
