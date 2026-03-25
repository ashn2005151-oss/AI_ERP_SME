from .rules import stock_decision
from django.db.models import Sum
from django.utils.timezone import now
from datetime import timedelta

from sales.models import Order
from .constants import LOW_SALES_THRESHOLD


def evaluate_stock(product):
    decision = stock_decision(product.stock)

    return {
        "name": product.name,
        "price": product.price,
        "stock": product.stock,
        "decision": decision["decision"],
        "alert": decision["alert"]
    }


def get_sales_timeseries(days=30):
    start_date = now() - timedelta(days=days)

    sales = (
        Order.objects
        .filter(created_at__gte=start_date)
        .values("product__name")
        .annotate(total_sold=Sum("quantity"))
        .order_by("-total_sold")
    )

    return list(sales)



from inventory.models import Product
from sales.models import Order
from django.db.models import Sum, F

def get_dashboard_summary():
    total_products = Product.objects.count()
    low_stock = Product.objects.filter(stock__lte=10).count()
    out_of_stock = Product.objects.filter(stock=0).count()

    total_orders = Order.objects.count()
    total_revenue = (
        Order.objects.aggregate(
            revenue=Sum(F('quantity') * F('product__price'))
        )['revenue'] or 0
    )

    top_product = (
        Order.objects
        .values('product__name')
        .annotate(total_sold=Sum('quantity'))
        .order_by('-total_sold')
        .first()
    )

    return {
        "inventory": {
            "total_products": total_products,
            "low_stock_products": low_stock,
            "out_of_stock_products": out_of_stock,
        },
        "sales": {
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "top_product": top_product,
        }
    }


# ===== AI DECISION ALERTS =====

