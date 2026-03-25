from collections import defaultdict
from datetime import timedelta

from django.db.models import Sum
from django.utils.timezone import now

from sales.models import Order


def build_weekly_demand_dataset(weeks=12):
    """
    Builds ML-ready weekly demand dataset.
    Each row predicts next week's demand per product.
    """

    end_date = now()
    start_date = end_date - timedelta(weeks=weeks + 1)

    orders = (
        Order.objects
        .filter(created_at__gte=start_date)
        .values('product_id', 'created_at')
        .annotate(total_sold=Sum('quantity'))
        .order_by('created_at')
    )

    weekly_sales = defaultdict(lambda: defaultdict(int))

    for order in orders:
        week_index = order['created_at'].isocalendar()[1]
        product_id = order['product_id']
        weekly_sales[product_id][week_index] += order['total_sold']

    dataset = []

    for product_id, weeks_data in weekly_sales.items():
        sorted_weeks = sorted(weeks_data.keys())

        for i in range(len(sorted_weeks) - 1):
            dataset.append({
                "product_id": product_id,
                "week_index": sorted_weeks[i],
                "total_sold": weeks_data[sorted_weeks[i]],
                "target_next_week": weeks_data[sorted_weeks[i + 1]],
            })

    return dataset
