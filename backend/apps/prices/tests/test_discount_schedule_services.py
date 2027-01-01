from datetime import date, datetime, timezone as dt_timezone
from decimal import Decimal

from django.test import TestCase
from django.utils import timezone

from apps.prices.models import Currency
from apps.prices.services import (
    calculate_order_volume_discount,
    get_active_order_discount_schedule,
)
from apps.prices.tests.factories import make_schedule, make_tier


class ActiveOrderDiscountScheduleTests(TestCase):
    def test_returns_single_active_schedule(self):
        active = make_schedule(
            name="Active",
            valid_from=date(2026, 1, 1),
            valid_to=date(2026, 12, 31),
        )

        result = get_active_order_discount_schedule(date(2026, 6, 1))

        self.assertEqual(result.pk, active.pk)

    def test_future_schedule_is_not_active_before_valid_from(self):
        make_schedule(valid_from=date(2026, 1, 1), valid_to=date(2026, 12, 31))
        make_schedule(valid_from=date(2027, 1, 1), valid_to=date(2027, 12, 31))

        result = get_active_order_discount_schedule(date(2026, 12, 31))

        self.assertEqual(result.valid_from, date(2026, 1, 1))

    def test_schedule_activates_on_valid_from(self):
        active = make_schedule(valid_from=date(2026, 1, 1), valid_to=date(2026, 12, 31))

        result = get_active_order_discount_schedule(date(2026, 1, 1))

        self.assertEqual(result.pk, active.pk)

    def test_new_schedule_replaces_old_one_during_overlap(self):
        old = make_schedule(
            name="Old",
            valid_from=date(2026, 1, 1),
            valid_to=date(2026, 12, 31),
        )
        new = make_schedule(
            name="New",
            valid_from=date(2026, 6, 1),
            valid_to=date(2027, 1, 1),
        )

        self.assertEqual(
            get_active_order_discount_schedule(date(2026, 6, 1)).pk,
            new.pk,
        )
        self.assertEqual(
            get_active_order_discount_schedule(date(2026, 5, 31)).pk,
            old.pk,
        )

    def test_schedule_stops_on_next_day_after_valid_to(self):
        make_schedule(valid_from=date(2026, 1, 1), valid_to=date(2026, 1, 31))

        self.assertIsNotNone(get_active_order_discount_schedule(date(2026, 1, 31)))
        self.assertIsNone(get_active_order_discount_schedule(date(2026, 2, 1)))

    def test_returns_none_when_no_schedule_matches(self):
        make_schedule(valid_from=date(2026, 1, 1), valid_to=date(2026, 1, 31))

        result = get_active_order_discount_schedule(date(2026, 2, 1))

        self.assertIsNone(result)

    def test_schedules_with_same_valid_from_use_later_created_at(self):
        first = make_schedule(
            valid_from=date(2026, 1, 1),
            created_at=datetime(2026, 1, 1, 10, 0, tzinfo=dt_timezone.utc),
        )
        second = make_schedule(
            valid_from=date(2026, 1, 1),
            created_at=datetime(2026, 1, 1, 11, 0, tzinfo=dt_timezone.utc),
        )

        result = get_active_order_discount_schedule(date(2026, 1, 2))

        self.assertEqual(result.pk, second.pk)
        self.assertNotEqual(result.pk, first.pk)

    def test_same_created_at_uses_larger_pk(self):
        first = make_schedule(
            valid_from=date(2026, 1, 1),
            created_at=datetime(2026, 1, 1, 10, 0, tzinfo=dt_timezone.utc),
        )
        second = make_schedule(
            valid_from=date(2026, 1, 1),
            created_at=datetime(2026, 1, 1, 10, 0, tzinfo=dt_timezone.utc),
        )

        result = get_active_order_discount_schedule(date(2026, 1, 2))

        self.assertEqual(result.pk, second.pk)
        self.assertGreater(second.pk, first.pk)

    def test_null_valid_from_has_lower_priority(self):
        make_schedule(name="No start", valid_from=None, valid_to=date(2026, 12, 31))
        dated = make_schedule(
            name="Dated",
            valid_from=date(2026, 1, 1),
            valid_to=date(2026, 12, 31),
        )

        result = get_active_order_discount_schedule(date(2026, 6, 1))

        self.assertEqual(result.pk, dated.pk)

    def test_schedule_does_not_depend_on_status(self):
        disabled = make_schedule(
            name="Disabled on the card",
            status=False,
            valid_from=date(2026, 1, 1),
            valid_to=date(2026, 12, 31),
        )

        result = get_active_order_discount_schedule(date(2026, 6, 1))

        self.assertEqual(result.pk, disabled.pk)


