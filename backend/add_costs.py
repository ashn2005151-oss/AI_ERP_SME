import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from inventory.models import Product

# Update existing products with cost values
products = Product.objects.all()
for product in products:
    if product.cost == 0:  # Only update if cost is 0
        # Set cost as 60% of price (typical markup)
        product.cost = product.price * 0.6
        product.save()
        print(f"Updated {product.name}: Cost = {product.cost}")

print(f"\nTotal products updated: {products.count()}")
