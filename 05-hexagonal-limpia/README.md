# Hexagonal y Limpia

**En simple:** un aparato con enchufes: el corazón no cambia y conectas distintos accesorios.

**En técnico:** *puertos y adaptadores*. El dominio no depende de frameworks ni bases de datos; define interfaces y la tecnología externa las implementa (inversión de dependencias).

```mermaid
flowchart LR
  W[Web / API] --> N((Dominio))
  T[Pruebas] --> N
  BD[(Base de datos)] --> N
  E[Pagos / correo] --> N
```

*Las flechas indican dependencias: todo apunta al dominio.*

**Cómo funciona:** un adaptador de entrada llama un caso de uso, el dominio decide y, si necesita guardar o enviar algo, usa un puerto.

- **Ventajas:** muy fácil de probar, permite cambiar de tecnología, dura años.
- **Desventajas:** más archivos y abstracciones, curva de aprendizaje.
- **Se usa en:** banca, seguros, pagos, logística.
- **Proyectos reales:** Netflix (app interna de su estudio). Para estudiar: `jasontaylordev/CleanArchitecture` y `Sairyss/domain-driven-hexagon` en GitHub.
- **Tecnologías:** .NET, Java, Kotlin, NestJS, DDD.

## Proyecto: Préstamo de libros de una biblioteca

Sistema donde las reglas (máximo de libros, fechas, multas) están aisladas de la tecnología.

**Funciones:**

- Prestar y devolver libros
- Máximo 3 préstamos por socio
- Calcular multas por retraso

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | TypeScript |
| Framework (adaptador de entrada) | NestJS |
| Base de datos (adaptador de salida) | PostgreSQL con Prisma |
| Pruebas del dominio | Jest |
| Contenedores | Docker |

### Estructura sugerida

```
biblioteca/
├── dominio/
├── aplicacion/
├── adaptadores/
└── infraestructura/
```
