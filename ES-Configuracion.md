# Configuración

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Configuracao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Configuration) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Configuracion)**

Los endpoints comienzan vacíos y se configuran externamente. Las preferencias de comparación se guardan en `matching/settings.json` dentro del directorio de datos. Usa la TUI o `bloom configure`; evita editar archivos mientras haya trabajo activo.

## Pestaña API

| Campo / clave JSON | Valor predeterminado | Límites o regla |
| --- | --- | --- |
| DAT URL / `dat_url` | vacío | HTTPS; sin credenciales, consulta ni fragmento |
| Token URL / `token_url` | vacío | Común a la obtención y la renovación |
| Client ID / `client_id` | vacío | Hasta 256 bytes; sin caracteres de control ni espacios exteriores |
| Scope / `scope` | vacío | Opcional; hasta 2.048 bytes |
| OAuth / `oauth` | `false` | Home utiliza el flujo autenticado |
| Bearer / `bearer` | `false` | Configurado mediante la entrada de `bloom token` |
| Download MiB / `max_download_mib` | 256 | 1–4.096 MiB |
| Decoded MiB / `max_memory_mib` | 512 | 1–4.096 MiB; presupuesto de filtros residentes |
| OAuth deadline / `timeout_seconds` | 60 | 1–3.600 s |
| DAT deadline / `download_timeout_seconds` | 600 | 1–3.600 s |
| Body idle / `download_idle_seconds` | 60 | 1–3.600 s |
| Download request / `download_mode` | `single` | `single`, `parallel`, `multipart` |
| Range part MiB / `download_part_mib` | 16 | 1–128 MiB |
| Parallel requests / `download_parallelism` | 4 | 1–16 |
| GET retries / `download_retries` | 2 | 0–5, compartidos por todo el DAT |
| Form fields / `download_form` | `{}` | Hasta 16 campos no secretos; 4.096 bytes en total |
| Loopback / `allow_http_loopback` | `false` | HTTP solo en hosts de loopback para pruebas |

El límite de descarga cuenta el cuerpo transferido; la memoria máxima del filtro no equivale al pico total del proceso. Lee [Memoria y paralelismo](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Memoria-y-paralelismo).

En Settings, **Tab** recorre los campos y desplaza la vista, las flechas o **Space** cambian los selectores y **Ctrl+S** guarda. Los cambios del DAT, el ámbito, el modo de descarga o los campos de formulario requieren iniciar sesión de nuevo. El Client ID, el secret, la token URL y la clave AES de la sesión se cambian saliendo con **L** y entrando de nuevo en Home.

## Pestaña Rules

| Campo | Valor predeterminado | Regla |
| --- | --- | --- |
| Columna / `rule.column` | `#1` | Nombre exacto o índice de base 1 |
| Cabecera / `rule.headers` | `true` | CSV |
| Delimitador / `rule.delimiter` | coma | Un carácter ASCII, o tab en la CLI |
| Transformación / `rule.transform` | `none` | `none`, `sha256`, `sha256-raw` |
| Trim / `rule.trim` | `false` | Afecta a la consulta; la salida conserva la clave original |
| Checkpoint / `checkpoint_rows` | 100.000 | 1–1.000.000 de líneas |
| Threads / `threads` | CPU disponibles, máximo 32 | 1–256 |

Los nuevos jobs copian las reglas. Los jobs existentes conservan su regla y su huella digital; los hilos se pueden cambiar cuando el job está detenido.

## Secrets y Appearance

**Secrets** muestra el estado de la sesión/token y **Renew token**. No es un editor del client secret ni de la clave AES. **Appearance** controla la presentación; consulta [Interfaz del terminal](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Interfaz-de-terminal). Ninguna de estas preferencias debe contener secretos en texto libre.

## Compatibilidad de archivos

`url` se sigue aceptando como alias de lectura de `dat_url`. El antiguo `reset_token_url` se lee, pero no se utiliza para enviar credenciales y se omite al guardar. Los perfiles antiguos con destinos diferentes para token y refresh requieren iniciar sesión de nuevo. Se rechazan los campos desconocidos en `settings.json`.

**Implementación:** [Settings](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/mod.rs), [validación de URL](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/source.rs).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
