from django.db import models
from django.contrib.auth.models import User
from restaurant.models import Food


class Order(models.Model):

    STATUS = (
        ('Pending','Pending'),
        ('Preparing','Preparing'),
        ('Out for Delivery','Out for Delivery'),
        ('Delivered','Delivered'),
    )

    user = models.ForeignKey(User,on_delete=models.CASCADE)
    total_price = models.DecimalField(max_digits=8,decimal_places=2)
    status = models.CharField(max_length=50,choices=STATUS,default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)


class OrderItem(models.Model):

    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    food = models.ForeignKey(Food,on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=6,decimal_places=2)

    def subtotal(self):
        return self.price * self.quantity