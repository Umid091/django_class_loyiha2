from django.db import models

from django.db import models
from products.models import Product  # Mahsulot bilan bog'lash uchun


class Customer(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=13)
    email = models.EmailField(unique=True, blank=True, null=True)
    address = models.TextField()

    def __str__(self):
        return self.full_name


class Order(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('delivered', 'Yetkazib berildi'),
        ('cancelled', 'Bekor qilindi'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id} | {self.customer.full_name}"
