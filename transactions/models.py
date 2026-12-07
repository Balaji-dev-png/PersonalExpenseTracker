from django.db import models
from categories.models import Category
# Create your models here.


class Transaction(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="transactions")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    note = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return f"{self.category.name} - {self.amount}"




class Budget(models.Model):
    category = models.OneToOneField(Category, on_delete=models.CASCADE)
    monthly_limit = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return f"{self.category.name} Limit: {self.monthly_limit}"