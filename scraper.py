"""
Scraper para consulta de antecedentes en la Procuraduría General de la Nación
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config import Config
from captcha_solver import CaptchaSolver


class ProcuraduriaScraperError(Exception):
    """Excepción personalizada para errores del scraper"""
    pass


class ProcuraduriaScaper:
    """Scraper para consultas de antecedentes en la Procuraduría"""
    
    def __init__(self):
        """Inicializa el scraper con la configuración"""
        self.config = Config
        self.driver = None
        self.wait = None
        self.captcha_solver = CaptchaSolver()
    
    def _iniciar_navegador(self):
        """Configura e inicia el navegador Chrome"""
        print("Iniciando navegador...")
        
        options = webdriver.ChromeOptions()
        
        if self.config.HEADLESS:
            options.add_argument('--headless')
        
        # Opciones adicionales para evitar detección
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_argument('--start-maximized')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        try:
            self.driver = webdriver.Chrome(options=options)
            self.wait = WebDriverWait(self.driver, self.config.TIMEOUT)
            print("✓ Navegador iniciado correctamente")
        except Exception as e:
            raise ProcuraduriaScraperError(f"Error al iniciar navegador: {e}")
    
    def _navegar_a_pagina(self):
        """Navega a la página de consulta de antecedentes"""
        print(f"\nNavegando a: {self.config.PROCURADURIA_URL}")
        
        try:
            self.driver.get(self.config.PROCURADURIA_URL)
            print("✓ Página cargada")
            
            # Esperar a que la página cargue completamente
            time.sleep(2)
            
            # Cambiar al iframe del formulario
            print("Cambiando al iframe del formulario...")
            iframe = self.wait.until(
                EC.presence_of_element_located((By.TAG_NAME, "iframe"))
            )
            self.driver.switch_to.frame(iframe)
            print("✓ Dentro del iframe")
            
            # Guardar screenshot para debug
            self.driver.save_screenshot('pagina_inicial.png')
            print("✓ Screenshot guardado: pagina_inicial.png")
            
        except Exception as e:
            raise ProcuraduriaScraperError(f"Error al navegar a la página: {e}")
    
    def _llenar_formulario(self):
        """Llena el formulario con los datos de consulta"""
        print("\nLlenando formulario...")
        
        try:
            # Seleccionar tipo de documento
            print(f"- Seleccionando tipo de documento: {self.config.TIPO_DOCUMENTO}")
            
            tipo_doc_select = Select(self.wait.until(
                EC.presence_of_element_located((By.ID, "ddlTipoID"))
            ))
            
            # Mapear tipo de documento a valor del select
            tipo_map = {
                'CC': '1',    # Cédula de Ciudadanía
                'CE': '5',    # Cédula de Extranjería
                'NIT': '2',   # NIT
                'PEP': '0'    # PEP
            }
            
            valor_tipo = tipo_map.get(self.config.TIPO_DOCUMENTO, '1')
            tipo_doc_select.select_by_value(valor_tipo)
            print(f"✓ Tipo seleccionado: {self.config.TIPO_DOCUMENTO}")
            
            # Ingresar número de documento
            print(f"- Ingresando número de documento...")
            
            cedula_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "txtNumID"))
            )
            cedula_input.clear()
            cedula_input.send_keys(self.config.NUMERO_CEDULA)
            print(f"✓ Documento ingresado: {'*' * (len(self.config.NUMERO_CEDULA) - 2)}{self.config.NUMERO_CEDULA[-2:]}")
            
            # Screenshot después de llenar
            self.driver.save_screenshot('formulario_llenado.png')
            print("✓ Formulario llenado")
            
        except TimeoutException:
            raise ProcuraduriaScraperError("Timeout esperando elementos del formulario")
        except Exception as e:
            raise ProcuraduriaScraperError(f"Error llenando formulario: {e}")
    
    def _resolver_captcha(self):
        """
        Resuelve el CAPTCHA automáticamente usando el solver
        Cambia la pregunta hasta encontrar una matemática
        """
        print("\n" + "="*50)
        print("RESOLVIENDO CAPTCHA AUTOMÁTICAMENTE")
        print("="*50)
        
        try:
            # Usar el solver para resolver el CAPTCHA
            respuesta = self.captcha_solver.resolver_con_driver(
                self.driver,
                self.wait,
                self.config.NUMERO_CEDULA,
                max_intentos=15
            )
            
            print(f"\n✓ CAPTCHA resuelto: {respuesta}")
            
            # Ingresar la respuesta en el campo de texto
            campo_respuesta = self.wait.until(
                EC.presence_of_element_located((By.ID, "txtRespuestaPregunta"))
            )
            campo_respuesta.clear()
            campo_respuesta.send_keys(respuesta)
            
            # Screenshot después de resolver
            self.driver.save_screenshot('captcha_resuelto.png')
            print("✓ Respuesta ingresada en el formulario")
            
        except Exception as e:
            raise ProcuraduriaScraperError(f"Error procesando CAPTCHA: {e}")
    
    def _hacer_consulta(self):
        """Hace clic en el botón de consultar"""
        print("\nRealizando consulta...")
        
        try:
            # Buscar y hacer clic en el botón de consultar
            boton_consultar = self.wait.until(
                EC.element_to_be_clickable((By.ID, "btnConsultar"))
            )
            boton_consultar.click()
            
            print("✓ Consulta enviada")
            
            # Esperar resultados
            time.sleep(5)
            
            # Screenshot de resultados
            self.driver.save_screenshot('resultados.png')
            print("✓ Screenshot de resultados guardado")
            
        except Exception as e:
            raise ProcuraduriaScraperError(f"Error al hacer consulta: {e}")
    
    def _extraer_resultados(self):
        """Extrae los resultados de la consulta"""
        print("\nExtrayendo resultados...")
        
        try:
            # Aquí extraeríamos los datos del resultado
            # El formato dependerá de cómo se muestren los resultados
            
            resultados = {
                'estado': 'pendiente',
                'mensaje': 'Extracción de resultados por implementar',
                'html': self.driver.page_source
            }
            
            return resultados
            
        except Exception as e:
            raise ProcuraduriaScraperError(f"Error extrayendo resultados: {e}")
    
    def consultar(self):
        """
        Método principal que ejecuta todo el proceso de consulta
        """
        try:
            # Validar configuración
            self.config.validar_config()
            self.config.mostrar_config()
            
            # 1. Iniciar navegador
            self._iniciar_navegador()
            
            # 2. Navegar a la página
            self._navegar_a_pagina()
            
            # 3. Llenar formulario
            self._llenar_formulario()
            
            # 4. Resolver CAPTCHA
            self._resolver_captcha()
            
            # 5. Hacer consulta
            self._hacer_consulta()
            
            # 6. Extraer resultados
            resultados = self._extraer_resultados()
            
            print("\n" + "="*50)
            print("✓ Consulta completada exitosamente")
            print("="*50)
            
            return resultados
            
        except ProcuraduriaScraperError as e:
            print(f"\n✗ Error: {e}")
            if self.driver:
                self.driver.save_screenshot('error.png')
                print("Screenshot de error guardado: error.png")
            raise
            
        except Exception as e:
            print(f"\n✗ Error inesperado: {e}")
            raise
            
        finally:
            self._cerrar()
    
    def _cerrar(self):
        """Cierra el navegador"""
        if self.driver:
            print("\nCerrando navegador...")
            time.sleep(2)  # Pausa para ver el resultado
            self.driver.quit()
            print("✓ Navegador cerrado")


def main():
    """Función principal"""
    scraper = ProcuraduriaScaper()
    
    try:
        resultados = scraper.consultar()
        print("\nResultados:")
        print(resultados)
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Proceso interrumpido por el usuario")
    except Exception as e:
        print(f"\n✗ Error fatal: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
