# Generador de Contraseñas

## Datos del Grupo
- **Integrantes**: [Nombre del grupo/estudiante]
- **Curso**: [Nombre del curso]
- **Institución**: [Nombre de la institución]

## Objetivo del Programa

Este proyecto consiste en un generador de contraseñas desarrollado en Python que permite crear contraseñas personalizadas y seguras según las necesidades del usuario. El programa solicita al usuario la longitud deseada y los tipos de caracteres a incluir (mayúsculas, minúsculas, números y caracteres especiales), validando todos los parámetros antes de generar la contraseña final.

**Objetivos específicos:**
- Generar contraseñas seguras utilizando la biblioteca `secrets` de Python (más segura que `random`)
- Permitir personalización de la longitud (entre 8 y 32 caracteres)
- Ofrecer opciones para incluir diferentes tipos de caracteres (mayúsculas, minúsculas, números, especiales)
- Validar todas las entradas del usuario antes de proceder
- Proporcionar una interfaz de usuario clara y amigable con confirmación de parámetros

## Fecha
- **Fecha de creación**: [Fecha actual]
- **Última actualización**: Diciembre 2024

---

## Descripción del Proyecto

Este proyecto consiste en un generador de contraseñas desarrollado en Python que permite crear contraseñas personalizadas y seguras. El programa está estructurado en dos módulos principales:

### Archivos del Proyecto

1. **`password_generator.py`**: Módulo principal que contiene la lógica de interacción con el usuario y el flujo del programa.
2. **`password_utils.py`**: Biblioteca personalizada que contiene constantes, funciones de validación y generación de contraseñas.

### Funcionalidades Principales

#### 1. Solicitud y Validación de Longitud
- El programa solicita al usuario la longitud deseada para la contraseña
- Valida que la longitud esté entre 8 y 32 caracteres (definido en la constante `LENGTH_LIMITS`)
- Permite reintentos hasta que se ingrese una longitud válida

#### 2. Solicitud de Preferencias de Caracteres
El programa permite al usuario seleccionar qué tipos de caracteres incluir:
- **Mayúsculas** (A-Z): 26 caracteres
- **Minúsculas** (a-z): 26 caracteres
- **Números** (0-9): 10 caracteres
- **Caracteres especiales**: 32 caracteres (todos los signos de puntuación)

#### 3. Validación de Preferencias
- Verifica que al menos un tipo de carácter esté seleccionado
- Si ninguna opción está seleccionada, muestra un error y solicita nuevamente

#### 4. Resumen y Confirmación
- Muestra un resumen completo de los parámetros seleccionados
- Permite al usuario confirmar o modificar los parámetros antes de generar la contraseña
- El usuario puede reintentar la configuración hasta estar satisfecho

#### 5. Generación de Contraseña
- Construye una lista combinada de caracteres según las preferencias del usuario
- Utiliza la biblioteca `secrets` (más segura que `random`) para generar caracteres aleatorios
- Genera la contraseña con la longitud especificada

---

## Estructura del Código

### Módulo: `password_utils.py`

Este módulo contiene:

**Constantes:**
- `LENGTH_LIMITS`: Tupla inmutable con los límites de longitud (8, 32)
- `UPPERCASE_CHARS`: Lista de letras mayúsculas (26 caracteres)
- `LOWERCASE_CHARS`: Lista de letras minúsculas (26 caracteres)
- `DIGIT_CHARS`: Lista de números (10 caracteres)
- `SPECIAL_CHARS`: Lista de caracteres especiales (32 caracteres)

**Funciones de Validación:**
- `validate_length(length)`: Valida que la longitud esté dentro de los límites permitidos
- `validate_preferences(preferences)`: Valida que al menos un tipo de carácter esté seleccionado

**Funciones de Construcción:**
- `build_char_list(preferences)`: Construye una lista combinada de caracteres según las preferencias usando el método `extend()` para agregar elementos

**Funciones de Generación:**
- `generate_password(length, char_list)`: Genera una contraseña aleatoria usando `secrets.choice()` en un bucle `for`

### Módulo: `password_generator.py`

Este módulo contiene:

**Funciones de Entrada:**
- `request_length()`: Solicita y valida la longitud usando un bucle `while`
- `request_preferences()`: Solicita las preferencias de tipos de caracteres y retorna un diccionario
- `show_summary(length, preferences)`: Muestra un resumen formateado de los parámetros seleccionados

**Función Principal:**
- `main()`: Coordina todo el proceso:
  1. Ciclo principal `while` para permitir reintentos
  2. Solicitud de longitud y preferencias
  3. Validación de preferencias
  4. Mostrar resumen
  5. Confirmación del usuario
  6. Construcción de lista de caracteres
  7. Generación y visualización de la contraseña

