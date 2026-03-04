from django.shortcuts import render
from django.http import HttpResponse
from get_data.models import Currency


def currency_rates(request):
    rates = Currency.objects.all().order_by('period')
    
    html = '<table border="1">'
    html += '<tr><th>Дата получения информации</th><th>Валюта</th><th>Курс</th></tr>'
    
    for rate in rates:
        html += f'<tr><td>{rate.period}</td><td>{rate.currency_name}</td><td>{rate.currency_rate}</td></tr>'
    
    html += '</table>'
    
    return HttpResponse(html)
