# MatchPoint

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio)**

### Comparación local. Datos bajo tu control.

Compara identificadores de archivos **CSV y Parquet** con grandes colecciones de referencia. Cada job utiliza un DAT autenticado y una referencia inmutable en memoria; la comparación se realiza localmente y conserva el orden, los duplicados y las claves originales.

**[Instalar con un comando](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Instalacion)** · **[Empezar ahora](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Primeros-pasos)** · **[Referencia de comandos](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Referencia-CLI)** · **[Resolver un problema](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Operacion-y-diagnostico)**

---

## Encuentra tu camino

| Quiero… | Consulta |
| --- | --- |
| Instalar y ejecutar la primera comparación | [Instalación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Instalacion) → [Primeros pasos](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Primeros-pasos) |
| Trabajar desde la interfaz del terminal | [Interfaz y atajos](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Interfaz-de-terminal) |
| Preparar datos e interpretar resultados | [Datasets y reglas](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Datasets-y-reglas) · [Resultados e integridad](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Resultados-e-integridad) |
| Configurar la integración y proteger los secretos | [Configuración](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Configuracion) · [Autenticación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Autenticacion-y-secretos) |
| Pausar, reanudar o recuperar un job | [Jobs y recuperación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Jobs-y-recuperacion) · [Diagnóstico](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Operacion-y-diagnostico) |
| Integrar un productor de DAT | [Producción de DAT](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Produccion-de-DAT) · [Contrato PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01) |
| Entender y desarrollar el proyecto | [Arquitectura](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Arquitectura) · [Desarrollo](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Desarrollo-y-pruebas) |

## El significado del resultado

```text
customer-000042: true
customer-000099: false
customer-000042: true
```

`false` indica ausencia en la referencia consultada cuando el productor y el consumidor utilizan las mismas reglas. `true` indica **posible presencia**: los filtros de Bloom admiten falsos positivos. El límite nominal admitido es **0,1%**; esto no equivale a una garantía de acierto por registro. Los valores anteriores solo ilustran el formato.

Los errores de entrada, autenticación o integridad interrumpen la operación. Un resultado parcial no es un resultado completo.

## Identidad y compatibilidad

El producto se llama **MatchPoint**. El instalador añade el comando `matchpoint`. El ejecutable compilado, el paquete Rust y el espacio de nombres de almacenamiento siguen siendo `pgm-data`, lo que preserva los comandos y datos existentes. Las etiquetas de la interfaz se mantienen en inglés; esta versión de la Wiki explica el flujo en español.

La referencia operativa es el comportamiento de la versión **0.1.0**. Usa la barra lateral para consultar todas las guías y contratos.
