import datetime

from app.pricing import (
    BIG_ORDER_BONUSES,
    BIG_ORDER_THRESHOLD,
    CUSTOMER_MULTIPLIERS,
    DEFAULT_BIG_ORDER_BONUS,
    EXPENSIVE_ITEM_MULTIPLIER,
    EXPENSIVE_ITEM_PRICE,
    SHIPPING_COSTS,
)

def p(o, c, s):
    t = 0
    for i in o.items:
        if i.qty > 0:
            if i.price > EXPENSIVE_ITEM_PRICE:
                t = t + i.price * i.qty * EXPENSIVE_ITEM_MULTIPLIER
            else:
                t = t + i.price * i.qty
    if c == 'VIP':
        t = t * CUSTOMER_MULTIPLIERS["VIP"]
    elif c == 'GOLD':
        t = t * CUSTOMER_MULTIPLIERS["GOLD"]
    elif c == 'SILVER':
        t = t * CUSTOMER_MULTIPLIERS["SILVER"]
    if s == 'express':
        t = t  + SHIPPING_COSTS["express"]
    elif s == 'standard':
        t = t  + SHIPPING_COSTS["standard"]
    elif s == 'economy':
        t = t  + SHIPPING_COSTS["economy"]
    if t > BIG_ORDER_THRESHOLD:
        if c == 'VIP':
            t = t - BIG_ORDER_BONUSES["VIP"]
        elif c == 'GOLD':
            t = t - BIG_ORDER_BONUSES["GOLD"]
        else:
            t = t - DEFAULT_BIG_ORDER_BONUS
    if t < 0:
        t = 0
    return t


def p2(o, c, s):
    t = 0
    for i in o.items:
        if i.qty > 0:
            if i.price > EXPENSIVE_ITEM_PRICE:
                t = t + i.price * i.qty * EXPENSIVE_ITEM_MULTIPLIER
            else:
                t = t + i.price * i.qty
    if c == 'VIP':
        t = t * CUSTOMER_MULTIPLIERS["VIP"]
    elif c == 'GOLD':
        t = t * CUSTOMER_MULTIPLIERS["GOLD"]
    elif c == 'SILVER':
        t = t * CUSTOMER_MULTIPLIERS["SILVER"]
    if s == 'express':
        t = t  + SHIPPING_COSTS["express"]
    elif s == 'standard':
        t = t  + SHIPPING_COSTS["standard"]
    elif s == 'economy':
        t = t  + SHIPPING_COSTS["economy"]
    if t > BIG_ORDER_THRESHOLD:
        if c == 'VIP':
            t = t - BIG_ORDER_BONUSES["VIP"]
        elif c == 'GOLD':
            t = t - BIG_ORDER_BONUSES["GOLD"]
        else:
            t = t - DEFAULT_BIG_ORDER_BONUS
    if t < 0:
        t = 0
    return t


def send(o):
    try:
        # TODO: реализовать отправку email
        pass
    except:
        pass
    x = datetime.datetime.now()
    print(x)
    print("sent")


class O:
    def __init__(self):
        self.items = []
        self.customer = ''
        self.status = 'new'

    def add(self, p, q):
        self.items.append((p, q))
