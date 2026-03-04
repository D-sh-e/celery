from django.db import models

class Currency(models.Model):
    period = models.DateTimeField(auto_now=True, max_length=20, verbose_name="Дата получения информации")
    currency_name = models.CharField(max_length=10, default=False, verbose_name="Валюта")
    currency_rate = models.DecimalField(max_digits=10, decimal_places=4, verbose_name="Курс")

    
    def __str__(self):
        return str(self.period)

    class Meta:
        db_table = 'currency'
        verbose_name = 'Валюты'
        verbose_name_plural = 'Валюты'
