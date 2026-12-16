"""Central values for pricing and delivery policy."""

from enum import Enum


class CustomerType(str, Enum):
    """Types of customer accounts."""

    VIP = "VIP"
    GOLD = "GOLD"
    SILVER = "SILVER"
    REGULAR = "REGULAR"


class ShippingType(str, Enum):
    """Supported delivery services."""

    EXPRESS = "express"
    STANDARD = "standard"
    ECONOMY = "economy"


EXPENSIVE_ITEM_PRICE = 100
EXPENSIVE_ITEM_MULTIPLIER = 0.90
CUSTOMER_MULTIPLIERS = {"VIP": 0.85, "GOLD": 0.92, "SILVER": 0.97}
SHIPPING_COSTS = {"express": 250, "standard": 100, "economy": 50}
BIG_ORDER_THRESHOLD = 10_000
BIG_ORDER_BONUSES = {"VIP": 500, "GOLD": 300}
DEFAULT_BIG_ORDER_BONUS = 100
NO_COST = 0
NO_DISCOUNT = 1.0