def generate_ai_decisions():
    """Generate AI-powered business decisions and alerts"""
    decisions = []

    # Inventory Decisions
    critical_stock = Product.objects.filter(stock__lte=5)
    low_stock = Product.objects.filter(stock__gt=5, stock__lte=20)

    for product in critical_stock:
        decisions.append({
            "type": "inventory",
            "priority": "CRITICAL",
            "title": f"🚨 CRITICAL: {product.name} Stock Depleted",
            "message": f"Stock level: {product.stock} units. Immediate reorder required.",
            "decision": "REORDER_IMMEDIATELY",
            "action_required": True,
            "product_id": product.id,
            "product_name": product.name,
            "current_stock": product.stock,
            "recommended_action": f"Order at least {20 - product.stock} units immediately"
        })

    for product in low_stock:
        decisions.append({
            "type": "inventory",
            "priority": "HIGH",
            "title": f"⚠️ WARNING: {product.name} Low Stock",
            "message": f"Stock level: {product.stock} units. Monitor closely.",
            "decision": "MONITOR_STOCK",
            "action_required": True,
            "product_id": product.id,
            "product_name": product.name,
            "current_stock": product.stock,
            "recommended_action": f"Plan reorder when stock reaches {product.stock - 10} units"
        })

    # Sales Performance Decisions
    total_orders = Order.objects.count()
    if total_orders > 0:
        # Find dead products (very low sales or never sold)
        sold_products = set(Order.objects.values_list('product__name', flat=True))
        all_products = set(Product.objects.values_list('name', flat=True))
        never_sold_products = all_products - sold_products

        # Add never sold products as dead products
        for product_name in never_sold_products:
            product = Product.objects.get(name=product_name)
            decisions.append({
                "type": "sales",
                "priority": "MEDIUM",
                "title": f"📉 NEVER SOLD: {product_name}",
                "message": f"This product has never been sold. Consider marketing or discontinuation.",
                "decision": "REVIEW_PRODUCT_STRATEGY",
                "action_required": True,
                "product_id": product.id,
                "product_name": product_name,
                "total_sold": 0,
                "recommended_action": "Implement marketing campaign or consider product discontinuation"
            })

        # Find products with very low sales
        dead_products = (
            Order.objects
            .values('product__name', 'product__id')
            .annotate(total_sold=Sum('quantity'))
            .filter(total_sold__lte=2)
        )

        for product in dead_products:
            decisions.append({
                "type": "sales",
                "priority": "MEDIUM",
                "title": f"📉 DEAD PRODUCT: {product['product__name']}",
                "message": f"Only {product['total_sold']} units sold. Consider discontinuation or marketing push.",
                "decision": "REVIEW_PRODUCT_STRATEGY",
                "action_required": True,
                "product_id": product['product__id'],
                "product_name": product['product__name'],
                "total_sold": product['total_sold'],
                "recommended_action": "Review pricing, marketing, or consider product discontinuation"
            })

        # Profitability Analysis
        profit_data = (
            Order.objects
            .values('product__name', 'product__id')
            .annotate(
                revenue=Sum(F('quantity') * F('product__price')),
                cost=Sum(F('quantity') * F('product__cost')),
                quantity=Sum('quantity')
            )
        )

        for product in profit_data:
            revenue = product['revenue'] or 0
            cost = product['cost'] or 0
            profit = revenue - cost
            margin = (profit / revenue * 100) if revenue > 0 else 0

            if margin < 10 and product['quantity'] > 0:
                decisions.append({
                    "type": "profitability",
                    "priority": "HIGH",
                    "title": f"💰 LOW MARGIN: {product['product__name']}",
                    "message": f"Profit margin: {margin:.1f}%. Cost optimization needed.",
                    "decision": "OPTIMIZE_COSTS",
                    "action_required": True,
                    "product_id": product['product__id'],
                    "product_name": product['product__name'],
                    "profit_margin": round(margin, 1),
                    "current_cost": cost,
                    "recommended_action": "Negotiate better supplier terms or increase pricing"
                })

    # Business Health Decisions
    total_revenue = Order.objects.aggregate(
        revenue=Sum(F('quantity') * F('product__price'))
    )['revenue'] or 0

    total_products = Product.objects.count()
    active_products = Order.objects.values('product').distinct().count()

    if total_revenue > 10000:
        decisions.append({
            "type": "business",
            "priority": "LOW",
            "title": "🎉 EXCELLENT PERFORMANCE",
            "message": f"Revenue: ${total_revenue:.2f}. Business is thriving!",
            "decision": "MAINTAIN_STRATEGY",
            "action_required": False,
            "recommended_action": "Continue current successful strategies"
        })
    elif total_revenue < 1000:
        decisions.append({
            "type": "business",
            "priority": "CRITICAL",
            "title": "🚨 BUSINESS ALERT: Low Revenue",
            "message": f"Revenue: ${total_revenue:.2f}. Immediate action required.",
            "decision": "BOOST_SALES",
            "action_required": True,
            "recommended_action": "Implement marketing campaigns, promotions, or sales strategies"
        })

    # Add a test alert for demonstration
    decisions.append({
        "type": "system",
        "priority": "LOW",
        "title": "🤖 AI System Active",
        "message": "AI decision engine is monitoring your business 24/7.",
        "decision": "SYSTEM_OPERATIONAL",
        "action_required": False,
        "recommended_action": "AI alerts will be sent automatically when issues are detected"
    })

    # Sort by priority
    priority_order = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}
    decisions.sort(key=lambda x: priority_order.get(x['priority'], 4))

    return decisions


def get_ai_alerts_summary():
    """Get summary of AI decision alerts"""
    decisions = generate_ai_decisions()

    critical_count = len([d for d in decisions if d['priority'] == 'CRITICAL'])
    high_count = len([d for d in decisions if d['priority'] == 'HIGH'])
    medium_count = len([d for d in decisions if d['priority'] == 'MEDIUM'])
    low_count = len([d for d in decisions if d['priority'] == 'LOW'])

    return {
        "total_alerts": len(decisions),
        "critical_alerts": critical_count,
        "high_alerts": high_count,
        "medium_alerts": medium_count,
        "low_alerts": low_count,
        "alerts": decisions[:10]  # Return top 10 alerts
    }
