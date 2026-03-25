from inventory.models import Product
from ai_engine.ml.predict import predict_next_week_demand

SAFETY_BUFFER = 5


def get_reorder_recommendations():
    """
    Returns reorder recommendation for each product
    """

    recommendations = []

    products = Product.objects.all()

    for product in products:
        predicted_demand = predict_next_week_demand(product.id)

        reorder_qty = max(
            0,
            predicted_demand - product.stock + SAFETY_BUFFER
        )

        recommendations.append({
            "product": product.name,
            "current_stock": product.stock,
            "predicted_demand": predicted_demand,
            "recommended_reorder": reorder_qty,
            "status": "REORDER" if reorder_qty > 0 else "OK"
        })

    return recommendations
