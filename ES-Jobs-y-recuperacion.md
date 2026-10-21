# Jobs, pausa y recuperación

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Jobs-and-recovery) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Jobs-y-recuperacion)**

Un job es la unidad persistente de trabajo: UUID, copia de la entrada, reglas, huella digital del filtro, destino principal, contadores y checkpoint. Reanuda esta unidad en lugar de crearla de nuevo tras cada fallo.

## Estados y reanudación

| Estado | Significado operativo |
| --- | --- |
| `PREPARED` | Entrada preparada; puede esperar la descarga o la primera ejecución |
| `RUNNING` | La comparación se ha iniciado; después de una interrupción, requiere reanudación y validación |
| `PAUSED` | Parada coordinada con checkpoint confirmado |
| `PREPARE_FAILED` | Fallo local de procesamiento registrado; corrige la causa y reanuda |
| `COMPLETED` | Resultado final publicado; las consultas posteriores verifican la integridad |

Los fallos de descarga o validación anteriores al procesamiento pueden dejar el job en el estado ya guardado. Por eso, considera también la fase de actividad y el mensaje de error; el nombre del estado por sí solo no identifica todas las causas.

```mermaid
flowchart LR
    A[Preparar entrada] --> B[PREPARED]
    B --> C[Obtener y validar DAT]
    C --> D[RUNNING]
    D --> E[PAUSED]
    E --> C
    D --> F[COMPLETED]
    D --> G[PREPARE_FAILED]
    G --> C
```

## Pausar y reanudar

En la TUI, **P** solicita una parada segura y **R** reanuda el job seleccionado una vez que el worker se ha detenido. En la CLI, **Ctrl+C** solicita una cancelación coordinada.

```sh
pgm-data job list
pgm-data job status JOB_ID
pgm-data job resume JOB_ID --threads 4
```

Los checkpoints se confirman cada 100.000 registros de forma predeterminada y al pausar. Conservan la posición del CSV o el desplazamiento de líneas de Parquet, los contadores y el SHA-256 del prefijo de salida. Una reanudación elimina los bytes aún no confirmados antes de continuar.

**En el mismo proceso**, un job pausado mantiene su filtro en RAM. **Después de salir**, es necesario obtener de nuevo el token/DAT y reproducir la huella digital del filtro original. No hay caché de DAT en disco para reanudar sin conexión. Si el servidor solo ofrece una instantánea nueva, restaura la instantánea exacta o crea otro job.

## Fallo durante la descarga

Si la entrada ya se ha preparado, el UUID permanece en Jobs: corrige la fuente de datos, la autenticación o la red y pulsa **R**. Los fallos anteriores a la preparación devuelven el formulario New Job para corregirlo. Lee [Descargas y reintentos](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Descargas-y-reintentos) antes de cambiar los límites.

## Eliminación

En la TUI, **X/Delete** abre una confirmación con Cancel seleccionado. Desde la CLI:

```sh
pgm-data job delete JOB_ID --yes
```

Elimina únicamente la copia de entrada, los metadatos, el checkpoint y las salidas internas de ese job, y libera el filtro pausado. Conserva el dataset original, el resultado principal externo y las exportaciones. La eliminación del estado es irreversible sin una copia de seguridad propia.

Los jobs en uso están protegidos por bloqueos estables. Si la eliminación se interrumpe después de trasladar el directorio a una ubicación temporal, el siguiente inicio intenta completar únicamente las operaciones reconocidas en `matching/deleting/`. No edites UUID ni sigas enlaces simbólicos para forzar la limpieza.

## Copia de seguridad

Pausa o cierra la aplicación, copia su directorio de datos como una unidad coherente y copia por separado los resultados externos. No cuentes con la copia de seguridad de los jobs para guardar el DAT o la clave AES: estos valores no se persisten. Conserva la capacidad de obtener del proveedor la instantánea exacta.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
