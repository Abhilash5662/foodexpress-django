from django.db import models
from django.contrib.auth.models import User
from restaurant.models import Food
from django.utils import timezone


class Cart(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE)
    food = models.ForeignKey(Food,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    added_at = models.DateTimeField(default=timezone.now)

    def total_price(self):
        return self.food.price * self.quantity