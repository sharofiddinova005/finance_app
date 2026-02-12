from django import forms
from .models import Wallet, Income, Expense, Transaction, SupportMessage
from .utils import sum_to_usd, usd_to_sum

CURRENCY_CHOICES = [
    ('sum', "So'm"),
    ('usd', "USD")
]

# ================= INCOME FORM =================
class IncomeForm(forms.ModelForm):
    currency = forms.ChoiceField(choices=CURRENCY_CHOICES)

    class Meta:
        model = Income
        fields = ['wallet', 'category', 'amount_sum', 'amount_usd', 'currency']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Wallet querysetini foydalanuvchi uchun emas, hammasini ko'rsatadi
        self.fields['wallet'].queryset = Wallet.objects.all()


    def save(self, commit=True):
        instance = super().save(commit=False)
        if self.cleaned_data.get('currency') == 'sum':
            instance.amount_usd = sum_to_usd(instance.amount_sum)
        else:
            instance.amount_sum = usd_to_sum(instance.amount_usd)
        if commit:
            instance.save()
        return instance


# ================= EXPENSE FORM =================
class ExpenseForm(forms.ModelForm):
    currency = forms.ChoiceField(choices=CURRENCY_CHOICES)

    class Meta:
        model = Expense
        fields = ['wallet', 'category', 'amount_sum', 'amount_usd', 'currency']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['wallet'].queryset = Wallet.objects.all()


    def save(self, commit=True):
        instance = super().save(commit=False)
        if self.cleaned_data.get('currency') == 'sum':
            instance.amount_usd = sum_to_usd(instance.amount_sum)
        else:
            instance.amount_sum = usd_to_sum(instance.amount_usd)
        if commit:
            instance.save()
        return instance


# ================= TRANSFER FORM =================
class TransferForm(forms.Form):
    sender = forms.ModelChoiceField(queryset=Wallet.objects.all())
    receiver = forms.ModelChoiceField(queryset=Wallet.objects.all())
    amount = forms.FloatField(min_value=0)
    currency = forms.ChoiceField(choices=CURRENCY_CHOICES)


# ================= SUPPORT FORM =================
class SupportForm(forms.ModelForm):
    class Meta:
        model = SupportMessage
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4, 'cols': 40, 'placeholder': 'Xabar yozing...'})
        }
