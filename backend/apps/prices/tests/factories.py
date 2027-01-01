def get_prices_models():
    from apps.prices.models import (
        OrderDiscountSchedule,
        OrderDiscountTier,
    )

    return OrderDiscountSchedule, OrderDiscountTier


def make_schedule(
    *,
    name="Schedule",
    status=True,
    valid_from=None,
    valid_to=None,
    created_at=None,
    note="",
):
    OrderDiscountSchedule, _ = get_prices_models()
    kwargs = {
        "name": name,
        "note": note,
        "status": status,
        "valid_from": valid_from,
        "valid_to": valid_to,
    }
    schedule = OrderDiscountSchedule(**kwargs)
    if created_at is not None:
        schedule.created_at = created_at
    schedule.save()
    return schedule


def make_tier(
    *,
    schedule,
    minimum="0.00",
    maximum=None,
    percent="10.00",
):
    from decimal import Decimal

    _, OrderDiscountTier = get_prices_models()
    return OrderDiscountTier.objects.create(
        schedule=schedule,
        min_order_amount=Decimal(str(minimum)),
        max_order_amount=Decimal(str(maximum)) if maximum is not None else None,
        discount_percent=Decimal(str(percent)),
    )
