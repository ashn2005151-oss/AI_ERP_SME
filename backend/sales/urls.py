from django.urls import path
from .views import sales_analytics, demand_forecast, sales_intelligence
from .views import sales_trend, profit_trend, profit_analytics
from .views import ml_forecast

urlpatterns = [
    path('analytics/', sales_analytics),
    path('forecast/', demand_forecast),
    path('intelligence/', sales_intelligence),
    path('ml-forecast/', ml_forecast),
    path('trend/', sales_trend),
    path('profit/trend/', profit_trend),
    path('profit/analytics/', profit_analytics),
    
]


