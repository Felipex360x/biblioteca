# Monolítica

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

## Proyecto: Lista de tareas web

Una página donde una persona anota y organiza sus pendientes. Todo vive en una sola aplicación.

**Funciones:**

- Crear, editar y borrar tareas
- Marcarlas como terminadas
- Iniciar sesión

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | Python |
| Framework | Django (incluye pantallas, lógica y usuarios) |
| Interfaz | Plantillas de Django + Bootstrap |
| Base de datos | SQLite |
| Despliegue | Render |

### Estructura sugerida

```
tareas/
├── manage.py
├── config/
└── tareas/   (modelos, vistas, plantillas)
```
