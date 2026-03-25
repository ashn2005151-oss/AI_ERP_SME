from django.contrib import admin
from .models import Product, StockAlert

admin.site.register(Product)
admin.site.register(StockAlert)
