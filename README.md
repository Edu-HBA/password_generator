# Generador de Contraseñas

## Descripción del Proyecto

Este proyecto consiste en un generador de contraseñas desarrollado en Python que permite crear contraseñas personalizadas según sus necesidades. El programa solicita al usuario la longitud deseada y los tipos de caracteres a incluir (mayúsculas, minúsculas y números).

## Estructuras Lógicas Implementadas

### Estructuras Condicionales
- **Validación de longitud**: Se utiliza una estructura condicional `if` para verificar que la longitud de la contraseña esté entre 8 y 32 caracteres.
- **Confirmación de parámetros**: Se utiliza una estructura condicional para determinar si el usuario confirma los parámetros ingresados o desea modificarlos.
- **Construcción de caracteres**: Se emplean condiciones `if` para agregar los diferentes tipos de caracteres a la cadena base según las preferencias del usuario.

### Estructuras Repetitivas
- **Ciclo while**: Se implementa un bucle `while` que permite al usuario reintentar la configuración de parámetros hasta que confirme que son correctos.
- **Ciclo for**: Se utiliza un bucle `for` con `range()` para generar la contraseña carácter por carácter hasta alcanzar la longitud deseada.

## Conclusiones

1. **Aplicación práctica de estructuras básicas**: En este proyecto mostramos la implementación de estructuras condicionales y repetitivas aprendidas.

2. **Validación y control de flujo**: Usamos validaciones mediante estructuras condicionales y el uso de bucles repetitivos para permitir reintentos al usuario para garantizar que solo se generen contraseñas con parámetros válidos.

3. **Base para futuras mejoras**: El código desarrollado es solo una fase inicial del proyecto, simple para tener una base inicial para el resto de funcionalidades futuras del proyecto.