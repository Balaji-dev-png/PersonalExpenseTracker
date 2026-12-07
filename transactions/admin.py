from django.contrib import admin
from .models import Transaction, Budget
# Register your models here.


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "category", "amount", "date", "note")



@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ("id", "category", "monthly_limit")