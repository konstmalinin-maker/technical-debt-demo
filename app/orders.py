"""Order totals, pricing pipeline and notification entry points."""

import logging
from dataclasses import dataclass, field
from typing import NamedTuple

from app.pricing import (
    BIG_ORDER_BONUSES,
    BIG_ORDER_THRESHOLD,
    CUSTOMER_MULTIPLIERS,
    DEFAULT_BIG_ORDER_BONUS,
    EXPENSIVE_ITEM_MULTIPLIER,
    EXPENSIVE_ITEM_PRICE,
    NO_COST,
    NO_DISCOUNT,
    SHIPPING_COSTS,
    CustomerType,
    ShippingType,
)

LOGGER = logging.getLogger(__name__)


def calculate_subtotal(items):
    """Apply the line rule to positive quantities."""
    subtotal = 0.0
    for price, quantity in items:
        if quantity <= 0:
            continue
        line_total = price * quantity
        if price > EXPENSIVE_ITEM_PRICE:
            line_total *= EXPENSIVE_ITEM_MULTIPLIER
        subtotal += line_total
    return subtotal


def apply_customer_discount(subtotal, customer_type):
    """Apply the multiplier for the given customer type."""
    return subtotal * CUSTOMER_MULTIPLIERS.get(customer_type, NO_DISCOUNT)


def add_shipping_cost(total, shipping_type):
    """Add the selected delivery cost."""
    return total + SHIPPING_COSTS.get(shipping_type, NO_COST)


def apply_big_order_bonus(total, customer_type):
    """Subtract a bonus only strictly above the large-order threshold."""
    if total <= BIG_ORDER_THRESHOLD:
        return total
    return total - BIG_ORDER_BONUSES.get(customer_type, DEFAULT_BIG_ORDER_BONUS)


def calculate_order_total(items, customer_type, shipping_type):
    """Run the four policy steps and clamp the total at zero."""
    subtotal = calculate_subtotal(items)
    discounted = apply_customer_discount(subtotal, customer_type)
    with_shipping = add_shipping_cost(discounted, shipping_type)
    return max(0.0, apply_big_order_bonus(with_shipping, customer_type))


def notify_customer(order, send_order_email):
    """Invoke an injected sender; log and propagate a transport error."""
    try:
        return send_order_email(order)
    except ConnectionError as error:
        LOGGER.error("Order %s notification failed: %s", order.order_id, error)
        raise


class LineItem(NamedTuple):
    """One typed order line, compatible with tuple pricing input."""

    price: float
    quantity: int


@dataclass
class Order:
    """Order identity, status and its collection of line items."""

    order_id: str
    customer_type: CustomerType = CustomerType.REGULAR
    status: str = "new"
    items: list[LineItem] = field(default_factory=list)

    def add(self, price: float, quantity: int) -> None:
        """Add a typed order item, including quantities ignored by pricing."""
        self.items.append(LineItem(price, quantity))

    def total(self, shipping: ShippingType) -> float:
        """Calculate this order total for the selected delivery service."""
        return calculate_order_total(self.items, self.customer_type, shipping)


def x(a,b,c,d,e,f,g):
    if a>1:
        if b>2:
            if c>3:
                if d>4:
                    if e>5:
                        return 999
    return 0
