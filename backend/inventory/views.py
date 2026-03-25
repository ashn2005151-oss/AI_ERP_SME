from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import get_product_stock_data,get_inventory_alerts
from ai_engine.ml.reorder import get_reorder_recommendations

@api_view(['GET'])
def product_list(request):
    return Response(get_product_stock_data())

@api_view(['GET'])
def stock_alerts(request):
    return Response(get_inventory_alerts())

@api_view(['GET'])
def reorder_recommendations(request):
    return Response(get_reorder_recommendations())

