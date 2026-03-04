
from datetime import datetime
from celery import shared_task
import requests
from get_data.models import Currency

@shared_task
def get_cbr_data():
    print("Запуск задачи")
    try:
        response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
        response = response.json()

        Currency.objects.create(
                    currency_name=response["Valute"]["USD"]["Name"],
                    currency_rate=response["Valute"]["USD"]["Value"],
                    period=datetime.now().date()
    )

            
    except Exception as e:
        print(e)
        return f"Ошибка: {str(e)}"
        
    return f"Добавлено в БД"