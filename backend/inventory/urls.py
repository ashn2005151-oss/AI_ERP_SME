from django.urls import path
from .views import product_list, stock_alerts,reorder_recommendations

urlpatterns = [
    path('products/', product_list),
    path('stock-alerts/', stock_alerts),
    path('reorder/', reorder_recommendations),
   
]
