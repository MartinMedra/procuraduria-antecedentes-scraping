# Scraper de Consulta de Antecedentes - Procuraduría

Proyecto para automatizar la consulta de antecedentes en la página de la Procuraduría General de la Nación con **resolución automática de CAPTCHA matemático**.

## 🚀 Características

- ✅ Automatización completa del formulario de consulta
- ✅ **Resolución automática de CAPTCHA** usando lógica matemática
- ✅ Detección automática de preguntas matemáticas
- ✅ Cambio automático de pregunta hasta encontrar una matemática
- ✅ Soporte para operaciones: suma, resta, multiplicación, división
- ✅ Soporte para preguntas de "últimos N dígitos del documento"
- ✅ Screenshots automáticos en cada paso para debugging
- ✅ Sin necesidad de IA o servicios externos

## 📋 Requisitos

- Python 3.7+
- Chrome o Chromium instalado
- ChromeDriver (se descarga automáticamente con Selenium)

## 🔧 Instalación

1. **Clonar o descargar el proyecto**

2. **Crear el entorno virtual**:

```bash
python -m venv .venv
```

3. **Activar el entorno virtual**:

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

Windows (CMD):

```cmd
.venv\Scripts\activate.bat
```

Linux/Mac:

```bash
source .venv/bin/activate
```

4. **Instalar las dependencias**:

```bash
pip install -r requirements.txt
```

5. **Configurar las variables de entorno**:

```bash
cp .env.example .env
```

6. **Editar el archivo `.env` con tus datos**:

```env
PROCURADURIA_URL=https://www.procuraduria.gov.co/Pages/Consulta-de-Antecedentes.aspx
NUMERO_CEDULA=1234567890
TIPO_DOCUMENTO=CC
HEADLESS=False
TIMEOUT=30
```

## 🎯 Uso

### Ejecutar el scraper completo

```bash
python scraper.py
```

### Probar el solver de CAPTCHA

```bash
python test_solver.py
```

Este comando ejecutará pruebas unitarias del solver para verificar que:

- Detecta correctamente preguntas matemáticas
- Extrae números y operadores correctamente
- Calcula las respuestas correctamente

## 🧠 Cómo funciona el CAPTCHA Solver

El sistema resuelve automáticamente los CAPTCHAs sin usar IA:

1. **Detección de tipo de pregunta**:

   - Lee el texto del elemento `<span id="lblPregunta">`
   - Verifica si empieza con "¿ Cuanto" o contiene operadores matemáticos

2. **Cambio automático de pregunta**:

   - Si no es una pregunta matemática, hace clic en el botón `ImageButton1`
   - Repite hasta encontrar una pregunta matemática (máx 15 intentos)

3. **Parsing de la pregunta**:

   - Extrae los números y el operador usando expresiones regulares
   - Soporta operadores: `+`, `-`, `*`, `/`, `×`, `÷`
   - Ejemplo: "¿ Cuanto es 5 + 3 ?" → `5`, `+`, `3`

4. **Cálculo de la respuesta**:

   - Ejecuta la operación matemática
   - Para división, retorna el resultado como entero

5. **Ingreso de la respuesta**:
   - Escribe la respuesta en el campo `txtRespuestaPregunta`

### Preguntas soportadas

✅ **Matemáticas**:

- "¿ Cuanto es 5 + 3 ?" → `8`
- "¿Cuanto es 10 - 4?" → `6`
- "¿ Cuanto es 6 \* 7 ?" → `42`
- "¿Cuanto es 20 / 4?" → `5`

✅ **Últimos dígitos** (cuando incluye el número de cédula en contexto):

- "¿Escriba los 2 últimos dígitos del documento?" → Extrae de `NUMERO_CEDULA`

## 📂 Estructura del proyecto

```
proc-scrap/
├── .venv/                  # Entorno virtual (ignorado en git)
├── .env                    # Variables de entorno (ignorado en git)
├── .env.example            # Plantilla de variables de entorno
├── config.py               # Configuración del proyecto
├── scraper.py              # Scraper principal
├── captcha_solver.py       # Módulo de resolución de CAPTCHA
├── test_solver.py          # Pruebas del solver
├── inspeccionar.py         # Utilidad para inspeccionar el formulario
├── requirements.txt        # Dependencias del proyecto
├── README.md               # Este archivo
└── *.png                   # Screenshots generados (ignorados en git)
```

## 🐛 Debugging

El scraper genera screenshots en cada paso:

- `pagina_inicial.png`: Página cargada
- `formulario_llenado.png`: Después de llenar tipo y número de documento
- `captcha_resuelto.png`: Después de resolver el CAPTCHA
- `resultados.png`: Resultados de la consulta
- `error.png`: Si ocurre algún error

## ⚙️ Configuración avanzada

### Variables de entorno

| Variable           | Descripción                        | Valores          | Por defecto                                                         |
| ------------------ | ---------------------------------- | ---------------- | ------------------------------------------------------------------- |
| `PROCURADURIA_URL` | URL de la página de consulta       | URL válida       | https://www.procuraduria.gov.co/Pages/Consulta-de-Antecedentes.aspx |
| `NUMERO_CEDULA`    | Número de cédula a consultar       | Numérico         | (requerido)                                                         |
| `TIPO_DOCUMENTO`   | Tipo de documento                  | CC, CE, NIT, PEP | CC                                                                  |
| `HEADLESS`         | Ejecutar navegador sin interfaz    | True, False      | False                                                               |
| `TIMEOUT`          | Tiempo máximo de espera (segundos) | Numérico         | 30                                                                  |

### Modo headless

Para ejecutar sin mostrar el navegador:

```env
HEADLESS=True
```

## 🔍 Troubleshooting

### El scraper no encuentra el formulario

- Verifica que la URL sea correcta
- Ejecuta `inspeccionar.py` para ver la estructura actual de la página

### No encuentra preguntas matemáticas

- Aumenta el `max_intentos` en `captcha_solver.py` (por defecto: 15)
- Verifica que el elemento `lblPregunta` exista en la página

### Error de ChromeDriver

- Asegúrate de tener Chrome instalado
- Selenium descarga automáticamente el driver compatible
- Si hay problemas, descarga manualmente de: https://chromedriver.chromium.org/

## 📝 Notas

- El scraper está diseñado específicamente para la página de la Procuraduría de Colombia
- Si la página cambia su estructura, puede requerir actualización
- No uses este scraper para actividades ilegales o no autorizadas
- Respeta los términos de servicio de la Procuraduría

## 🤝 Contribuciones

Si encuentras bugs o mejoras, siéntete libre de reportarlos o contribuir.

## 📄 Licencia

Este proyecto es de código abierto para fines educativos.
