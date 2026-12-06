from decimal import Decimal, InvalidOperation

BULK_THRESHOLD = Decimal("15000")
BULK_MULTIPLIER = Decimal("0.85")
SUMMER_AMOUNT = Decimal("500")
VIP_MULTIPLIER = Decimal("0.90")
TIER_MULTIPLIERS = {1: Decimal("0.97"), 2: Decimal("0.93")}
MINIMUM_MULTIPLIER = Decimal("0.70")


def calculate_cart_total(cart_sum, tier, promos):
    try:
        subtotal = Decimal(str(cart_sum))
    except (InvalidOperation, ValueError):
        raise ValueError("Invalid cart sum") from None

    if not subtotal.is_finite() or subtotal < 0:
        raise ValueError("Invalid cart sum")
    if type(tier) is not int or tier not in (0, 1, 2):
        raise ValueError("Unknown loyalty tier")
    if not isinstance(promos, (list, tuple)):
        raise ValueError("Promos must be a list or tuple of codes")

    price = subtotal
    if subtotal > BULK_THRESHOLD:
        price *= BULK_MULTIPLIER

    for promo in promos:
        if not isinstance(promo, str):
            raise ValueError("Promo codes must be strings")
        if promo == "SUMMER":
            price -= SUMMER_AMOUNT
        elif promo == "VIP":
            price *= VIP_MULTIPLIER

    if tier in TIER_MULTIPLIERS:
        price *= TIER_MULTIPLIERS[tier]

    return max(price, subtotal * MINIMUM_MULTIPLIER)
