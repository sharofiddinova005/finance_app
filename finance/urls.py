from django.urls import path
from . import views

app_name = "finance"

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('income/add/', views.add_income_view, name='add_income'),
    path('expense/add/', views.add_expense_view, name='add_expense'),
    path('transfer/', views.transfer_view, name='transfer'),
    path('support/', views.support_view, name='support'),
]
