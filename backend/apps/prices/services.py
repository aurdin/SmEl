from decimal import Decimal

from django.db.models import F, Q
from django.utils import timezone

from apps.prices.models import (
    Currency,
    Discount,
    ExchangeRate,
    OrderDiscountSchedule,
    Price,
    Prices,
)


def normalize_article(article):
    return (article or "").strip().upper()


def select_base_price(article, on_date=None):
    article_key = normalize_article(article)
    if not article_key:
        return None

    on_date = on_date or timezone.localdate()
    return (
        Prices.objects.filter(
            article_key=article_key,
            status=True,
            valid_from__lte=on_date,
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gte=on_date))
        .order_by("-valid_from", "-created_at", "-pk")
        .first()
    )


def get_base_price_amount(article, on_date=None):
    price = select_base_price(article, on_date)
    return price.amount if price is not None else Decimal("0.00")


def get_current_price(product, currency, at=None):
    at = at or timezone.now()
    return (
        Price.objects.filter(
            product=product,
            currency=currency,
            is_active=True,
            valid_from__lte=at,
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gte=at))
        .order_by("-valid_from", "-pk")
        .first()
    )


def get_current_exchange_rate(base_currency, quote_currency, at=None):
    at = at or timezone.now()
    if base_currency.pk == quote_currency.pk:
        return None
    return (
        ExchangeRate.objects.filter(
            base_currency=base_currency,
            quote_currency=quote_currency,
            valid_from__lte=at,
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gte=at))
        .order_by("-valid_from", "-pk")
        .first()
    )


def get_current_discount(product, at=None):
    at = at or timezone.now()
    return (
        Discount.objects.filter(
            product=product,
            is_active=True,
            valid_from__lte=at,
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gte=at))
        .order_by("-valid_from", "-pk")
        .first()
    )


def calculate_final_price(price, discount=None):
    amount = price.amount
    if discount is None:
        return amount.quantize(Decimal("0.01"))
    if discount.type == Discount.DISCOUNT_TYPE_FIXED:
        final = amount - discount.value
    else:
        final = amount - (amount * discount.value / Decimal("100"))
    if final < 0:
        final = Decimal("0.00")
    return final.quantize(Decimal("0.01"))


def convert_amount(amount, rate):
    if rate is None:
        return amount
    if hasattr(rate, "rate"):
        rate = rate.rate
    return (amount / rate).quantize(Decimal("0.01"))


def get_active_order_discount_schedule(on_date=None):
    """Return the single order discount schedule active on ``on_date``.

    The schedule is resolved purely by calendar dates and priority rules, not
    by ``OrderDiscountSchedule.status`` (which is only a display/sync state):

    * ``valid_from`` is inclusive; ``NULL`` means no start restriction.
    * ``valid_to`` is inclusive; ``NULL`` means no end restriction.
    * Among matching schedules the one with the latest ``valid_from`` wins;
      a non-null ``valid_from`` outranks a ``NULL`` one.
    * Ties are broken by later ``created_at`` and then by larger ``pk``.
    """
    on_date = on_date or timezone.localdate()
    return (
        OrderDiscountSchedule.objects.filter(
            Q(valid_from__isnull=True) | Q(valid_from__lte=on_date)
        )
        .filter(Q(valid_to__isnull=True) | Q(valid_to__gte=on_date))
        .order_by(
            F("valid_from").asc(nulls_first=True),
            "created_at",
            "pk",
        )
        .last()
    )


def get_order_discount_tiers(schedule):
    """Return tiers of ``schedule`` ordered by ascending minimum amount."""
    if schedule is None:
        return []
    return list(schedule.tiers.order_by("min_order_amount", "pk"))


def select_order_discount_tier(schedule, subtotal_uah):
    """Select the tier of ``schedule`` matching ``subtotal_uah``.

    Tier ranges are half-open ``[min_order_amount, max_order_amount)``. The
    upper bound of the last tier (highest ``min_order_amount``) is inclusive:
    an amount equal to it uses that tier's standard discount, while an amount
    above it requires an individual discount (no automatic tier applies).
    """
    if schedule is None:
        return None
    tiers = get_order_discount_tiers(schedule)
    if not tiers:
        return None

    last_tier = tiers[-1]
    if (
        last_tier.max_order_amount is not None
        and subtotal_uah >= last_tier.max_order_amount
    ):
        if subtotal_uah == last_tier.max_order_amount:
            return last_tier
        return None

    for tier in tiers:
        if subtotal_uah < tier.min_order_amount:
            continue
        if (
            tier.max_order_amount is not None
            and subtotal_uah >= tier.max_order_amount
        ):
            continue
        return tier
    return None


def calculate_order_volume_discount(*, subtotal, currency, exchange_rate, at=None):
    """Calculate the active order volume tier discount in the order currency.

    Tier thresholds are stored in UAH, while order amounts are stored in the
    selected currency. ExchangeRate.rate is UAH per one quote currency unit.

    The active schedule is resolved by dates/priority, then the matching tier
    of that schedule is applied. If the subtotal exceeds the upper bound of
    the last tier, an individual discount is required and ``0.00`` is returned
    so the order total keeps the pre-agreed amount.
    """
    subtotal = Decimal(subtotal)
    if subtotal <= 0:
        return Decimal("0.00")

    subtotal_uah = subtotal
    if currency.code != "UAH":
        if exchange_rate is None:
            return Decimal("0.00")
        subtotal_uah *= exchange_rate.rate

    on_date = timezone.localdate(at)
    schedule = get_active_order_discount_schedule(on_date)
    tier = select_order_discount_tier(schedule, subtotal_uah)
    if tier is None:
        return Decimal("0.00")

    return (subtotal * tier.discount_percent / Decimal("100")).quantize(
        Decimal("0.01")
    )


def get_calculated_price_in_currency(product, currency, at=None):
    at = at or timezone.now()

    price = get_current_price(product, currency, at)
    if price is None:
        try:
            base_currency = Currency.objects.get(code="UAH", is_active=True)
        except Currency.DoesNotExist:
            base_currency = None
        if base_currency is not None:
            price = get_current_price(product, base_currency, at)

    if price is None:
        return None

    exchange_rate = None
    if currency.code != price.currency.code:
        exchange_rate = get_current_exchange_rate(price.currency, currency, at)
        if exchange_rate is None:
            return None

    discount = get_current_discount(product, at)
    final_price = calculate_final_price(price, discount)

    if exchange_rate is not None:
        final_price = convert_amount(final_price, exchange_rate)

    return {
        "price": price,
        "discount": discount,
        "exchange_rate": exchange_rate,
        "final_price": final_price.quantize(Decimal("0.01")),
    }
