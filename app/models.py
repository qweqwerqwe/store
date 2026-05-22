from django.db import models
from django.contrib.auth.models import User


class Item(models.Model):
    article = models.CharField(max_length=20, null=False, unique=True)
    name = models.CharField(max_length=50, null=False)
    unit = models.CharField(max_length=10, null=False)
    price = models.IntegerField(null=False)
    supplier = models.CharField(max_length=50, null=False)
    manufacturer = models.CharField(max_length=50, null=False)
    category = models.CharField(max_length=50, null=False)
    dismount = models.IntegerField()
    amount = models.IntegerField()
    discription = models.CharField(max_length=100)
    picture = models.CharField(max_length=20, null=True)


class PickupPoint(models.Model):
    address = models.CharField(max_length=200)


class Order(models.Model):
    order_date = models.DateField(null=False)
    deliv_date = models.DateField(null=False)
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.IntegerField(null=False)
    status = models.CharField(null=False)


class OrderItem(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    amount = models.IntegerField(null=False)