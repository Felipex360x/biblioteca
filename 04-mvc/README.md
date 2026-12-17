# MVC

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

## Proyecto: Agenda de contactos

Aplicación web para guardar y buscar contactos.

**Funciones:**

- Crear, editar y borrar contactos
- Buscar por nombre
- Agrupar (familia, trabajo)

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | PHP |
| Framework | Laravel (MVC) |
| Vistas | Blade + Tailwind CSS |
| Base de datos | MySQL |
| Pruebas | PHPUnit |

### Estructura sugerida

```
agenda/
├── app/Models/
├── app/Http/Controllers/
└── resources/views/
```
