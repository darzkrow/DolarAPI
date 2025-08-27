from django.db import models

class DolarData(models.Model):
    """
    Modelo para almacenar los datos del dólar obtenidos del BCV
    """
    value = models.DecimalField(max_digits=20, decimal_places=10, verbose_name="Valor del dólar")
    date_scraped = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de extracción")
    
    class Meta:
        verbose_name = "Dato del Dólar"
        verbose_name_plural = "Datos del Dólar"
        ordering = ['-date_scraped']
    
    def __str__(self):
        return f"Dólar: {self.value} - {self.date_scraped}"