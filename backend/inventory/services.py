import os
from .models import Product

LOW_STOCK_THRESHOLD = 10
CRITICAL_STOCK_THRESHOLD = 5


def evaluate_inventory_status(product):
    if product.stock <= CRITICAL_STOCK_THRESHOLD:
        return {
            "status": "CRITICAL",
            "severity": "HIGH",
            "action": "Reorder immediately"
        }

    elif product.stock <= LOW_STOCK_THRESHOLD:
        return {
            "status": "LOW_STOCK",
            "severity": "MEDIUM",
            "action": "Reorder soon"
        }

    return {
        "status": "IN_STOCK",
        "severity": "LOW",
        "action": "No action needed"
    }


def get_product_stock_data():
    products = Product.objects.all()
    response = []

    for product in products:
        inventory_state = evaluate_inventory_status(product)

        response.append({
            "product_id": product.id,
            "product_name": product.name,
            "price": product.price,
            "cost": product.cost,
            "stock": product.stock,
            **inventory_state
        })

    return response
def get_inventory_alerts():
    products = Product.objects.all()
    alerts = []

    from notifications import send_email, send_whatsapp_message
    from tasks import enqueue_notification

    email_recipient = os.getenv('EMAIL_RECIPIENT')
    whatsapp_recipient = os.getenv('WHATSAPP_RECIPIENT')

    for product in products:
        if product.stock <= CRITICAL_STOCK_THRESHOLD:
            alert = {
                "product_id": product.id,
                "product_name": product.name,
                "stock": product.stock,
                "alert_level": "CRITICAL",
                "message": "Stock critically low. Reorder immediately."
            }
            alerts.append(alert)
            # send notifications asynchronously
            body = f"ALERT: {product.name} stock is CRITICAL ({product.stock}). Reorder immediately."
            enqueue_notification("Inventory Critical Alert", body,
                                 email=email_recipient,
                                 whatsapp=whatsapp_recipient)

        elif product.stock <= LOW_STOCK_THRESHOLD:
            alert = {
                "product_id": product.id,
                "product_name": product.name,
                "stock": product.stock,
                "alert_level": "LOW_STOCK",
                "message": "Stock running low. Plan reorder."
            }
            alerts.append(alert)
            body = f"NOTICE: {product.name} stock is low ({product.stock}). Consider reordering."
            enqueue_notification("Inventory Low Stock", body,
                                 email=email_recipient,
                                 whatsapp=whatsapp_recipient)

    return alerts
