import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from inventory.models import Product
from sales.models import Order

def create_fake_data():
    # Clear existing data
    Order.objects.all().delete()
    Product.objects.all().delete()

    # Create products
    products_data = [
        {"name": "Laptop", "price": 1200.0, "cost": 800.0, "stock": 50},
        {"name": "Mouse", "price": 25.0, "cost": 15.0, "stock": 200},
        {"name": "Keyboard", "price": 75.0, "cost": 45.0, "stock": 150},
        {"name": "Monitor", "price": 300.0, "cost": 200.0, "stock": 30},
        {"name": "Headphones", "price": 150.0, "cost": 90.0, "stock": 80},
        {"name": "USB Drive", "price": 20.0, "cost": 12.0, "stock": 300},
        {"name": "Webcam", "price": 80.0, "cost": 50.0, "stock": 60},
        {"name": "Printer", "price": 200.0, "cost": 130.0, "stock": 25},
        {"name": "Router", "price": 100.0, "cost": 65.0, "stock": 40},
        {"name": "External HDD", "price": 120.0, "cost": 75.0, "stock": 35},
    ]

    products = []
    for prod_data in products_data:
        product = Product.objects.create(**prod_data)
        products.append(product)
        print(f"Created product: {product.name}")

    # Create historical orders over the past 6 months
    end_date = datetime.now()
    start_date = end_date - timedelta(days=180)  # 6 months ago

    total_orders = 0

    # Generate orders for each week
    current_date = start_date
    while current_date < end_date:
        # Random number of orders per week (2-10)
        orders_this_week = random.randint(2, 10)

        for _ in range(orders_this_week):
            # Random product
            product = random.choice(products)

            # Random quantity (1-20, but not more than current stock)
            max_quantity = min(20, product.stock)
            if max_quantity > 0:
                quantity = random.randint(1, max_quantity)

                # Random date within the week
                order_date = current_date + timedelta(
                    days=random.randint(0, 6),
                    hours=random.randint(0, 23),
                    minutes=random.randint(0, 59)
                )

                # Create order (this will automatically reduce stock)
                try:
                    Order.objects.create(
                        product=product,
                        quantity=quantity,
                        created_at=order_date
                    )
                    total_orders += 1
                    print(f"Created order: {product.name} x{quantity} on {order_date.date()}")
                except Exception as e:
                    print(f"Failed to create order: {e}")

        current_date += timedelta(days=7)

    print(f"\nFake data creation complete!")
    print(f"Products created: {len(products)}")
    print(f"Orders created: {total_orders}")

    # Update stock levels to reflect current inventory (add some back)
    for product in products:
        # Add some stock back to simulate restocking
        additional_stock = random.randint(10, 50)
        product.stock += additional_stock
        product.save()
        print(f"Updated {product.name} stock to {product.stock}")

if __name__ == "__main__":
    create_fake_data()