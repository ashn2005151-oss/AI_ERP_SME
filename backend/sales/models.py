from django.db import models
from django.core.exceptions import ValidationError
from inventory.models import Product
from django.utils import timezone

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    created_at = models.DateTimeField(default=timezone.now)


    def save(self, *args, **kwargs):
        # Check stock before saving
        if self.quantity > self.product.stock:
            raise ValidationError("Not enough stock available")

        # Reduce stock
        self.product.stock -= self.quantity
        self.product.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"


