class OrderVolumeDiscountCalculationTests(TestCase):
    def setUp(self):
        self.currency = Currency.objects.create(
            code="UAH",
            name="Hryvnia",
            symbol="₴",
            is_active=True,
        )

    def calculate(self, subtotal, currency=None, exchange_rate=None, on_date=None):
        on_date = on_date or date(2026, 6, 1)
        at = datetime(
            on_date.year,
            on_date.month,
            on_date.day,
            12,
            0,
            tzinfo=timezone.get_default_timezone(),
        )
        return calculate_order_volume_discount(
            subtotal=subtotal,
            currency=currency or self.currency,
            exchange_rate=exchange_rate,
            at=at,
        )

    def make_tiered_schedule(self, **schedule_fields):
        schedule = make_schedule(valid_from=date(2026, 1, 1), **schedule_fields)
        make_tier(schedule=schedule, minimum="0.00", maximum="100.00", percent="5.00")
        make_tier(
            schedule=schedule, minimum="100.00", maximum="200.00", percent="10.00"
        )
        make_tier(
            schedule=schedule, minimum="200.00", maximum="300.00", percent="15.00"
        )
        return schedule

    def test_amount_inside_range_uses_matching_tier(self):
        self.make_tiered_schedule()

        discount = self.calculate(Decimal("150.00"))

        self.assertEqual(discount, Decimal("15.00"))

    def test_amount_on_lower_boundary_uses_upper_tier(self):
        self.make_tiered_schedule()

        discount = self.calculate(Decimal("200.00"))

        self.assertEqual(discount, Decimal("30.00"))

    def test_amount_on_upper_boundary_of_intermediate_tier(self):
        self.make_tiered_schedule()

        discount = self.calculate(Decimal("100.00"))

        self.assertEqual(discount, Decimal("10.00"))

    def test_amount_equal_to_last_tier_upper_boundary_uses_standard_discount(self):
        self.make_tiered_schedule()

        discount = self.calculate(Decimal("300.00"))

        self.assertEqual(discount, Decimal("45.00"))

    def test_amount_above_last_tier_upper_boundary_returns_zero(self):
        self.make_tiered_schedule()

        discount = self.calculate(Decimal("300.01"))

        self.assertEqual(discount, Decimal("0.00"))

    def test_last_tier_with_null_max_applies_to_any_upper_amount(self):
        schedule = make_schedule(valid_from=date(2026, 1, 1))
        make_tier(schedule=schedule, minimum="0.00", maximum="100.00", percent="5.00")
        make_tier(schedule=schedule, minimum="100.00", maximum=None, percent="10.00")

        # Последняя ступень с max_order_amount=NULL действует «и выше»:
        # индивидуальная скидка не требуется ни на 100, ни на огромной сумме.
        self.assertEqual(self.calculate(Decimal("100.00")), Decimal("10.00"))
        self.assertEqual(self.calculate(Decimal("999999.00")), Decimal("99999.90"))

    def test_only_active_schedule_tiers_are_used(self):
        past = make_schedule(
            name="Past",
            valid_from=date(2025, 1, 1),
            valid_to=date(2025, 12, 31),
        )
        make_tier(schedule=past, minimum="0.00", maximum="500.00", percent="50.00")
        current = self.make_tiered_schedule()

        discount = self.calculate(Decimal("150.00"), on_date=date(2026, 6, 1))

        self.assertEqual(discount, Decimal("15.00"))
        self.assertNotEqual(current.pk, past.pk)

    def test_new_schedule_has_priority_over_old_schedule(self):
        old = make_schedule(
            name="Old",
            valid_from=date(2026, 1, 1),
            valid_to=date(2026, 12, 31),
        )
        make_tier(schedule=old, minimum="0.00", maximum="500.00", percent="50.00")

        new = make_schedule(
            name="New",
            valid_from=date(2026, 6, 1),
            valid_to=date(2026, 12, 31),
        )
        make_tier(schedule=new, minimum="0.00", maximum="500.00", percent="5.00")

        discount = self.calculate(Decimal("100.00"), on_date=date(2026, 6, 1))

        self.assertEqual(discount, Decimal("5.00"))

    def test_foreign_currency_uses_exchange_rate_for_uah_thresholds(self):
        usd = Currency.objects.create(
            code="USD",
            name="US Dollar",
            symbol="$",
            is_active=True,
        )
        self.make_tiered_schedule()

        class Rate:
            rate = Decimal("40.00")

        # 5 USD * 40 = 200 UAH, which falls into the 200..300 tier (15%).
        discount = self.calculate(
            Decimal("5.00"),
            currency=usd,
            exchange_rate=Rate(),
        )

        self.assertEqual(discount, Decimal("0.75"))

    def test_returns_zero_when_no_active_schedule(self):
        make_schedule(
            name="Old",
            valid_from=date(2025, 1, 1),
            valid_to=date(2025, 12, 31),
        )

        discount = self.calculate(Decimal("150.00"), on_date=date(2026, 6, 1))

        self.assertEqual(discount, Decimal("0.00"))

    def test_schedule_with_null_valid_from_can_be_used(self):
        schedule = make_schedule(name="Fallback", valid_from=None, valid_to=None)
        make_tier(schedule=schedule, minimum="0.00", maximum="500.00", percent="7.00")

        discount = self.calculate(Decimal("100.00"))

        self.assertEqual(discount, Decimal("7.00"))

    def test_boundary_uses_next_tier_after_date_transition(self):
        old = make_schedule(
            name="Old",
            valid_from=date(2026, 1, 1),
            valid_to=date(2026, 5, 31),
        )
        make_tier(schedule=old, minimum="0.00", maximum="500.00", percent="5.00")
        new = make_schedule(
            name="New",
            valid_from=date(2026, 6, 1),
            valid_to=date(2026, 12, 31),
        )
        make_tier(schedule=new, minimum="0.00", maximum="500.00", percent="10.00")

        self.assertEqual(
            self.calculate(Decimal("100.00"), on_date=date(2026, 5, 31)),
            Decimal("5.00"),
        )
        self.assertEqual(
            self.calculate(Decimal("100.00"), on_date=date(2026, 6, 1)),
            Decimal("10.00"),
        )
        self.assertIsNotNone(old.pk)
