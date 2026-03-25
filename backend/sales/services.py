import os
from django.db.models import Sum, F
from .models import Order


def get_sales_analytics():
    orders = Order.objects.all()

    total_orders = orders.count()

    total_revenue = orders.aggregate(
        revenue=Sum(F('quantity') * F('product__price'))
    )['revenue'] or 0

    product_sales = (
        orders
        .values('product__name')
        .annotate(total_sold=Sum('quantity'))
        .order_by('-total_sold')
    )

    return {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "top_products": list(product_sales[:3]),
        "low_sales_products": list(product_sales.filter(total_sold__lte=2)),
        "period": "last 30 days"
    }


def get_demand_forecast():
    return {
        "message": "Forecast module locked. ML will be added after stabilization."
    }


from django.db.models import Sum, F
from inventory.models import Product
from .models import Order

DEAD_SALES_THRESHOLD = 2


def get_top_selling_products(limit=5):
    return list(
        Order.objects
        .values('product__name')
        .annotate(total_sold=Sum('quantity'))
        .order_by('-total_sold')[:limit]
    )


def get_dead_products():
    return list(
        Order.objects
        .values('product__name')
        .annotate(total_sold=Sum('quantity'))
        .filter(total_sold__lte=DEAD_SALES_THRESHOLD)
        .order_by('total_sold')
    )


def get_sales_intelligence_summary():
    total_orders = Order.objects.count()

    total_revenue = Order.objects.aggregate(
        revenue=Sum(F('quantity') * F('product__price'))
    )['revenue'] or 0

    # send alerts if dead products exist (async)
    from notifications import send_email, send_whatsapp_message
    from tasks import enqueue_notification
    email_recipient = os.getenv('EMAIL_RECIPIENT')
    whatsapp_recipient = os.getenv('WHATSAPP_RECIPIENT')
    dead = get_dead_products()
    if dead:
        body = f"Sales alert: {len(dead)} dead products detected."
        enqueue_notification("Dead Products Alert", body,
                             email=email_recipient,
                             whatsapp=whatsapp_recipient)

    return {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "top_products": get_top_selling_products(),
        "dead_products": dead
    }


from django.db.models import Sum
from django.db.models.functions import TruncDate
from .models import Order

def get_sales_trend():
    trend = (
        Order.objects
        .annotate(date=TruncDate('created_at'))
        .values('date')
        .annotate(revenue=Sum('quantity'))
        .order_by('date')
    )

    return list(trend)


# ===== PROFIT ANALYTICS =====

def get_profit_trend():
    """Calculate daily profit trend (Revenue - Cost of Goods)"""
    trend = (
        Order.objects
        .annotate(date=TruncDate('created_at'))
        .values('date')
        .annotate(
            revenue=Sum(F('quantity') * F('product__price')),
            cost=Sum(F('quantity') * F('product__cost'))
        )
        .order_by('date')
    )
    
    result = []
    for item in trend:
        profit = (item['revenue'] or 0) - (item['cost'] or 0)
        result.append({
            'date': item['date'],
            'revenue': item['revenue'] or 0,
            'cost': item['cost'] or 0,
            'profit': profit
        })
    
    return result


def get_profit_analytics():
    """Get comprehensive profit analytics"""
    orders = Order.objects.all()
    
    total_revenue = orders.aggregate(
        revenue=Sum(F('quantity') * F('product__price'))
    )['revenue'] or 0
    
    total_cost = orders.aggregate(
        cost=Sum(F('quantity') * F('product__cost'))
    )['cost'] or 0
    
    total_profit = total_revenue - total_cost
    profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0
    
    # Product-level profitability
    product_profitability = (
        orders
        .values('product__name', 'product__id')
        .annotate(
            revenue=Sum(F('quantity') * F('product__price')),
            cost=Sum(F('quantity') * F('product__cost')),
            quantity_sold=Sum('quantity')
        )
        .order_by('-revenue')
    )
    
    product_data = []
    for item in product_profitability:
        profit = (item['revenue'] or 0) - (item['cost'] or 0)
        margin = (profit / item['revenue'] * 100) if item['revenue'] > 0 else 0
        product_data.append({
            'product': item['product__name'],
            'revenue': item['revenue'] or 0,
            'cost': item['cost'] or 0,
            'profit': profit,
            'margin': round(margin, 2),
            'quantity': item['quantity_sold'] or 0
        })
    
    # Most profitable products
    most_profitable = sorted(product_data, key=lambda x: x['profit'], reverse=True)[:3]
    
    # Least profitable (but sold)
    least_profitable = sorted([p for p in product_data if p['quantity'] > 0], 
                             key=lambda x: x['margin'])[:3]
    
    # notify if low margin (async)
    from notifications import send_email, send_whatsapp_message
    from tasks import enqueue_notification
    email_recipient = os.getenv('EMAIL_RECIPIENT')
    whatsapp_recipient = os.getenv('WHATSAPP_RECIPIENT')
    if profit_margin < 10:
        enqueue_notification(
            "Low Profit Margin Alert",
            f"Overall profit margin is low: {profit_margin}%.",
            email=email_recipient,
            whatsapp=whatsapp_recipient,
        )

    return {
        "total_revenue": round(total_revenue, 2),
        "total_cost": round(total_cost, 2),
        "total_profit": round(total_profit, 2),
        "profit_margin": round(profit_margin, 2),
        "most_profitable": most_profitable,
        "least_profitable": least_profitable,
        "all_products": product_data
    }