# Microkernel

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

## Proyecto: Calculadora con plugins

Un programa básico al que se le agregan operaciones como extensiones.

**Funciones:**

- El núcleo carga los plugins
- Sumar y restar como plugins iniciales
- Agregar nuevas operaciones sin tocar el núcleo

### Stack tecnológico

| Parte | Tecnología |
|---|---|
| Lenguaje | TypeScript |
| Entorno | Node.js |
| Plugins | Módulos cargados dinámicamente |
| Interfaz | Consola |
| Pruebas | Vitest |

### Estructura sugerida

```
calculadora/
├── nucleo/
└── plugins/
```
