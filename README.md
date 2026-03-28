# 📦 Python Module - Riwi (Inventory & Sales Systems)

Este repositorio contiene el progreso y los proyectos desarrollados durante el módulo de Python en **Riwi**. El proyecto ha evolucionado desde scripts básicos de consola hasta un sistema modular con persistencia de datos.

## 📅 Entregables por Semana

### 🔹 Semana 1: Registro de Ventas Básico
Primer acercamiento a la lógica de programación en Python, enfocado en la captura y validación de datos.
*   **Requerimientos cumplidos**:
    *   Solicitud obligatoria de: **Nombre, Precio y Cantidad**.
    *   **Validación de datos**: Bucles `while` para reintentar la entrada si el precio o cantidad son menores o iguales a cero.
    *   **Cálculo preciso**: Procesamiento automático del costo total por producto.
    *   **Diagrama de Flujo**: Diseño que refleja las fases de Entrada, Procesamiento y Salida.
    *   **Código Limpio**: Estructura comentada y sin errores de sintaxis.

### 🔹 Semana 2: Sistema de Inventario Modular
Evolución hacia una aplicación más compleja utilizando estructuras de datos avanzadas y modularización.
*   **Requerimientos cumplidos**:
    *   **Menú Interactivo**: Ciclo principal que mantiene el programa activo hasta que el usuario decide salir.
    *   **Estructura de Datos**: Almacenamiento de productos mediante una **Lista de Diccionarios**.
    *   **Manejo de Errores**: Uso de bloques `try-except` para gestionar opciones inválidas sin cerrar el programa.
    *   **Cálculos de Inventario**: Función para mostrar el valor total acumulado y el conteo de productos registrados.
    *   **Modularización**: Código dividido en funciones independientes, altamente legible y comentado en inglés.

### 🔹 Proyecto Final (Actual): Sistema Extendido
El sistema actual integra todas las funciones anteriores y añade:
*   **Búsqueda y Actualización**: Localización y modificación de productos existentes.
*   **Eliminación Segura**: Borrado de items sin afectar la integridad de la lista.
*   **Persistencia CSV**: Funciones para `Guardar` y `Cargar` datos desde archivos externos, evitando la pérdida de información al cerrar el programa.

## 🚀 Cómo ejecutar los programas
Cada semana tiene su propio punto de entrada o está integrada en el flujo principal:

1.  **Clonar el repositorio**:
    ```bash
    git clone https://github.com/Python_module_riwi.git
    ```
2.  **Ejecutar el programa principal**:
    ```bash
    python main.py
    ```

## 🛠️ Tecnologías utilizadas
*   **Lenguaje**: Python 3.x
*   **Librerías**: `csv` (manejo de datos), `os` (verificación de archivos), `math`.
*   **Control de Versiones**: Git & GitHub.

## 👤 Autor
*   **Mauricio Onofre** - [onomauri](https://github.com)

---
*Proyectos desarrollados para Riwi - 2026*
