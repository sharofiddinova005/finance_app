from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Income, Expense, Transaction, Wallet
from .serializers import IncomeSerializer, ExpenseSerializer, TransactionSerializer, WalletSerializer

# -------------------- Income --------------------
@api_view(['GET', 'POST'])
def api_incomes(request):
    user = request.user
    if request.method == 'GET':
        incomes = Income.objects.filter(user=user)
        serializer = IncomeSerializer(incomes, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = IncomeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# -------------------- Expense --------------------
@api_view(['GET', 'POST'])
def api_expenses(request):
    user = request.user
    if request.method == 'GET':
        expenses = Expense.objects.filter(user=user)
        serializer = ExpenseSerializer(expenses, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ExpenseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# -------------------- Transfer --------------------
@api_view(['GET', 'POST'])
def api_transfers(request):
    user = request.user
    if request.method == 'GET':
        transfers = Transaction.objects.filter(user=user)
        serializer = TransactionSerializer(transfers, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# -------------------- Wallets --------------------
@api_view(['GET', 'POST'])
def api_wallets(request):
    user = request.user
    if request.method == 'GET':
        wallets = Wallet.objects.filter(user=user)
        serializer = WalletSerializer(wallets, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = WalletSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
