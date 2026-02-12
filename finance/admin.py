from django.contrib import admin
from .models import User, Wallet, Income, Expense, Transaction, SupportMessage

class IncomeAdmin(admin.ModelAdmin):
    list_display = ('user', 'wallet', 'category', 'amount_sum', 'amount_usd', 'created_at')

class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('user', 'wallet', 'category', 'amount_sum', 'amount_usd', 'created_at')

class TransactionAdmin(admin.ModelAdmin):
    list_display = ('sender_wallet', 'receiver_wallet', 'amount_sum', 'amount_usd', 'created_at')

class SupportAdmin(admin.ModelAdmin):
    list_display = ('user', 'message', 'is_read', 'created_at')

admin.site.register(User)
admin.site.register(Wallet)
admin.site.register(Income, IncomeAdmin)
admin.site.register(Expense, ExpenseAdmin)
admin.site.register(Transaction, TransactionAdmin)
admin.site.register(SupportMessage, SupportAdmin)

