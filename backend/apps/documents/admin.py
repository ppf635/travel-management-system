from django.contrib import admin
from .models import BalanceNotice, FinancialExport

admin.site.register(BalanceNotice)
admin.site.register(FinancialExport)
