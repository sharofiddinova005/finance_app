from django.db import models
from django.contrib.auth.models import AbstractUser
from finance.utils import sum_to_usd, usd_to_sum

# ================= USER =================
class User(AbstractUser):
    phone = models.CharField(max_length=15, unique=True)
    pin = models.CharField(max_length=4)

    def __str__(self):
        return self.username

# ================= WALLET =================
class Wallet(models.Model):
    WALLET_TYPES = [
        ('cash', 'Naqt pul'),
        ('uzcard', 'Uzcard'),
        ('humo', 'Humo'),
        ('visa', 'Visa'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    wallet_type = models.CharField(max_length=10, choices=WALLET_TYPES, default='cash')
    balance_sum = models.FloatField(default=0)
    balance_usd = models.FloatField(default=0)

    def __str__(self):
        return f"{self.name} ({self.wallet_type})"

    # ================= WALLET OPERATIONS =================
    def deposit(self, amount, currency='sum'):
        if currency == 'sum':
            self.balance_sum += amount
            self.balance_usd += sum_to_usd(amount)
        else:
            self.balance_usd += amount
            self.balance_sum += usd_to_sum(amount)
        self.save()

    def withdraw(self, amount, currency='sum'):
        if currency == 'sum':
            self.balance_sum -= amount
            self.balance_usd -= sum_to_usd(amount)
        else:
            self.balance_usd -= amount
            self.balance_sum -= usd_to_sum(amount)
        self.save()

# ================= INCOME =================
class Income(models.Model):
    CATEGORY_CHOICES = [
        ('monthly', 'Oylik'),
        ('business', 'Biznes'),
        ('daily', 'Kunlik daromat'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    amount_sum = models.FloatField()
    amount_usd = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.amount_sum}"

# ================= EXPENSE =================
class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('food', 'Ovqatlanish'),
        ('transport', 'Transport'),
        ('utilities', 'Komunal'),
        ('personal', 'Shaxsiy'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    amount_sum = models.FloatField()
    amount_usd = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.amount_sum}"

# ================= TRANSACTION =================
class Transaction(models.Model):
    sender_wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name='sent_transactions')
    receiver_wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name='received_transactions')
    amount_sum = models.FloatField()
    amount_usd = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

# ================= SUPPORT =================
class SupportMessage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
