from django.core.management.base import BaseCommand
from scrapper.utils import scrape_bcv_dolar
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Comando para ejecutar scraping manual del BCV'

    def handle(self, *args, **options):
        self.stdout.write("Iniciando scraping manual del BCV...")
        value = scrape_bcv_dolar()
        
        if value:
            self.stdout.write(
                self.style.SUCCESS(f"Scraping completado. Valor del dólar: {value}")
            )
        else:
            self.stdout.write(
                self.style.ERROR("Error al realizar el scraping")
            )