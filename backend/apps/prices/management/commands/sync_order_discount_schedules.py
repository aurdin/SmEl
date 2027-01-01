"""Synchronize OrderDiscountSchedule.status with the current calendar date."""

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from apps.prices.models import OrderDiscountSchedule
from apps.prices.services import get_active_order_discount_schedule


class Command(BaseCommand):
    help = "Set status=true on the active order discount schedule and false on others."

    def handle(self, *args, **options):
        on_date = timezone.localdate()
        with transaction.atomic():
            active_schedule = get_active_order_discount_schedule(on_date)

            if active_schedule is None:
                updated = OrderDiscountSchedule.objects.filter(status=True).update(
                    status=False
                )
                self.stdout.write(
                    self.style.SUCCESS(
                        f"No active schedule on {on_date.isoformat()}; "
                        f"deactivated {updated} schedule(s)."
                    )
                )
                return

            OrderDiscountSchedule.objects.filter(status=True).exclude(
                pk=active_schedule.pk
            ).update(status=False)
            OrderDiscountSchedule.objects.filter(pk=active_schedule.pk).update(
                status=True
            )
            self.stdout.write(
                self.style.SUCCESS(
                    f"Active schedule on {on_date.isoformat()}: "
                    f"{active_schedule.ods_code} ({active_schedule.name})."
                )
            )
