from datetime import date

from django.test import TestCase
from rest_framework.test import APIClient

from apps.prices.tests.factories import make_schedule, make_tier


class DiscountScheduleAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_returns_active_schedule_with_tiers(self):
        schedule = make_schedule(
            name="Discounts based on order volume",
            note="Individual discounts — contact manager.",
            valid_from=date(2026, 1, 1),
            valid_to=date(2026, 12, 31),
            status=True,
        )
        make_tier(
            schedule=schedule, minimum="1000.00", maximum="1499.00", percent="5.00"
        )
        make_tier(
            schedule=schedule, minimum="1500.00", maximum="1999.00", percent="7.50"
        )
        make_tier(schedule=schedule, minimum="2000.00", maximum=None, percent="10.00")

        response = self.client.get(
            "/api/prices/discount-schedule/",
            HTTP_ACCEPT_LANGUAGE="en",
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["has_schedule"])
        self.assertEqual(response.data["name"], "Discounts based on order volume")
        self.assertEqual(
            response.data["note"],
            "Individual discounts — contact manager.",
        )
        self.assertEqual(
            response.data["tiers"],
            [
                {
                    "min_order_amount": "1000.00",
                    "max_order_amount": "1499.00",
                    "discount_percent": "5.00",
                },
                {
                    "min_order_amount": "1500.00",
                    "max_order_amount": "1999.00",
                    "discount_percent": "7.50",
                },
                {
                    "min_order_amount": "2000.00",
                    "max_order_amount": None,
                    "discount_percent": "10.00",
                },
            ],
        )

    def test_tiers_are_ordered_by_min_order_amount(self):
        schedule = make_schedule(valid_from=date(2026, 1, 1))
        make_tier(schedule=schedule, minimum="2000.00", maximum=None, percent="10.00")
        make_tier(
            schedule=schedule, minimum="1000.00", maximum="1499.00", percent="5.00"
        )
        make_tier(
            schedule=schedule, minimum="1500.00", maximum="1999.00", percent="7.50"
        )

        response = self.client.get("/api/prices/discount-schedule/")

        self.assertEqual(response.status_code, 200)
        minimums = [tier["min_order_amount"] for tier in response.data["tiers"]]
        self.assertEqual(minimums, ["1000.00", "1500.00", "2000.00"])

    def test_note_is_passed_as_is(self):
        schedule = make_schedule(valid_from=date(2026, 1, 1), note="Custom note")
        make_tier(schedule=schedule, minimum="0.00", maximum=None, percent="5.00")

        response = self.client.get("/api/prices/discount-schedule/")

        self.assertEqual(response.data["note"], "Custom note")

    def test_empty_note_is_returned_as_empty_string(self):
        schedule = make_schedule(valid_from=date(2026, 1, 1), note="")
        make_tier(schedule=schedule, minimum="0.00", maximum=None, percent="5.00")

        response = self.client.get("/api/prices/discount-schedule/")

        self.assertEqual(response.data["note"], "")

    def test_returns_empty_state_without_active_schedule(self):
        make_schedule(
            name="Expired",
            valid_from=date(2024, 1, 1),
            valid_to=date(2024, 12, 31),
        )

        response = self.client.get("/api/prices/discount-schedule/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data,
            {
                "has_schedule": False,
                "name": None,
                "note": "",
                "tiers": [],
            },
        )

    def test_returns_empty_state_when_no_schedules_at_all(self):
        response = self.client.get("/api/prices/discount-schedule/")

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.data["has_schedule"])
        self.assertEqual(response.data["tiers"], [])

    def test_future_schedule_is_not_returned(self):
        make_schedule(
            name="Future",
            valid_from=date(2099, 1, 1),
        )

        response = self.client.get("/api/prices/discount-schedule/")

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.data["has_schedule"])
        self.assertEqual(response.data["tiers"], [])
