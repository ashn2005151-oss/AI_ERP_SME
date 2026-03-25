from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    cost = models.FloatField(default=0)  # Cost of goods
    stock = models.IntegerField()

    def __str__(self):
        return self.name
class StockAlert(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    stock_level = models.IntegerField()
    message = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Alert for {self.product.name}"
