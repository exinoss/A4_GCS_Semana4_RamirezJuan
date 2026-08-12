# A4_GCS_Semana4_RamirezJuan

Práctica de **Gestión de Configuración de Software (GCS)** — Control de Cambios.

## Caso elegido

**Opción A — Cambio funcional (alcance)**: Sistema de Inventario.
Solicitud: agregar un campo obligatorio **Lote** y **fecha de caducidad** en productos perecibles, con impacto en reportes y exportación.

## Estructura del repositorio

```
/docs
  /SRS         -> requisitos del sistema
  /Quality     -> plan de calidad, criterios de aceptación
  /Lifecycle   -> CR, actas de decisión, evidencias del flujo de cambio
/src           -> código fuente (paquete Python "inventario")
/tests         -> pruebas automatizadas (pytest)
/config        -> archivos de configuración
CM_PLAN.md     -> plan de gestión de configuración
CHANGELOG.md   -> historial de cambios liberados
```

## Requisitos

- [uv](https://docs.astral.sh/uv/) para gestionar el entorno y dependencias de Python.

## Uso

```bash
# instalar dependencias
uv sync

# correr las pruebas
uv run pytest

# exportar el inventario de ejemplo a CSV
uv run python -m inventario
```

## Flujo de control de cambios

Cada cambio se gestiona como un CR (Change Request):

1. Se registra un **Issue** en GitHub describiendo la solicitud.
2. Se crea una rama `feature/CR-XXX-descripcion` desde `main`.
3. El cambio se implementa con commits trazables al CR y pruebas asociadas.
4. Se abre un **Pull Request** hacia `main`, referenciando el Issue.
5. Tras revisión y aprobación, se hace merge desde GitHub.
6. Se libera un **tag/release** documentado en `CHANGELOG.md`.

Detalle del proceso, análisis de impacto, matriz de riesgo y trazabilidad en `docs/Lifecycle`.
