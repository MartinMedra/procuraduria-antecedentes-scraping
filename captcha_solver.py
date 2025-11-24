"""
Módulo para resolver CAPTCHAs matemáticos de la Procuraduría
Sin usar IA - Solo lógica y parsing del texto
"""
import re
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CaptchaSolver:
    """Resuelve CAPTCHAs matemáticos mediante parsing del texto"""
    
    @staticmethod
    def extraer_numeros_y_operador(texto):
        """
        Extrae números y operador de una pregunta matemática
        
        Args:
            texto: Texto del CAPTCHA (ej: "¿ Cuanto es 5 + 3 ?")
            
        Returns:
            tuple: (numero1, operador, numero2) o None si no se puede parsear
        """
        # Limpiar el texto
        texto = texto.strip()
        
        # Buscar patrón: número operador número
        # Patrón más flexible para capturar diferentes formatos
        # Incluye X y x como multiplicación (usado en la Procuraduría)
        patron = r'(\d+)\s*([+\-*/×÷XxXx])\s*(\d+)'
        match = re.search(patron, texto)
        
        if match:
            num1 = int(match.group(1))
            operador = match.group(2)
            num2 = int(match.group(3))
            
            # Normalizar operadores
            if operador in ['×', 'X', 'x']:
                operador = '*'
            elif operador == '÷':
                operador = '/'
            
            return num1, operador, num2
        
        return None
    
    @staticmethod
    def calcular(num1, operador, num2):
        """
        Realiza el cálculo matemático
        
        Args:
            num1: Primer número
            operador: Operador (+, -, *, /)
            num2: Segundo número
            
        Returns:
            int/float: Resultado del cálculo
        """
        if operador == '+':
            return num1 + num2
        elif operador == '-':
            return num1 - num2
        elif operador == '*':
            return num1 * num2
        elif operador == '/':
            # Verificar división por cero
            if num2 == 0:
                raise ValueError("División por cero")
            return int(num1 / num2)  # Retornar entero
        else:
            raise ValueError(f"Operador no soportado: {operador}")
    
    @staticmethod
    def resolver_pregunta(texto):
        """
        Resuelve una pregunta matemática completa
        
        Args:
            texto: Texto completo del CAPTCHA
            
        Returns:
            str: Respuesta como string
        """
        # Extraer componentes
        resultado = CaptchaSolver.extraer_numeros_y_operador(texto)
        
        if resultado is None:
            # Si no es matemática, intentar detectar otros tipos
            # Por ejemplo: "últimos 2 dígitos"
            if "último" in texto.lower() or "ultimo" in texto.lower():
                if "dígito" in texto.lower() or "digito" in texto.lower():
                    # Retornar None para que se maneje de otra forma
                    return None
            raise ValueError(f"No se pudo parsear la pregunta: {texto}")
        
        num1, operador, num2 = resultado
        
        # Calcular resultado
        respuesta = CaptchaSolver.calcular(num1, operador, num2)
        
        return str(int(respuesta))
    
    @staticmethod
    def es_pregunta_matematica(texto):
        """
        Verifica si la pregunta es de tipo matemático
        
        Args:
            texto: Texto del CAPTCHA
            
        Returns:
            bool: True si empieza con "¿ Cuanto" o contiene una operación matemática válida
        """
        texto_lower = texto.lower().strip()
        
        # Verificar si empieza con "¿ cuanto" (con o sin espacio)
        if texto_lower.startswith("¿ cuanto") or texto_lower.startswith("¿cuanto"):
            return True
        
        # Verificar si contiene una operación matemática válida (número operador número)
        # Esto evita falsos positivos con palabras que contengan x, X, etc.
        patron_operacion = r'\d+\s*[+\-*/×÷Xx]\s*\d+'
        import re
        if re.search(patron_operacion, texto):
            return True
        
        return False
    
    def resolver_con_driver(self, driver, wait, numero_cedula, max_intentos=10):
        """
        Resuelve el CAPTCHA usando el driver de Selenium
        Cambia la pregunta hasta encontrar una matemática
        
        Args:
            driver: WebDriver de Selenium
            wait: WebDriverWait
            numero_cedula: Número de cédula para resolver preguntas de tipo "últimos dígitos"
            max_intentos: Máximo número de intentos para cambiar pregunta
            
        Returns:
            str: Respuesta del CAPTCHA
        """
        intentos = 0
        
        while intentos < max_intentos:
            try:
                # Esperar a que el elemento de la pregunta esté presente
                pregunta_element = wait.until(
                    EC.presence_of_element_located((By.ID, "lblPregunta"))
                )
                
                # Obtener el texto de la pregunta
                texto_pregunta = pregunta_element.text.strip()
                print(f"\nIntento {intentos + 1}: Pregunta -> '{texto_pregunta}'")
                
                # Verificar si es una pregunta matemática
                if self.es_pregunta_matematica(texto_pregunta):
                    print("✓ Pregunta matemática detectada")
                    
                    # Resolver la pregunta
                    respuesta = self.resolver_pregunta(texto_pregunta)
                    
                    if respuesta is None:
                        # Es pregunta de "últimos dígitos"
                        print("- Detectada pregunta de últimos dígitos")
                        
                        # Buscar cuántos dígitos pide
                        match = re.search(r'(\d+)\s*último', texto_pregunta.lower())
                        if match:
                            n_digitos = int(match.group(1))
                            respuesta = numero_cedula[-n_digitos:]
                            print(f"✓ Respuesta: últimos {n_digitos} dígitos = {respuesta}")
                        else:
                            # Por defecto, últimos 2 dígitos
                            respuesta = numero_cedula[-2:]
                            print(f"✓ Respuesta: últimos 2 dígitos (por defecto) = {respuesta}")
                    else:
                        print(f"✓ Respuesta calculada: {respuesta}")
                    
                    return respuesta
                
                else:
                    # No es matemática, hacer clic para cambiar pregunta
                    print("✗ No es pregunta matemática, cambiando...")
                    
                    boton_cambiar = driver.find_element(By.ID, "ImageButton1")
                    boton_cambiar.click()
                    
                    # Esperar a que cambie la pregunta
                    time.sleep(1)
                    intentos += 1
                    
            except Exception as e:
                print(f"Error en intento {intentos + 1}: {e}")
                intentos += 1
                time.sleep(1)
        
        raise Exception(f"No se encontró pregunta matemática después de {max_intentos} intentos")


# Funciones helper para testing
if __name__ == "__main__":
    solver = CaptchaSolver()
    
    # Pruebas
    pruebas = [
        "¿ Cuanto es 5 + 3 ?",
        "¿Cuanto es 10 - 4?",
        "¿ Cuanto es 6 * 7 ?",
        "¿Cuanto es 20 / 4?",
        "¿ Cuanto es 3 × 8 ?",
        "¿Cuanto es 15 ÷ 3?",
    ]
    
    print("=== PRUEBAS DEL SOLVER ===\n")
    
    for pregunta in pruebas:
        try:
            respuesta = solver.resolver_pregunta(pregunta)
            print(f"✓ '{pregunta}' = {respuesta}")
        except Exception as e:
            print(f"✗ '{pregunta}' -> Error: {e}")
