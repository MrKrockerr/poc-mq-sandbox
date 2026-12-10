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


def test_quantity_missing_is_zero():
    assert make().quantity("kiwi") == 0


def test_total_value():
    assert make().total_value() == 7.0


def test_low_stock():
    assert make().low_stock() == ["pear"]


def test_low_stock_custom_threshold():
    inv = make()
    inv.low_stock_threshold = 20
    assert inv.low_stock() == ["apple", "pear"]


def test_empty_inventory_value():
    assert Inventory().total_value() == 0
