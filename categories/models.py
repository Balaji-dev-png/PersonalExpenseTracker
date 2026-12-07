from django.db import models

# Create your models here.
class Category(models.Model):
    class Type(models.TextChoices):
        INCOME = "IN", "Income"
        EXPENSE = "EX", "Expense"

    name = models.CharField(max_length=50)
    type = models.CharField(max_length=2, choices=Type.choices, default=Type.EXPENSE)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"