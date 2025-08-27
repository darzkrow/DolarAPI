import requests
from bs4 import BeautifulSoup
from .models import DolarData
import logging
import urllib3

# Desactivar advertencias de SSL (NO RECOMENDADO EN PRODUCCIÓN)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

logger = logging.getLogger(__name__)

def scrape_bcv_dolar():
    """
    Función para realizar scraping de la página del BCV y extraer el valor del dólar
    """
    url = 'https://www.bcv.org.ve/'
    
    try:
        # Realizar petición HTTP sin verificar certificado SSL (por requisito)
        response = requests.get(url, verify=False, timeout=10)
        response.raise_for_status()  # Lanza excepción para códigos de error HTTP
        
        # Parsear el contenido HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Buscar el div con id "dolar" según la estructura proporcionada
        dolar_div = soup.find('div', id='dolar')
        
        if dolar_div:
            # Buscar el strong tag que contiene el valor
            strong_tag = dolar_div.find('strong')
            
            if strong_tag:
                # Extraer y limpiar el valor
                value_text = strong_tag.get_text().strip()
                # Convertir a decimal (reemplazar coma por punto para decimal)
                value = float(value_text.replace(',', '.'))
                
                # Guardar en la base de datos
                dolar_data = DolarData(value=value)
                dolar_data.save()
                
                logger.info(f"Valor del dólar guardado: {value}")
                return value
            else:
                logger.error("No se encontró la etiqueta strong con el valor del dólar")
        else:
            logger.error("No se encontró el div con id 'dolar'")
            
    except requests.RequestException as e:
        logger.error(f"Error de conexión: {str(e)}")
    except Exception as e:
        logger.error(f"Error inesperado: {str(e)}")
    
    return None