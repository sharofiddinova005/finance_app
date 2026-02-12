import requests
from django.conf import settings

EXCHANGE_RATE = 12000  # 1$ = 12,000 so'm

def sum_to_usd(amount_sum):
    return round(amount_sum / EXCHANGE_RATE, 2)

def usd_to_sum(amount_usd):
    return round(amount_usd * EXCHANGE_RATE)



def update_exchange_rate():
    """API orqali USD -> SUM kursini yangilash"""
    try:
        api_key = settings.EXCHANGE_API_KEY
        url = f"https://openexchangerates.org/api/latest.json?app_id={api_key}&symbols=UZS,USD"
        response = requests.get(url).json()
        global EXCHANGE_RATE
        EXCHANGE_RATE = response['rates']['UZS']
    except Exception:
        pass

def sum_to_usd(amount_sum):
    return round(amount_sum / EXCHANGE_RATE, 2)

def usd_to_sum(amount_usd):
    return round(amount_usd * EXCHANGE_RATE)
