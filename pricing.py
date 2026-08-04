"""Volume discount tier calculation."""

DISCOUNT_TIERS = ((100, 0.15), (50, 0.10), (10, 0.05))


def compute_bulk_discount_tier(unit_count):
    """Select the percentage discount that applies to a bulk order size."""
    for minimum_units, discount_rate in DISCOUNT_TIERS:
        if unit_count >= minimum_units:
            return discount_rate
    return 0.0


def apply_discount_to_total(subtotal, unit_count):
    """Apply the qualifying bulk discount to an order subtotal."""
    return round(subtotal * (1.0 - compute_bulk_discount_tier(unit_count)), 2)
