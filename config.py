"""
Configuración del proyecto usando variables de entorno
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

class Config:
    """Clase para manejar la configuración del proyecto"""
    
    # URL de la Procuraduría
    PROCURADURIA_URL = os.getenv(
        'PROCURADURIA_URL', 
        'https://www.procuraduria.gov.co/portal/antecedentes.page'
    )
    
    # Datos para consulta
    NUMERO_CEDULA = os.getenv('NUMERO_CEDULA', '')
    TIPO_DOCUMENTO = os.getenv('TIPO_DOCUMENTO', 'CC')
    
    # Configuración del navegador
    HEADLESS = os.getenv('HEADLESS', 'False').lower() == 'true'
    TIMEOUT = int(os.getenv('TIMEOUT', '30'))
    
    # Configuración de reintentos
    MAX_REINTENTOS = int(os.getenv('MAX_REINTENTOS', '3'))
    TIEMPO_ESPERA = int(os.getenv('TIEMPO_ESPERA', '5'))
    
    @classmethod
    def validar_config(cls):
        """Valida que las configuraciones necesarias estén presentes"""
        errores = []
        
        if not cls.NUMERO_CEDULA:
            errores.append("NUMERO_CEDULA no está configurado")
        
        if errores:
            raise ValueError(f"Errores de configuración: {', '.join(errores)}")
        
        return True
    
    @classmethod
    def mostrar_config(cls):
        """Muestra la configuración actual (sin datos sensibles)"""
        print("=== Configuración actual ===")
        print(f"URL: {cls.PROCURADURIA_URL}")
        print(f"Tipo documento: {cls.TIPO_DOCUMENTO}")
        print(f"Cédula: {'*' * len(cls.NUMERO_CEDULA)}")
        print(f"Modo headless: {cls.HEADLESS}")
        print(f"Timeout: {cls.TIMEOUT}s")
        print(f"Max reintentos: {cls.MAX_REINTENTOS}")
        print("=" * 30)


if __name__ == "__main__":
    # Prueba de configuración
    try:
        Config.mostrar_config()
        Config.validar_config()
        print("✓ Configuración válida")
    except ValueError as e:
        print(f"✗ Error: {e}")
