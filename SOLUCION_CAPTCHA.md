# 🎯 Solución de CAPTCHA sin IA

## Cómo funciona

Este scraper resuelve el CAPTCHA **sin usar inteligencia artificial**, únicamente con **lógica y parsing de texto**.

## Estrategia implementada

### 1. Detección de la pregunta

- El CAPTCHA no es una imagen, sino un **texto en el elemento** `<span id="lblPregunta">`
- Las preguntas son predecibles y limitadas

### 2. Búsqueda de pregunta matemática

- Todas las fórmulas matemáticas comienzan con: **"¿ Cuanto"**
- Existe un botón `<input id="ImageButton1">` para cambiar la pregunta
- El scraper hace clic repetidamente hasta encontrar una pregunta que comience con "¿ Cuanto"

### 3. Parsing de la pregunta matemática

Ejemplo de pregunta: `"¿ Cuanto es 5 + 3 ?"`

La pregunta se parsea así:

```python
texto = "¿ Cuanto es 5 + 3 ?"
# Se extrae con regex: \d+ [operador] \d+
# Resultado: num1=5, operador='+', num2=3
```

### 4. Identificación del operador

Los operadores están en el mismo string:

| Carácter  | Operación      |
| --------- | -------------- |
| `+`       | Suma           |
| `-`       | Resta          |
| `*` o `×` | Multiplicación |
| `/` o `÷` | División       |

### 5. Cálculo de la respuesta

```python
if operador == '+':
    respuesta = 5 + 3  # = 8
elif operador == '-':
    respuesta = 10 - 4  # = 6
elif operador == '*':
    respuesta = 6 * 7  # = 42
elif operador == '/':
    respuesta = 20 / 4  # = 5
```

### 6. Ingreso de la respuesta

- La respuesta calculada se ingresa en `<input id="txtRespuestaPregunta">`
- Se hace clic en `<input id="btnConsultar">` para enviar

## Flujo completo

```
┌─────────────────────────────────┐
│ 1. Leer lblPregunta             │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│ 2. ¿Empieza con "¿ Cuanto"?     │
└────────┬────────────────────────┘
         │
    NO   │   SÍ
    ◄────┼────►
    │              │
    ▼              ▼
┌────────────┐  ┌──────────────────┐
│ Hacer clic │  │ Extraer números  │
│ ImageButton│  │ y operador       │
│ (cambiar)  │  └────────┬─────────┘
└────────────┘           │
    │                    ▼
    │              ┌──────────────────┐
    │              │ Calcular         │
    │              │ resultado        │
    │              └────────┬─────────┘
    │                       │
    │                       ▼
    │              ┌──────────────────┐
    │              │ Ingresar en      │
    └──────────────┤ txtRespuesta     │
                   └────────┬─────────┘
                            │
                            ▼
                   ┌──────────────────┐
                   │ Clic btnConsultar│
                   └──────────────────┘
```

## Ventajas de esta solución

✅ **Sin dependencias de IA**: No requiere API keys ni servicios externos
✅ **100% gratis**: No hay costos asociados
✅ **Rápido**: Parsing de texto es instantáneo
✅ **Confiable**: Las operaciones matemáticas siempre dan el mismo resultado
✅ **Simple**: Lógica fácil de entender y mantener

## Tipos de preguntas soportadas

### Operaciones matemáticas básicas

- ✅ "¿ Cuanto es 5 + 3 ?" → `8`
- ✅ "¿Cuanto es 10 - 4?" → `6`
- ✅ "¿ Cuanto es 6 \* 7 ?" → `42`
- ✅ "¿Cuanto es 20 / 4?" → `5`
- ✅ "¿ Cuanto es 3 × 8 ?" → `24`
- ✅ "¿Cuanto es 15 ÷ 3?" → `5`

### Preguntas sobre el documento

- ✅ "¿Escriba los 2 últimos dígitos del documento?" → Extrae de `NUMERO_CEDULA`
- ✅ "¿Escriba los 3 últimos dígitos?" → Extrae de `NUMERO_CEDULA`

## Ejemplo de ejecución

```
Intentando resolver CAPTCHA...

Intento 1: Pregunta -> '¿Escriba su ciudad?'
✗ No es pregunta matemática, cambiando...

Intento 2: Pregunta -> '¿ Cuanto es 7 + 5 ?'
✓ Pregunta matemática detectada
✓ Respuesta calculada: 12
✓ Respuesta ingresada en el formulario
```

## Código clave

### Detección

```python
def es_pregunta_matematica(texto):
    return texto.lower().startswith("¿ cuanto") or \
           any(op in texto for op in ['+', '-', '*', '/', '×', '÷'])
```

### Extracción

```python
patron = r'(\d+)\s*([+\-*/×÷])\s*(\d+)'
match = re.search(patron, texto)
num1, operador, num2 = match.groups()
```

### Cálculo

```python
operaciones = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: int(a / b)
}
respuesta = operaciones[operador](num1, num2)
```

## Limitaciones

⚠️ Solo funciona si la página tiene preguntas matemáticas en el pool
⚠️ Si agregan CAPTCHAs de imagen real, requerirá otra solución
⚠️ Máximo 15 intentos por defecto (configurable)

## Configuración

Puedes ajustar el número máximo de intentos en `scraper.py`:

```python
respuesta = self.captcha_solver.resolver_con_driver(
    self.driver,
    self.wait,
    self.config.NUMERO_CEDULA,
    max_intentos=15  # ← Cambia este valor
)
```
