"""Verify order rules, edge cases and notification outcome."""
from unittest.mock import Mock

import pytest

from app.orders import (
    Order,
    apply_big_order_bonus,
    calculate_order_total,
    calculate_subtotal,
    notify_customer,
)
from app.pricing import CustomerType, ShippingType


@pytest.mark.parametrize(("items", "expected"), [
    ([], 0.0),
    ([(50, 1)], 50.0),
    ([(200, 1)], 180.0),
    ([(100, 2)], 200.0),
    ([(100, -5), (1, 0), (50, 1)], 50.0),
    ([(200, 2), (20, 2)], 400.0),
])
def test_subtotal(items, expected):
    assert calculate_subtotal(items) == pytest.approx(expected)


@pytest.mark.parametrize(("customer", "shipping", "expected"), [
    ("VIP", "economy", 92.5),
    ("GOLD", "standard", 146.0),
    ("SILVER", "express", 298.5),
    ("REGULAR", "none", 50.0),
])
def test_total_discounts_and_delivery(customer, shipping, expected):
    assert calculate_order_total([(50, 1)], customer, shipping) == pytest.approx(expected)


@pytest.mark.parametrize(("total", "customer", "expected"), [
    (10_000, "VIP", 10_000),
    (10_001, "VIP", 9_501),
    (10_001, "GOLD", 9_701),
    (10_001, "SILVER", 9_901),
])
def test_large_order_bonus_boundary(total, customer, expected):
    assert apply_big_order_bonus(total, customer) == expected


def test_vip_large_order():
    assert calculate_order_total([(200, 100)], "VIP", "economy") == pytest.approx(14_850.0)


def test_shipping_can_cross_bonus_threshold():
    assert calculate_order_total([(100, 99)], "REGULAR", "express") == 10_050


def test_negative_total_is_clamped():
    assert calculate_order_total([(-1, 1000)], "REGULAR", "economy") == 0.0


def test_distinct_orders_and_typed_options():
    order = Order("sample", CustomerType.VIP)
    order.add(50, 1)
    assert order.total(ShippingType.ECONOMY) == pytest.approx(92.5)
    assert not Order("second").items


def test_notify_uses_injected_service():
    order = Order("sample")
    sender = Mock(return_value="queued")
    assert notify_customer(order, sender) == "queued"
    sender.assert_called_once_with(order)


def test_notification_error_is_logged_and_propagates(caplog):
    error = ConnectionError("offline")
    with pytest.raises(ConnectionError) as caught:
        notify_customer(Order("sample"), Mock(side_effect=error))
    assert caught.value is error
    assert "Order sample notification failed: offline" in caplog.text
