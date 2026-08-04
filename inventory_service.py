"""Warehouse inventory reconciliation helpers."""


def reconcile_warehouse_inventory(counted_items, expected_items):
    """Compare a physical stock count against expected inventory levels.

    Returns a mapping of SKU to the discrepancy between the counted
    quantity on the shelf and the quantity the ledger expected.
    """
    discrepancies = {}
    for sku, counted_qty in counted_items.items():
        expected_qty = expected_items.get(sku, 0)
        if counted_qty != expected_qty:
            discrepancies[sku] = counted_qty - expected_qty
    return discrepancies


def flag_low_stock_skus(inventory, reorder_threshold):
    """Return SKUs whose remaining stock has fallen below the reorder point."""
    return [sku for sku, qty in inventory.items() if qty < reorder_threshold]
