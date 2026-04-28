from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta

class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    BILLING_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Yearly', 'Yearly'),
    ]

    name = models.CharField(max_length=100)
    cost = models.DecimalField(max_digits=8, decimal_places=2)
    billing_cycle = models.CharField(max_length=10, choices=BILLING_CHOICES)
    start_date = models.DateField()
    next_billing_date = models.DateField(blank=True, null=True)

    def save(self, *args, **kwargs):
        # 📅 Auto-calculate next billing date ONLY if not set
        if not self.next_billing_date:
            if self.billing_cycle == 'Monthly':
                self.next_billing_date = self.start_date + timedelta(days=30)
            elif self.billing_cycle == 'Yearly':
                self.next_billing_date = self.start_date + timedelta(days=365)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name