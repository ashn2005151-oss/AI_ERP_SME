from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services import get_sales_analytics, get_demand_forecast
from ai_engine.ml.predict import predict_next_week_demand



@api_view(['GET'])
def sales_analytics(request):
    return Response(get_sales_analytics())


@api_view(['GET'])
def demand_forecast(request):
    return Response(get_demand_forecast())


from .services import get_sales_intelligence_summary


@api_view(['GET'])
def sales_intelligence(request):
    return Response(get_sales_intelligence_summary())

@api_view(['GET'])
def ml_forecast(request):
    predictions = predict_next_week_demand()
    return Response({
        "model": "Linear Regression",
        "horizon": "next_week",
        "predictions": predictions
    })


from .services import get_sales_trend, get_profit_trend, get_profit_analytics

@api_view(['GET'])
def sales_trend(request):
    return Response(get_sales_trend())


@api_view(['GET'])
def profit_trend(request):
    return Response(get_profit_trend())


@api_view(['GET'])
def profit_analytics(request):
    return Response(get_profit_analytics())