---

## Estructuras Lógicas Implementadas

### Estructuras Condicionales (`if`)

1. **Validación de longitud** (`password_utils.py:43`):
   - Verifica que la longitud esté entre 8 y 32 caracteres
   - Retorna `True` o `False`

2. **Validación de preferencias** (`password_utils.py:58-61`):
   - Recorre el diccionario de preferencias
   - Verifica si al menos una preferencia está activa (`True`)

3. **Construcción de lista de caracteres** (`password_utils.py:82-95`):
   - Usa condiciones `if` para agregar cada tipo de carácter según las preferencias
   - Utiliza el método `extend()` para agregar múltiples elementos a la lista

4. **Confirmación de parámetros** (`password_generator.py:128-131`):
   - Determina si el usuario confirma los parámetros o desea modificarlos

5. **Validación de preferencias en main** (`password_generator.py:119-121`):
   - Verifica que al menos un tipo de carácter esté seleccionado antes de continuar

### Estructuras Repetitivas

1. **Ciclo `while` - Validación de longitud** (`password_generator.py:15-24`):
   - Permite reintentos hasta que se ingrese una longitud válida
   - Continúa mientras `valid_length == False`

2. **Ciclo `while` - Confirmación de parámetros** (`password_generator.py:110-131`):
   - Permite al usuario reintentar la configuración hasta que confirme
   - Continúa mientras `not confirmed`

3. **Ciclo `for` - Generación de contraseña** (`password_utils.py:117-121`):
   - Genera un carácter aleatorio por cada posición de la longitud deseada
   - Usa `range(length)` para iterar
   - Utiliza `secrets.choice()` para seleccionar caracteres aleatorios de forma segura

4. **Ciclo `for` - Recorrido de preferencias** (`password_utils.py:58-61` y `password_generator.py:88-93`):
   - Recorre el diccionario de preferencias para validar o mostrar estados

---

## Bibliotecas Utilizadas

- **`string`**: Para obtener listas predefinidas de caracteres (mayúsculas, minúsculas, números, puntuación)
- **`secrets`**: Para generar números aleatorios criptográficamente seguros (más seguro que `random`)

---

## Cómo Usar el Programa

1. Ejecutar el programa:
   ```bash
   python password_generator.py
   ```

2. Seguir las instrucciones en pantalla:
   - Ingresar la longitud deseada (entre 8 y 32 caracteres)
   - Responder `s` (sí) o `n` (no) para cada tipo de carácter
   - Revisar el resumen de parámetros
   - Confirmar con `s` para generar la contraseña o `n` para modificar los parámetros

3. La contraseña generada se mostrará en pantalla

---

## Ejemplo de Ejecución

```
=== BIENVENIDO AL GENERADOR DE CONTRASEÑAS ===
Ingrese la longitud de la contraseña (8-32): 16
¿Incluir mayúsculas? (s/n): s
¿Incluir minúsculas? (s/n): s
¿Incluir números? (s/n): s
¿Incluir caracteres especiales? (s/n): n

--- RESUMEN DE PARÁMETROS ---
Longitud: 16
Tipos de caracteres:
  - Mayúsculas: Sí
  - Minúsculas: Sí
  - Números: Sí
  - Caracteres especiales: No
-------------------------------
¿Los parámetros son correctos? (s/n): s

=== CONTRASEÑA GENERADA ===
Kp9mX2vL8nQ4rT7w
```

---

## Conclusiones

1. **Aplicación práctica de estructuras básicas**: Este proyecto demuestra la implementación práctica de estructuras condicionales (`if`) y estructuras repetitivas (`while`, `for`) aprendidas en programación básica.

2. **Validación y control de flujo**: Se implementan validaciones exhaustivas mediante estructuras condicionales y bucles repetitivos que permiten reintentos al usuario, garantizando que solo se generen contraseñas con parámetros válidos y confirmados.

3. **Organización modular del código**: El proyecto está estructurado en módulos separados (`password_generator.py` y `password_utils.py`), demostrando buenas prácticas de programación y separación de responsabilidades.

4. **Seguridad en la generación**: Se utiliza la biblioteca `secrets` en lugar de `random`, lo cual es más seguro para aplicaciones que requieren aleatoriedad criptográfica.

5. **Interfaz de usuario amigable**: El programa proporciona retroalimentación clara, permite confirmación de parámetros y maneja errores de manera elegante, mejorando la experiencia del usuario.