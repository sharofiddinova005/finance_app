from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.utils import timezone
from django.db.models import Sum
from datetime import timedelta
from django.utils.translation import gettext as _

from .models import Wallet, Income, Expense, Transaction, SupportMessage
from .utils import sum_to_usd, usd_to_sum
from .forms import IncomeForm, ExpenseForm, TransferForm, SupportForm

# ================= DASHBOARD =================
def dashboard(request):
    user = request.user

    # Foydalanuvchiga default wallet turlarini yaratish (agar bo'lmasa)
    default_wallets = [
        ('cash', 'Naqt pul'),
        ('uzcard', 'Uzcard'),
        ('humo', 'Humo'),
        ('visa', 'Visa'),
    ]
    for w_type, w_name in default_wallets:
        Wallet.objects.get_or_create(user=user, wallet_type=w_type, defaults={'name': w_name})

    wallets = Wallet.objects.filter(user=user)

    balances = {f"{w.wallet_type}_sum": w.balance_sum for w in wallets}
    balances_usd = {f"{w.wallet_type}_usd": w.balance_usd for w in wallets}

    today = timezone.now().date()
    dates = [today - timedelta(days=i) for i in range(6, -1, -1)]
    labels = [d.strftime('%Y-%m-%d') for d in dates]

    incomes = Income.objects.filter(user=user, created_at__date__gte=today - timedelta(days=6))
    expenses = Expense.objects.filter(user=user, created_at__date__gte=today - timedelta(days=6))

    daily_income = []
    daily_expense = []

    for d in dates:
        inc_total = incomes.filter(created_at__date=d).aggregate(Sum('amount_sum'))['amount_sum__sum'] or 0
        exp_total = expenses.filter(created_at__date=d).aggregate(Sum('amount_sum'))['amount_sum__sum'] or 0
        daily_income.append(float(inc_total))
        daily_expense.append(float(exp_total))

    context = {
        'cash_sum': balances.get('cash_sum', 0),
        'uzcard_sum': balances.get('uzcard_sum', 0),
        'humo_sum': balances.get('humo_sum', 0),
        'visa_sum': balances.get('visa_sum', 0),
        'labels': labels,
        'daily_income': daily_income,
        'daily_expense': daily_expense,
    }

    return render(request, 'finance/dashboard.html', context)


# ================= ADD INCOME VIEW =================
def add_income_view(request):
    user = request.user

    if request.method == 'POST':
        form = IncomeForm(request.POST)
        # Wallet querysetni faqat foydalanuvchiga moslab berish
        form.fields['wallet'].queryset = Wallet.objects.filter(user=user)

        if form.is_valid():
            income = form.save(commit=False)
            income.user = user

            currency = form.cleaned_data.get('currency')
            amount = income.amount_sum if currency == 'sum' else income.amount_usd
            income.wallet.deposit(amount, currency=currency)

            if currency == 'sum':
                income.amount_usd = sum_to_usd(income.amount_sum)
            else:
                income.amount_sum = usd_to_sum(income.amount_usd)

            income.save()
            return redirect('finance:dashboard')
    else:
        form = IncomeForm()
        form.fields['wallet'].queryset = Wallet.objects.filter(user=user)

    return render(request, 'finance/kirim_form.html', {'form': form})


# ================= ADD EXPENSE VIEW =================
def add_expense_view(request):
    user = request.user

    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        form.fields['wallet'].queryset = Wallet.objects.filter(user=user)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = user

            currency = form.cleaned_data.get('currency')
            amount = expense.amount_sum if currency == 'sum' else expense.amount_usd
            expense.wallet.withdraw(amount, currency=currency)

            if currency == 'sum':
                expense.amount_usd = sum_to_usd(expense.amount_sum)
            else:
                expense.amount_sum = usd_to_sum(expense.amount_usd)

            expense.save()
            return redirect('finance:dashboard')
    else:
        form = ExpenseForm()
        form.fields['wallet'].queryset = Wallet.objects.filter(user=user)

    return render(request, 'finance/chiqim_form.html', {'form': form})


# ================= TRANSFER VIEW =================
def transfer_view(request):
    user = request.user

    if request.method == 'POST':
        form = TransferForm(request.POST)
        form.fields['sender'].queryset = Wallet.objects.filter(user=user)
        form.fields['receiver'].queryset = Wallet.objects.exclude(user=user)

        if form.is_valid():
            sender = form.cleaned_data['sender']
            receiver = form.cleaned_data['receiver']
            amount = form.cleaned_data['amount']
            currency = form.cleaned_data['currency']

            sender.withdraw(amount, currency=currency)
            receiver.deposit(amount, currency=currency)

            a_sum = amount if currency == 'sum' else usd_to_sum(amount)
            a_usd = sum_to_usd(amount) if currency == 'sum' else amount

            Transaction.objects.create(
                sender_wallet=sender,
                receiver_wallet=receiver,
                amount_sum=a_sum,
                amount_usd=a_usd,
                user=user
            )
            return redirect('finance:dashboard')
    else:
        form = TransferForm()
        form.fields['sender'].queryset = Wallet.objects.filter(user=user)
        form.fields['receiver'].queryset = Wallet.objects.exclude(user=user)

    return render(request, 'finance/transfer_form.html', {'form': form})


# ================= SUPPORT VIEW =================
def support_view(request):
    user = request.user

    if request.method == 'POST':
        form = SupportForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.user = user
            msg.save()
            return redirect('finance:support')
    else:
        form = SupportForm()

    messages = SupportMessage.objects.filter(user=user).order_by('-created_at')
    return render(request, 'finance/support.html', {'form': form, 'messages': messages})


# ================= TEST TRANSLATION =================
def test_translation(request):
    msg = _("Salom, bu sizning moliyaviy ilovangiz!")
    return HttpResponse(msg)
