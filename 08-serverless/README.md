# Serverless

**En simple:** pedir un taxi en vez de tener carro: pagas solo cuando lo usas.

**En técnico:** funciones como servicio (FaaS) que se ejecutan ante un evento y escalan solas. No guardan estado y pueden tener *arranque en frío*.

```mermaid
flowchart LR
  E[Evento] --> F[Función en la nube]
  F --> A[(Almacenamiento)]
  F --> BD[(Base de datos)]
  F --> M[Correo]
```

**Cómo funciona:** pasa algo, la nube arranca la función, esta hace su tarea y se apaga.

- **Ventajas:** pago por uso, escala automática, sin administrar servidores.
- **Desventajas:** demora al arrancar, dependencia del proveedor, no ideal para procesos largos.
- **Se usa en:** procesar imágenes, enviar correos, APIs de tráfico variable.
- **Proyectos reales:** iRobot, Coca-Cola (máquinas expendedoras), A Cloud Guru.
- **Tecnologías:** AWS Lambda, Azure Functions, Google Cloud Functions.

## Proyecto: Reductor de fotos

Al subir una foto, una función crea automáticamente una versión pequeña.

**Funciones:**

- Subir una imagen
- Reducir su tamaño
- Guardar y compartir el resultado

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | Node.js |
| Funciones | AWS Lambda |
| Archivos | Amazon S3 |
| Entrada | API Gateway |
| Base de datos | DynamoDB |
| Imágenes | librería Sharp |

### Estructura sugerida

```
fotos/
├── funciones/reducir/
└── template.yaml
```
