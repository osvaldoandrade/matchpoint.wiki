# Descargas, límites y reintentos

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Downloads-e-retries) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Downloads-and-retries) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Descargas-y-reintentos)**

La descarga obtiene una referencia binaria para el job; la comparación de los identificadores solo comienza después de la autenticación y la validación completa. Las transferencias de DAT utilizan **HTTP/1.1 con TLS verificado**. El cliente de OAuth mantiene su propia configuración.

## Elegir el modo

| Modo | Uso | Requisito del servidor |
| --- | --- | --- |
| Single GET | Predeterminado; una respuesta en streaming | Cuerpo binario completo del DAT |
| Parallel GET | Partes en un número limitado de conexiones | Range preciso, tamaño conocido y ETag fuerte |
| Multipart POST | Endpoint que requiere metadatos de formulario | Contrato multipart explícito |

Elige en **Settings → API → Download request**. El paralelismo HTTP y los hilos de comparación son configuraciones independientes.

### Parallel GET

La primera solicitud sondea `Range: bytes=0-0`. Una respuesta 206 debe tener un `Content-Range` exacto, un total limitado y un ETag fuerte. Cada parte envía `Range` e `If-Match` y debe devolver los mismos ETag/total, el rango exacto y la cantidad exacta de bytes.

Si el **sondeo inicial** devuelve 200, el cliente consume esa misma respuesta como un flujo único, sin un GET adicional. Una parte posterior con 200, un ETag ausente o débil, o una versión o rango incoherentes aborta la operación. Usa Single GET cuando no se admita el contrato de Range exigido.

### Multipart POST

`download_form` recibe un objeto JSON de valores de cadena, por ejemplo:

```json
{"format":"dat","compression":"gzip"}
```

Hasta 16 campos y 4.096 bytes combinados; nombres de 1–64 bytes con letras, números, `_`, `.` y `-`; valores de hasta 2.048 bytes sin caracteres de control. Son metadatos persistidos, **no secretos**. No hay archivos binarios en el formulario; la autorización va en la cabecera. El cliente genera el boundary y el `Content-Type`.

POST no es un modo paralelo y no repite automáticamente un cuerpo interrumpido o un error transitorio. La recuperación inicial de 401 tiene un límite independiente.

## Presupuesto de tiempo e intentos

| Límite | Valor predeterminado | Cobertura |
| --- | --- | --- |
| Conexión | 10 s | Establecimiento de la conexión |
| OAuth | 60 s | Solicitud del token |
| DAT total | 600 s | Solicitudes, partes, esperas entre reintentos, recuperación de 401 y lectura del cuerpo |
| Body idle | 60 s | Espera del siguiente bloque del cuerpo |
| GET retries | 2 | Presupuesto global del DAT, compartido por todas las partes |

El tiempo total del DAT comienza después de la obtención inicial del token del job y no incluye el descifrado o la decodificación en memoria posteriores a la transferencia. Body idle no limita la espera de las cabeceras. Las configuraciones antiguas sin un plazo DAT explícito utilizan al menos 600 s y conservan un timeout antiguo mayor.

Los GET 429/502/503/504, las interrupciones y la inactividad del cuerpo comparten el mismo presupuesto con backoff exponencial y jitter. Un error en cada parte no multiplica el número de reintentos. Se respeta un `Retry-After` entero de hasta 30 s; los valores mayores, las fechas o las instrucciones inválidas finalizan el intento en lugar de adelantar un reintento prohibido.

## Recuperar un cuerpo interrumpido

Con un ETag fuerte y un total conocido, el cliente mantiene el prefijo en RAM bloqueada y solicita solo el sufijo mediante Range/If-Match. La respuesta debe repetir la versión, el rango, el total y el recuento. Sin un validador seguro, el prefijo se pone a cero antes de reiniciar el GET completo. Un 200 en la recuperación de un flujo único sustituye el prefijo; las partes paralelas siguen requiriendo un 206 exacto.

La coherencia de cabeceras y cuerpo no sustituye AES-GCM ni las sumas de comprobación. Se rechazan las redirecciones y el `Content-Encoding` transparente: sirve el GZip del DAT como bytes binarios, sin recompresión HTTP intermedia.

## Tras agotar los intentos

El job preparado sigue disponible mediante **R** o `job resume`. HTTP 504 es una respuesta del gateway; ampliar el timeout local no modifica el plazo del servidor. Una caída de velocidad o un reset del flujo por sí solos no demuestran una limitación de tasa. Usa el estado 429, Retry-After y las pruebas del proveedor para llegar a esa conclusión.

Consulta [Diagnóstico operativo](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Operacion-y-diagnostico).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
