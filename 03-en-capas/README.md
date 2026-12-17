# En capas

**En simple:** un edificio por pisos; cada piso habla solo con el de al lado.

**En técnico:** capas horizontales con una responsabilidad cada una; las dependencias van de arriba hacia abajo. *Layer* es capa lógica y *tier* es nivel físico.

```mermaid
flowchart TB
  P[Presentación] <--> N[Lógica de negocio] <--> A[Acceso a datos] <--> BD[(Base de datos)]
```

**Cómo funciona:** la pantalla recibe los datos, el negocio aplica las reglas, la capa de datos guarda o consulta y la respuesta sube por el mismo camino.

- **Ventajas:** orden claro, fácil de aprender y de probar.
- **Desventajas:** un campo nuevo toca varias capas, código repetitivo.
- **Se usa en:** ERP, CRM, gestión de clínicas, colegios o contabilidad.
- **Proyectos reales:** Odoo, Android (pila de capas), modelo TCP/IP.
- **Tecnologías:** Spring, .NET, Python, SQL Server, Oracle.

## Proyecto: Inventario de una tienda

Sistema para controlar productos, entradas y ventas.

**Funciones:**

- Registrar productos
- Vender sin permitir stock negativo
- Reporte de productos por agotarse

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | C# |
| Presentación | ASP.NET Core con Razor Pages |
| Negocio | Librería de clases en .NET |
| Datos | Entity Framework Core |
| Base de datos | SQL Server Express |

### Estructura sugerida

```
Inventario/
├── Inventario.Web/
├── Inventario.Negocio/
└── Inventario.Datos/
```
