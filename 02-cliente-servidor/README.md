# Cliente-servidor

**En simple:** un restaurante: tú pides y la cocina prepara y entrega.

**En técnico:** modelo de petición y respuesta en el que varios clientes consumen recursos de un servidor mediante un protocolo (HTTP, WebSocket, SMTP).

```mermaid
flowchart LR
  C1[Celular] <--> S[Servidor]
  C2[Computador] <--> S
  C3[Tablet] <--> S
  S <--> BD[(Base de datos)]
```

**Cómo funciona:** el cliente envía la petición, el servidor verifica quién eres, procesa, consulta los datos y responde.

- **Ventajas:** control y seguridad centralizados, muchos clientes a la vez.
- **Desventajas:** el servidor es un punto único de fallo, depende de la red, puede saturarse.
- **Se usa en:** webs, apps móviles, correo, banca en línea, juegos multijugador.
- **Proyectos reales:** Gmail, WhatsApp, Minecraft multijugador.
- **Tecnologías:** HTTP/REST, WebSocket, Nginx, Node.js, PostgreSQL.

## Proyecto: Menú y pedidos de un restaurante

Los clientes ven el menú en el celular y el restaurante recibe los pedidos en su servidor.

**Funciones:**

- Ver el menú
- Hacer un pedido
- Consultar el estado del pedido

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Cliente | React |
| Servidor | Node.js + Express |
| Comunicación | API REST (JSON) |
| Base de datos | PostgreSQL |
| Despliegue | Vercel (cliente) y Render (servidor) |

### Estructura sugerida

```
restaurante/
├── cliente/
└── servidor/
```
