from django.urls import path

from apps.prices.views import (
    CurrentPriceView,
    DiscountScheduleView,
    PriceHistoryView,
    PriceListView,
)


urlpatterns = [
    path("", PriceListView.as_view(), name="price-list"),
    path("current/", CurrentPriceView.as_view(), name="current-price"),
    path("history/", PriceHistoryView.as_view(), name="price-history"),
    path(
        "discount-schedule/",
        DiscountScheduleView.as_view(),
        name="discount-schedule",
    ),
]
