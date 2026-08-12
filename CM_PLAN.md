# Plan de Gestión de Configuración (CM_PLAN)

## Propósito

Definir cómo se identifican, controlan y liberan los cambios sobre los elementos de configuración (EC) del proyecto **Sistema de Inventario**, asegurando trazabilidad y estabilidad del producto.

## Elementos de configuración (EC)

| EC | Ubicación | Descripción |
|---|---|---|
| Requisitos | `docs/SRS` | Especificación de requisitos del sistema |
| Calidad | `docs/Quality` | Plan de calidad y criterios de aceptación |
| Ciclo de vida / CR | `docs/Lifecycle` | Solicitudes de cambio, actas, evidencia del flujo |
| Código fuente | `src` | Paquete Python `inventario` |
| Pruebas | `tests` | Suite de pruebas automatizadas (pytest) |
| Configuración | `config` | Archivos de configuración del sistema |

## Estrategia de ramas

- `main`: rama estable, siempre desplegable. Solo recibe cambios vía Pull Request aprobado.
- `feature/CR-XXX-descripcion`: una rama por CR, creada desde `main`.

## Versionado

Versionado semántico (`MAJOR.MINOR.PATCH`) mediante tags/releases de Git:

- **MAJOR**: cambios incompatibles.
- **MINOR**: nueva funcionalidad compatible (ej. nuevos campos, Opción A).
- **PATCH**: correcciones (ej. hotfixes, Opción B).

## Roles

| Rol | Responsable |
|---|---|
| Solicitante / PM | Juan Ramírez |
| Líder técnico / Dev | Juan Ramírez |
| QA | Juan Ramírez |
| CCB (Comité de Control de Cambios) | Juan Ramírez |

## Herramientas

GitHub (Issues + Pull Requests + tags/releases) como repositorio y sistema de seguimiento del control de cambios.

## Tablas de la práctica

Las tablas de Solicitud de Cambio, Análisis de Impacto, Matriz de Riesgo, Seguimiento del Cambio y Trazabilidad de la guía de la práctica se documentan por separado (ubicación a definir).
