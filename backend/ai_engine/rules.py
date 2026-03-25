from .constants import (
    LOW_STOCK_THRESHOLD,
    VERY_LOW_STOCK_THRESHOLD,
    LOW_SALES_THRESHOLD,
)


def stock_decision(stock):
    if stock <= VERY_LOW_STOCK_THRESHOLD:
        return {
            "decision": "REORDER IMMEDIATELY",
            "alert": "CRITICAL"
        }
    elif stock <= LOW_STOCK_THRESHOLD:
        return {
            "decision": "Monitor stock",
            "alert": "WARNING"
        }
    return {
        "decision": "Stock healthy",
        "alert": "OK"
    }


def analyze_sales_performance(product_sales):
    low_sales = [
        p for p in product_sales
        if p["total_sold"] <= LOW_SALES_THRESHOLD
    ]

    return {
        "low_sales_count": len(low_sales),
        "message": "Review low-performing products"
        if low_sales else "Sales performance healthy"
    }


def predict_demand(sales_data):
    """
    Rule-based placeholder (NOT ML)
    """
    if not sales_data:
        return "Insufficient data"

    avg = sum(p["total_sold"] for p in sales_data) / len(sales_data)
    return round(avg, 2)
