"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from ai_engine import views as ai_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('inventory.urls')),
    path('api/sales/', include('sales.urls')),
    path('api/dashboard/summary/', ai_views.dashboard_summary),
    path('api/ai/decision-alerts/', ai_views.ai_decision_alerts),
    path('api/notifications/send/', ai_views.send_alert_notification),
    # Authentication routes
    path('api/auth/register/', ai_views.register_user),
    path('api/auth/login/', ai_views.login_user),

]

