# Memoria y paralelismo

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Memoria-e-paralelismo) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Memory-and-parallelism) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Memoria-y-paralelismo)**

El DAT transferido, las etapas controladas de descifrado y el array de bits utilizan mapeos anónimos bloqueados con `mlock`. Si el sistema no permite bloquear la memoria, la carga falla. No hay una alternativa que guarde el DAT en un archivo o en memoria sin bloquear.

## Ciclo de vida de la referencia

| Evento | Efecto |
| --- | --- |
| Nuevo job OAuth | Token `client_credentials` y DAT nuevos |
| Precarga con D | Una descarga pendiente, consumida por un único job |
| Pausa en el mismo proceso | El filtro permanece asociado al mismo job |
| Finalización, fallo o eliminación | La referencia se libera después de esperar a que terminen los workers |
| Sign out o salida normal | Se liberan los filtros y la clave de la sesión |
| Reinicio | Sin caché; la reanudación descarga de nuevo la instantánea fijada |

La última referencia pone a cero el mapeo antes de desmapearlo. La clave de inicio de sesión puede durar entre jobs hasta el cierre de sesión, un cambio de perfil o la salida; esto no convierte el filtro de un job en una caché reutilizable para otros jobs.

## Dimensionar la RAM

El límite `max_memory_mib` restringe los bits residentes, incluidos los jobs pausados. El pico también incluye los bloques de la transferencia, el búfer AEAD contiguo, el texto sin cifrar todavía comprimido cuando corresponde, los bits decodificados, las colas y los búferes CSV/Parquet. El límite del filtro no es un techo absoluto del RSS.

Finaliza o elimina los jobs pausados para liberar referencias. Consulta los límites de memoria bloqueada del sistema cuando se deniegue `mlock`. Aumentar únicamente el límite de la aplicación no aumenta el límite del sistema operativo.

Estas garantías cubren los mapeos controlados por la aplicación. No todos los búferes temporales de HTTP/TLS/códecs/cifrado están bloqueados. Los volcados con privilegios, la hibernación y la limpieza tras `SIGKILL` o una pérdida de energía quedan fuera de esta garantía. Las entradas, los checkpoints y los resultados siguen en disco.

## Límite de memoria en Linux y WSL2

Comprueba los límites del shell que inicia la aplicación:

```sh
ulimit -Sl
ulimit -Hl
```

Los valores de Bash para memoria bloqueada se expresan en KiB. El pico de mapeos simultáneos debe caber en el límite disponible. Si el límite hard ya permite el valor necesario, ajusta el soft en el propio terminal antes de iniciar la aplicación. Si el hard es insuficiente, el administrador debe ajustar la política del usuario o de la sesión según el tamaño aprobado e iniciar una sesión nueva. No ejecutes la aplicación como root para eludir la política.

El instalador no concede capabilities al binario ni cambia los límites globales. El fallo sigue siendo explícito cuando no es posible bloquear la referencia.

## Hilos de CPU

Usa **New Job**, **Settings → Rules**, **T** en Jobs o `--threads` para seleccionar entre 1 y 256 workers. El valor predeterminado es el número de CPU disponibles, limitado a 32; los metadatos antiguos sin hilos utilizan 1.

```sh
pgm-data match --input events.parquet --key device_id --transform sha256 --threads 8
pgm-data job resume JOB_ID --threads 4
pgm-data job threads JOB_ID --threads 2
```

El coordinador lee registros reales en tandas de hasta 8.192, distribuye bloques a workers persistentes y escribe los resultados en orden. Cada cola de entrada tiene capacidad 1; la cola de resultados tiene capacidad N. El filtro se comparte por referencia y no se copia por hilo.

La pausa o cancelación espera a que terminen todos los workers y confirma un checkpoint. El número de hilos puede cambiar entre ejecuciones sin modificar la regla ni la huella digital. Más hilos pueden empeorar el rendimiento por el coste del hash, la memoria, el análisis o el disco; compara con la referencia de un hilo.

## Política de caché antigua

En el primer inicio con esta política, el servicio elimina únicamente los archivos de caché antiguos reconocidos y escribe `ram-only-v1.json`. Detén los binarios antiguos antes de esta transición. Eliminar archivos de un SSD no equivale a un borrado forense de los sectores.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
