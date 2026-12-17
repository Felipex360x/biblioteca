# Arquitecturas de software

La **arquitectura de software** es la forma en que se organizan las partes de un sistema y cómo se comunican. Es como el plano de una casa. Un mismo proyecto puede combinar varias, 
este repo es uno donde se puede ver cada una de ellas con un proyecto 

## Índice

1. [Monolítica](#1-monolítica)
2. [Cliente-servidor](#2-cliente-servidor)
3. [En capas](#3-en-capas)
4. [MVC](#4-mvc)
5. [Hexagonal y Limpia](#5-hexagonal-y-limpia)
6. [Microservicios](#6-microservicios)
7. [Orientada a eventos](#7-orientada-a-eventos)
8. [Serverless](#8-serverless)
9. [Tuberías y filtros](#9-tuberías-y-filtros)
10. [Microkernel](#10-microkernel)
- [¿Cuál elegir?](#cuál-elegir)
- [Glosario](#glosario)

---

## 1. Monolítica

**En simple:** una tienda pequeña donde una sola persona atiende, cobra y lleva las cuentas.

**En técnico:** una única unidad desplegable; interfaz, lógica y acceso a datos comparten código, proceso y normalmente una base de datos. Ordenada por módulos se llama *monolito modular*.

```mermaid
flowchart LR
  subgraph App[Una sola aplicación]
    UI[Interfaz] <--> L[Lógica] <--> D[Datos]
  end
  D <--> BD[(Base de datos)]
```

**Cómo funciona:** el usuario pide algo, la misma aplicación valida, calcula, consulta y responde. Para publicar un cambio se despliega todo.

- **Ventajas:** rápida de crear, fácil de desplegar y depurar, sin latencia entre módulos.
- **Desventajas:** al crecer sin orden se enreda, se escala entera, un error grave puede tumbar todo.
- **Se usa en:** prototipos, startups, sistemas de inventario o facturación.
- **Proyectos reales:** Stack Overflow, Shopify (monolito modular), Basecamp.
- **Tecnologías:** Ruby on Rails, Django, Laravel, Spring Boot, ASP.NET.

## 2. Cliente-servidor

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

## 3. En capas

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

## 4. MVC

**En simple:** en una cafetería, el mesero (controlador) toma el pedido, la cocina (modelo) lo prepara y el plato (vista) es lo que ves.

**En técnico:** separa datos y reglas (Modelo), presentación (Vista) y manejo de entradas (Controlador). Variantes: MTV, MVP, MVVM.

```mermaid
flowchart LR
  U[Usuario] --> C[Controlador] --> M[Modelo] --> V[Vista] --> U
```

**Cómo funciona:** el usuario hace clic, el controlador pide datos al modelo y la vista los muestra.

- **Ventajas:** separa diseño y lógica, equipos en paralelo.
- **Desventajas:** los controladores tienden a engordar, excesivo para algo diminuto.
- **Se usa en:** aplicaciones web y móviles con pantallas y formularios.
- **Proyectos reales:** GitHub (Rails), Instagram (Django), Basecamp (Rails).
- **Tecnologías:** Rails, Laravel, Django, ASP.NET MVC, Spring MVC.

## 5. Hexagonal y Limpia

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

## 6. Microservicios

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

## 7. Orientada a eventos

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

## 8. Serverless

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

## 9. Tuberías y filtros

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

## 10. Microkernel

**En simple:** un celular: trae lo básico y tú instalas las apps que quieras.

**En técnico:** un núcleo mínimo con una interfaz de extensión; los *plugins* agregan funciones sin modificarlo.

```mermaid
flowchart LR
  P1[Plugin idiomas] <--> N((Núcleo))
  P2[Plugin temas] <--> N
  N <--> P3[Plugin Git]
  N <--> P4[Tu plugin]
```

**Cómo funciona:** el núcleo arranca, carga los plugins y cada uno añade su función.

- **Ventajas:** muy extensible, terceros pueden aportar.
- **Desventajas:** difícil diseñar la interfaz, un plugin malo afecta rendimiento o seguridad.
- **Se usa en:** editores, navegadores, gestores de contenido.
- **Proyectos reales:** Visual Studio Code, Eclipse, WordPress.
- **Tecnologías:** APIs de extensiones, OSGi, carga dinámica de módulos.

---

## ¿Cuál elegir?

| Si tu proyecto es… | Empieza con |
|---|---|
| Un prototipo o app pequeña | Monolito (con MVC) |
| Un sistema de gestión empresarial | Capas |
| Reglas de negocio complejas y de larga vida | Hexagonal / Limpia |
| Una plataforma enorme con varios equipos | Microservicios + eventos |
| Tareas esporádicas o tráfico impredecible | Serverless |
| Procesamiento de datos por etapas | Tuberías y filtros |
| Un programa que otros puedan ampliar | Microkernel |

**Consejo:** empieza simple. Un monolito bien ordenado se puede dividir después si hace falta.

## Glosario

| Palabra | Qué significa |
|---|---|
| API | La "ventanilla" por la que un programa le pide cosas a otro |
| Desplegar | Publicar el programa para que la gente lo use |
| Escalar | Aumentar la capacidad para más usuarios |
| Acoplamiento | Cuánto depende una parte de otra |
| Latencia | Tiempo que tarda una respuesta |
| Cola de mensajes | Fila donde se guardan avisos hasta procesarlos |
