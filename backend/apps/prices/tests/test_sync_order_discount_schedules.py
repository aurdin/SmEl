from datetime import date
from io import StringIO
from unittest.mock import patch

from django.core.management import call_command
from django.test import TestCase

from apps.prices.models import OrderDiscountSchedule
from apps.prices.tests.factories import make_schedule


def _run_sync(on_date):
    out = StringIO()
    with patch(
        "apps.prices.management.commands.sync_order_discount_schedules.timezone.localdate",
        return_value=on_date,
    ):
        call_command("sync_order_discount_schedules", stdout=out)
    return out.getvalue()


class SyncOrderDiscountSchedulesCommandTests(TestCase):
    def statuses(self):
        return dict(OrderDiscountSchedule.objects.values_list("pk", "status"))

    def test_one_active_schedule_is_marked_true(self):
        first = make_schedule(
            valid_from=date(2026, 1, 1), valid_to=date(2026, 12, 31), status=False
        )
        second = make_schedule(
            valid_from=date(2027, 1, 1), valid_to=date(2027, 12, 31), status=False
        )

        _run_sync(date(2026, 6, 1))

        self.assertEqual(
            self.statuses(),
            {first.pk: True, second.pk: False},
        )

    def test_future_schedule_is_not_activated_early(self):
        future = make_schedule(valid_from=date(2027, 1, 1), status=False)

        _run_sync(date(2026, 12, 31))

        future.refresh_from_db()
        self.assertFalse(future.status)

    def test_schedule_activates_on_valid_from(self):
        current = make_schedule(valid_from=date(2026, 6, 1), status=False)

        _run_sync(date(2026, 6, 1))

        current.refresh_from_db()
        self.assertTrue(current.status)

    def test_new_schedule_replaces_old_before_old_end(self):
        old = make_schedule(
            valid_from=date(2026, 1, 1), valid_to=date(2026, 12, 31), status=True
        )
        new = make_schedule(
            valid_from=date(2026, 6, 1), valid_to=date(2027, 1, 1), status=False
        )

        _run_sync(date(2026, 6, 1))

        self.assertEqual(
            self.statuses(),
            {old.pk: False, new.pk: True},
        )

    def test_schedule_deactivates_after_valid_to(self):
        expired = make_schedule(
            valid_from=date(2026, 1, 1), valid_to=date(2026, 1, 31), status=True
        )

        _run_sync(date(2026, 2, 1))

        expired.refresh_from_db()
        self.assertFalse(expired.status)

    def test_all_schedules_deactivated_when_none_active(self):
        expired = make_schedule(
            valid_from=date(2026, 1, 1), valid_to=date(2026, 1, 31), status=True
        )
        future = make_schedule(valid_from=date(2027, 1, 1), status=True)

        _run_sync(date(2026, 6, 1))

        self.assertEqual(
            self.statuses(),
            {expired.pk: False, future.pk: False},
        )

    def test_same_valid_from_uses_later_created_at(self):
        from datetime import datetime, timezone as dt_timezone

        first = make_schedule(
            valid_from=date(2026, 6, 1),
            created_at=datetime(2026, 5, 1, 10, 0, tzinfo=dt_timezone.utc),
            status=False,
        )
        second = make_schedule(
            valid_from=date(2026, 6, 1),
            created_at=datetime(2026, 5, 1, 11, 0, tzinfo=dt_timezone.utc),
            status=False,
        )

        _run_sync(date(2026, 6, 1))

        self.assertEqual(
            self.statuses(),
            {first.pk: False, second.pk: True},
        )

    def test_priority_falls_back_to_larger_pk(self):
        from datetime import datetime, timezone as dt_timezone

        first = make_schedule(
            valid_from=date(2026, 6, 1),
            created_at=datetime(2026, 5, 1, 10, 0, tzinfo=dt_timezone.utc),
            status=False,
        )
        second = make_schedule(
            valid_from=date(2026, 6, 1),
            created_at=datetime(2026, 5, 1, 10, 0, tzinfo=dt_timezone.utc),
            status=False,
        )

        _run_sync(date(2026, 6, 1))

        self.assertEqual(
            self.statuses(),
            {first.pk: False, second.pk: True},
        )

    def test_null_valid_from_has_lower_priority_than_dated_schedule(self):
        undated = make_schedule(
            name="Undated",
            valid_from=None,
            valid_to=None,
            status=False,
        )
        dated = make_schedule(
            name="Dated",
            valid_from=date(2026, 1, 1),
            status=False,
        )

        _run_sync(date(2026, 6, 1))

        self.assertEqual(
            self.statuses(),
            {undated.pk: False, dated.pk: True},
        )

    def test_command_does_not_touch_other_fields(self):
        schedule = make_schedule(
            name="Keep name",
            note="Keep note",
            valid_from=date(2026, 1, 1),
            status=False,
        )
        before = OrderDiscountSchedule.objects.values().get(pk=schedule.pk)

        _run_sync(date(2026, 6, 1))
        schedule.refresh_from_db()

        self.assertTrue(schedule.status)
        self.assertEqual(schedule.name, before["name"])
        self.assertEqual(schedule.note, before["note"])
        self.assertEqual(schedule.valid_from, before["valid_from"])
        self.assertEqual(schedule.valid_to, before["valid_to"])
        self.assertEqual(schedule.created_at, before["created_at"])
