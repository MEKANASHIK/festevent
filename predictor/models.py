from django.db import models


class Prediction(models.Model):
    """Store each house price prediction in the database."""
    # Input features
    area          = models.IntegerField()
    bedrooms      = models.IntegerField()
    bathrooms     = models.IntegerField()
    floors        = models.IntegerField()
    garage        = models.IntegerField()
    age           = models.IntegerField()
    distance_city = models.FloatField()
    condition     = models.IntegerField()
    pool          = models.BooleanField(default=False)
    garden        = models.BooleanField(default=False)

    # Output
    predicted_price = models.DecimalField(max_digits=12, decimal_places=2)
    price_low       = models.DecimalField(max_digits=12, decimal_places=2)
    price_high      = models.DecimalField(max_digits=12, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Prediction #{self.id} — ${self.predicted_price:,.0f}"
