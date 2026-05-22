from datetime import datetime

from tools.order_tools import get_order
from tools.product_tools import get_product


def evaluate_return(order_id):
    order = get_order(order_id)

    if not order:
        return {
            "eligible": False,
            "reason": "Order ID not found."
        }

    product = get_product(order["product_id"])

    if not product:
        return {
            "eligible": False,
            "reason": "Product not found."
        }

    order_date = datetime.strptime(order["order_date"], "%Y-%m-%d")
    today = datetime.today()
    days_passed = (today - order_date).days 

    if product["is_clearance"]:
        return {
            "eligible": False,
            "reason": "Clearance items are final sale and cannot be returned."
        }

    if product["vendor"] == "Aurelia Couture":
        return {
            "eligible": True,
            "refund": False,
            "exchange_only": True,
            "reason": "Aurelia Couture items are exchange-only."
        }

    if product["vendor"] == "Nocturne":
        if days_passed <= 21:
            return {
                "eligible": True,
                "refund": True,
                "reason": "Eligible under Nocturne 21-day return policy."
            }

        return {
            "eligible": False,
            "reason": "Return window expired for Nocturne item."
        }

    if product["is_sale"]:
        if days_passed <= 7:
            return {
                "eligible": True,
                "refund": False,
                "store_credit": True,
                "reason": "Sale items qualify for store credit within 7 days."
            }

        return {
            "eligible": False,
            "reason": "Sale item return window expired."
        }

    if days_passed <= 14:
        return {
            "eligible": True,
            "refund": True,
            "reason": "Eligible for full refund within 14-day window."
        }

    return {
        "eligible": False,
        "reason": "Normal return window expired."
    }