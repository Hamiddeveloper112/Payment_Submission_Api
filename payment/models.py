from django.db import models

class Payment(models.Model):
    card_no = models.CharField(max_length=16)
    cvv = models.CharField(max_length=3)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.card_no