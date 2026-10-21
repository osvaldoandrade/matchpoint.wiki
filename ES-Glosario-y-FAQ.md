# Glosario y preguntas frecuentes

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)**

## Vocabulario

| Término | Significado en MatchPoint |
| --- | --- |
| Dataset | Archivo CSV/Parquet que proporciona los registros de entrada |
| Clave | Valor de la columna elegida, conservado en la salida |
| Regla | Selección de columna, análisis y transformación explícitos |
| DAT | Artefacto serializado de la referencia de comparación |
| Filtro de Bloom | Estructura compacta y probabilística de pertenencia |
| Instantánea | Referencia inmutable validada, identificada por una huella digital |
| Huella digital / fijación | SHA-256 lógico del Bloom fijado en el job |
| PGMENC01 | Contenedor AES-256-GCM que protege el DAT en tránsito |
| AAD | Cabecera autenticada por GCM, sin ser texto cifrado |
| Job | Unidad persistente con UUID, entrada copiada, regla, referencia y destino |
| Checkpoint | Posición, contadores y prefijo de salida confirmados para la reanudación |
| Precarga | DAT verificado en RAM para su consumo por un único job siguiente |
| Resultado principal | Archivo completo publicado en el destino fijado al crear el job |
| Exportación | Copia adicional de un resultado completo y verificado |
| FPP | Probabilidad nominal de falso positivo del diseño del filtro |

## ¿Por qué el comando sigue siendo pgm-data?

El producto se llama MatchPoint. El nombre del ejecutable, del crate y del almacenamiento conserva la compatibilidad con las instalaciones, los scripts y los jobs existentes.

## ¿Puedo utilizar identificadores que no sean de clientes?

Sí. La clave puede representar productos, dispositivos, cuentas o eventos. El requisito es una representación compatible con el productor de la referencia. Consulta [Datasets y reglas](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Datasets-y-reglas).

## ¿`true` confirma la presencia?

Indica posible presencia. Los filtros de Bloom tienen falsos positivos; la validación exacta requiere una fuente autorizada. `false` se aplica a la instantánea y a las reglas acordadas, no a una base de datos externa en tiempo real.

## ¿La aplicación envía mi dataset al servidor?

El flujo de comparación obtiene el token y el DAT; la comparación de las claves se realiza localmente. Las entradas y las salidas se guardan en el disco local y necesitan una protección apropiada.

## ¿Puedo ejecutar todo de forma no interactiva?

La CLI prepara, enumera e inspecciona jobs, pero los comandos de consumo o descarga requieren introducir la clave AES de forma oculta en un terminal. No hay flags ni una variable de entorno para inyectarla. No prometas una automatización de la comparación sin interfaz antes de definir otra solución de custodia de la clave.

## ¿Puedo reanudar sin conexión después de cerrar el programa?

No hay caché de DAT en disco. Una pausa dentro del mismo proceso mantiene la referencia; después de cerrar, la reanudación depende de volver a descargar la instantánea exacta. Consulta [Jobs y recuperación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Jobs-y-recuperacion).

## ¿Puedo abrir un DAT local cifrado con inspect?

`bloom inspect` lee un DAT local sin cifrado, raw/GZip según el formato. PGMENC01 se abre en el flujo autenticado de descarga. El productor debe validar el contenedor con una implementación compatible y los [vectores del contrato](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01).

## ¿Más hilos o conexiones siempre ayudan?

No. Los hilos de CPU y el paralelismo HTTP afectan a partes diferentes del flujo. El análisis, el hash, el disco, la memoria y los límites del endpoint pueden dominar. Comienza con los valores predeterminados y compáralos con una referencia inicial.

## ¿Dónde está mi resultado?

Consulta la ruta absoluta en Jobs o `job status`. Los nuevos jobs fijan `./result-JOB_ID.txt` en el directorio de creación. La carpeta utilizada al reanudar no mueve ese archivo. E/`job export` crea una copia adicional.

## ¿Eliminar un job borra el dataset original o el resultado externo?

No. Elimina la copia interna y el estado de ese job. Conserva la entrada original, el resultado principal externo y las exportaciones. La eliminación interna requiere confirmación y no se puede deshacer sin una copia de seguridad.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
