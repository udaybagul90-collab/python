from django.db import models



class Playlist(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    item_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.FloatField()

    def __str__(self):
        return self.item_name

class Cart(models.Model):
    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()

    def __str__(self):
        return self.product_name

class Ticket(models.Model):
    movie_name = models.CharField(max_length=100)
    seat_number = models.CharField(max_length=20)

    def __str__(self):
        return self.movie_name