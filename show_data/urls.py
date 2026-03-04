from django.urls import path
from django.http import HttpResponse
from show_data import views
app_name = 'show_data'
urlpatterns = [

    path('', views.currency_rates, name='currency_rates'),

    ]