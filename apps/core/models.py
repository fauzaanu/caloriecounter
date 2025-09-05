from datetime import datetime

from django.db import models
from django.db.models import Max


# Create your models here.


class Meal(models.Model):
    timestamp = models.DateTimeField(null=True, blank=True)
    date = models.ForeignKey('Day', on_delete=models.CASCADE)
    meal_description = models.TextField()

    # For AI : used to generate meal_description and calories count
    meal_picture = models.ImageField(null=True, blank=True)
    meal_description_voice = models.FileField(null=True, blank=True)

    estimated_calories = models.IntegerField()

    def save(self, *args, **kwargs):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        super().save(*args, **kwargs)


class Day(models.Model):
    date = models.DateField(auto_now_add=True)
    weight = models.FloatField()
    weight_difference = models.FloatField()

    # So now we can know the weight and total calories
    # (by counting all the meals belonging to the day)

    # and so... we can also check the prev recorded Day and see
    # what was its weight. which is how we get the weight difference

    def save(self, *args, **kwargs):
        # Calculate weight_difference before saving
        previous_day = Day.objects.filter(date__lt=self.date).aggregate(max_date=Max('date'))
        if previous_day['max_date']:
            previous = Day.objects.get(date=previous_day['max_date'])
            self.weight_difference = self.weight - previous.weight
        else:
            self.weight_difference = 0.0

        super().save(*args, **kwargs)
