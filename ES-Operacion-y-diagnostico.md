# Operación y diagnóstico

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Operacao-e-diagnostico) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Operations-and-diagnostics) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Operacion-y-diagnostico)**

Comienza por el UUID del job, la fase **LIVE ACTIVITY** y el último mensaje. La ausencia de progreso de líneas durante OAuth o la descarga no significa que la comparación local esté bloqueada.

## Diagnóstico por síntoma

| Síntoma | Qué comprobar | Siguiente acción |
| --- | --- | --- |
| Home permanece bloqueada | URL de token, identidad, secreto, ámbito y respuesta Bearer válida | Corregir e intentar Sign in de nuevo |
| Clave Base64 rechazada | Base64 estándar con padding y exactamente 32 bytes decodificados | Introducir la clave correcta en el campo enmascarado |
| Cabeceras lentas | Fase, reloj, último estado y plazo del DAT | Esperar dentro del plazo o pausar; no confundir con body idle |
| 401 en el DAT | Autorización y perfil | Corregir la sesión; la recuperación automática es limitada |
| 429 persistente | Retry-After y límites del proveedor | Reducir la carga y respetar la política del servicio |
| 502/503/504 persistente | Estado y plazos del gateway/proveedor | Corregir en el lado del servicio; después reanudar el mismo UUID |
| Cuerpo interrumpido | Bytes recibidos y esperados, categoría estática y presupuesto de intentos | Utilizar la recuperación limitada; conservar el job |
| ETag o Range incoherente | Compatibilidad real del endpoint con el modo paralelo | Cambiar a Single GET o corregir el servidor |
| Cabecera, longitud o SHA de PGMENC01 inválidos | Contenedor y bytes entregados por el servidor | Corregir el archivo o la transferencia antes de cambiar la clave |
| Fallo GCM tras un SHA válido | Clave, nonce, AAD y productor | Salir con L y corregir la clave o la fuente de datos; no ignorar la etiqueta |
| Bloom inválido después de GCM | Formato raw/GZip, cabecera interna, suma de comprobación y límites | Corregir el DAT; no utilizar HTML/JSON como cuerpo |
| Regla incompatible o digest inválido | Transformación, trim y columna seleccionada | Corregir el dataset o la regla y crear un job cuando sea necesario |
| Huella digital diferente al reanudar | Instantánea ofrecida frente a la fijada | Restaurar la original o crear otro job |
| Memoria bloqueada denegada | Límite del sistema, RAM residente y jobs pausados | Liberar referencias o ajustar la capacidad; no crear una alternativa en disco |
| El destino ya existe | Ruta principal o de exportación y posibles enlaces | Elegir un destino nuevo; no sobrescribir |
| Disco lleno o permisos insuficientes | Espacio para la instantánea, el parcial y el resultado | Corregir el almacenamiento y reanudar el checkpoint conservado |
| El job está en uso | Otra ejecución posee el bloqueo | Pausar o cerrar al propietario antes de reanudar o eliminar |

## Procedimiento seguro de recuperación

1. Pausa o espera a que el worker se detenga.
2. Registra el UUID, la fase, el estado HTTP, la hora y la categoría estática sin incluir secretos ni identificadores.
3. Consulta `pgm-data job status JOB_ID` y la ruta del resultado.
4. Corrige la causa; conserva la entrada, el checkpoint y la identidad del filtro.
5. Ejecuta `pgm-data job resume JOB_ID` o R en la TUI.
6. Confirma `COMPLETED`, comprueba `job checksum` y solo entonces utiliza la salida como completa.

No edites manualmente las referencias fijadas, los contadores ni los hashes para forzar la reanudación. No conviertas un fallo en un resultado negativo.

## Registros y diagnóstico local

`matching/events.log` registra eventos de ciclo de vida, fases y categorías sin valores de clave ni credenciales. `pgm-data doctor` es local: la presencia de configuración y una precarga verificada no demuestran la disponibilidad actual de la API.

Evita compartir `job status` o archivos de entrada sin revisarlos; pueden revelar rutas y metadatos del trabajo. Resume las pruebas con los campos mínimos necesarios. Usa el [glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ) para acordar los términos con el equipo responsable del productor.

## Archivos que se deben conservar

Conserva el directorio completo del job y sus checkpoints, las configuraciones externas y los resultados fuera del almacenamiento. En caso de reinstalación, consulta [Distribución para macOS](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Distribucion-macOS). La copia de seguridad no contiene el DAT ni la clave AES; la recuperación de un job después de un reinicio sigue dependiendo de la instantánea original.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
