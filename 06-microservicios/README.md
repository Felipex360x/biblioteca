# Microservicios

**En simple:** un centro comercial: si la heladería cierra, la zapatería sigue vendiendo.

**En técnico:** servicios pequeños, desplegables por separado, cada uno con su base de datos, que se comunican por REST, gRPC o mensajería.

```mermaid
flowchart LR
  C[Cliente] --> G[API Gateway]
  G --> U[Usuarios] --> U1[(BD)]
  G --> P[Pagos] --> P1[(BD)]
  G --> K[Catálogo] --> K1[(BD)]
```

**Cómo funciona:** la petición entra por el gateway, que la dirige al servicio correspondiente.

- **Ventajas:** se escala solo lo necesario, equipos independientes, fallos aislados.
- **Desventajas:** operación cara y compleja, difícil mantener datos consistentes.
- **Se usa en:** plataformas grandes con mucho tráfico y varios equipos.
- **Proyectos reales:** Netflix, Amazon, Uber.
- **Tecnologías:** Docker, Kubernetes, Kafka, gRPC, Spring Cloud.

## Proyecto: Tienda en línea pequeña

Tienda dividida en servicios independientes: usuarios, catálogo y pedidos.

**Funciones:**

- Registro de usuarios
- Ver productos
- Crear pedidos

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Servicios | Java con Spring Boot |
| Puerta de entrada | Spring Cloud Gateway |
| Bases de datos | PostgreSQL, una por servicio |
| Comunicación | REST y RabbitMQ |
| Contenedores | Docker Compose |

### Estructura sugerida

```
tienda/
├── gateway/
├── usuarios/
├── catalogo/
└── pedidos/
```
