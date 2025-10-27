from django.db import models

class Product(models.Model):
    TARGET_GROUP_CHOICES = [
        ('men', 'Men'),
        ('women', 'Women'),
        ('unisex', 'Unisex'),
        ('kids', 'Kids'),
    ]

    CLOTH_TYPE_CHOICES = [
        ('tshirt', 'T-Shirt'),
        ('trousers', 'Trousers'),
        ('gown', 'Gown'),
        ('shorts', 'Shorts'),
        ('hoodie', 'Hoodie'),
    ]

    SIZE_CHOICES = [
        ('XS', 'Extra Small'),
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'Extra Large'),
    ]

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField(blank=True)
    stock = models.PositiveIntegerField(default=0)
    target_group = models.CharField(max_length=10, choices=TARGET_GROUP_CHOICES)
    cloth_type = models.CharField(max_length=20, choices=CLOTH_TYPE_CHOICES)
    size = models.CharField(max_length=5, choices=SIZE_CHOICES)

    def __str__(self):
        return self.name

class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Order #{self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)

    def get_total(self):
        return self.product.price * self.quantity