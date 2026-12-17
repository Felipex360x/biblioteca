# Orientada a eventos

**En simple:** un grupo de avisos: alguien publica "llegó un pedido" y cada interesado hace su parte.

**En técnico:** productores emiten eventos a un *broker* y los consumidores se suscriben. Comunicación asíncrona y consistencia eventual.

```mermaid
flowchart LR
  T[Tienda] --> B[[Broker / cola]]
  B --> F[Facturación]
  B --> Bo[Bodega]
  B --> N[Notificaciones]
```

**Cómo funciona:** ocurre algo, el broker guarda el evento y cada consumidor reacciona a su ritmo.

- **Ventajas:** bajo acoplamiento, aguanta picos.
- **Desventajas:** cuesta seguir el flujo, mensajes repetidos o desordenados.
- **Se usa en:** pedidos en línea, sensores (IoT), fraude, notificaciones.
- **Proyectos reales:** LinkedIn (creó Kafka), Uber, Netflix.
- **Tecnologías:** Apache Kafka, RabbitMQ, AWS SNS/SQS.

## Proyecto: Avisos de pedidos en línea

Cuando entra un pedido, facturación, bodega y notificaciones reaccionan solas.

**Funciones:**

- Publicar el evento "pedido creado"
- Generar la factura y descontar inventario
- Enviar un correo de confirmación

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | Node.js |
| Broker de eventos | RabbitMQ |
| Base de datos | MongoDB |
| Correo | Nodemailer |
| Contenedores | Docker Compose |

### Estructura sugerida

```
avisos/
├── productor/
└── consumidores/   (facturacion, bodega, notificaciones)
```
