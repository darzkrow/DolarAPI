from celery import shared_task
from django.utils import timezone
from .utils import scrape_bcv_dolar
import logging

logger = logging.getLogger(__name__)

@shared_task
def scheduled_scraping():
    """
    Tarea programada para realizar scraping entre las 5 PM y 6 PM
    """
    now = timezone.now()
    current_hour = now.hour
    
    # Verificar si está en el rango de 5 PM a 6 PM (17-18 en formato 24h)
    if 17 <= current_hour < 18:
        try:
            logger.info("Ejecutando scraping programado del BCV")
            scrape_bcv_dolar()
            logger.info("Scraping completado exitosamente")
        except Exception as e:
            logger.error(f"Error en scraping programado: {str(e)}")
    else:
        logger.info(f"Scraping no programado para esta hora: {current_hour}")