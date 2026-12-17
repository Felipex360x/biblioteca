# Tuberías y filtros

**En simple:** una línea de ensamblaje: cada estación hace un paso.

**En técnico:** *filtros* independientes que transforman un flujo de datos, conectados por *tuberías*.

```mermaid
flowchart LR
  A[Entrada] --> B[Limpiar] --> C[Transformar] --> D[Validar] --> E[Salida]
```

**Cómo funciona:** entran datos crudos, cada filtro hace una transformación y sale el resultado.

- **Ventajas:** pasos reutilizables y fáciles de probar.
- **Desventajas:** poco apta para apps interactivas, el paso más lento frena a todos.
- **Se usa en:** ETL, análisis de datos, compiladores, audio y video.
- **Proyectos reales:** terminal Unix/Linux, FFmpeg, LLVM.
- **Tecnologías:** Apache Beam, Airflow, FFmpeg, shell.

## Proyecto: Limpiador de reportes de ventas

Toma un archivo de ventas desordenado y entrega un resumen limpio.

**Funciones:**

- Leer un CSV o Excel
- Quitar vacíos, duplicados y errores
- Generar totales por producto

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | Python |
| Procesamiento | Pandas |
| Orquestación | Apache Airflow (opcional) |
| Entrada y salida | Archivos CSV y Excel |

### Estructura sugerida

```
ventas/
├── filtros/   (leer, limpiar, transformar, resumir)
└── main.py
```
