# Autenticación y secretos

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Autenticacao-e-segredos) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Authentication-and-secrets) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Autenticacion-y-secretos)**

La integración utiliza una URL de token y una URL de DAT. La URL de token recibe las solicitudes de obtención y renovación; el DAT utiliza autorización Bearer y entrega un cuerpo PGMENC01. No se realiza una solicitud HTTP por identificador en el flujo de comparación.

## Sesión interactiva y CLI

| Dato | Home / TUI | CLI explícita |
| --- | --- | --- |
| Client ID y URL | Metadatos de configuración | Metadatos de configuración |
| Client secret y refresh token | Memoria de la sesión; Home no accede al Keychain | `auth credentials` utiliza el Keychain en macOS |
| Access token | RAM | RAM del proceso |
| Bearer estático opcional | No sustituye el inicio de sesión de Home | `bloom token` utiliza una entrada oculta y el Keychain |
| Clave AES | Entrada enmascarada, memoria bloqueada de la sesión | Entrada oculta en cada proceso |

El client secret, el token y la clave AES no son argumentos, variables de entorno, campos de formulario multipart, contenido de la Wiki ni datos de un dataset. La clave AES nunca se guarda en Settings, en el Keychain ni en metadatos de jobs, ni se envía en solicitudes HTTP.

## Contrato de la URL de token

El cliente envía **POST con JSON**; no presupone un endpoint OAuth genérico con codificación de formulario. La integración debe aceptar este contrato:

| Campo | Obtención | Renovación |
| --- | --- | --- |
| `grant_type` | `client_credentials` | `refresh_token` |
| `client_id` | Identidad configurada | La misma identidad |
| `client_secret` | Secreto introducido en la solicitud de entrada | Secreto del perfil |
| `scope` | Se incluye si no está vacío | Se incluye si no está vacío |
| `refresh_token` | Ausente | Token de renovación disponible |

Una respuesta aceptada requiere un estado HTTP de éxito, JSON válido, un `access_token` utilizable, `token_type` igual a `Bearer` sin distinguir mayúsculas y minúsculas y un `expires_in` entero entre 1 y 604.800 segundos. `refresh_token` es opcional y puede rotar. El cuerpo está limitado a 64 KiB. Un HTTP 2xx por sí solo no autentica.

## Renovación y vinculación

- La expiración inicia la renovación en el mismo endpoint.
- Un DAT 401 permite una recuperación de autenticación en la solicitud inicial.
- `invalid_grant` admite un intento de obtención mediante client credentials.
- Sign out con **L** cierra la sesión local sin solicitar la revocación ni eliminar jobs.
- Los cambios de perfil invalidan los secretos y la precarga residentes; no copian credenciales automáticamente entre destinos.

El perfil vincula las credenciales y las descargas con el almacenamiento, la DAT URL, la token URL, el client ID y el ámbito. No proporciones un destino de refresh diferente: el cliente no dispone de ese contrato.

## Clave del DAT

Usa Base64 estándar con padding que decodifique exactamente **32 bytes**. Es la clave AES en bruto, sin derivación mediante contraseña. El inicio de sesión valida la sintaxis; solo la autenticación GCM del DAT confirma que la clave corresponde a la referencia.

Una clave incorrecta requiere salir e iniciar sesión de nuevo con la clave correcta. Los fallos de cabecera, longitud o SHA son problemas del contenedor o de la transferencia y se deben corregir antes de atribuir el fallo a la clave. Consulta [Contrato PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01).

## Límites de protección

Los mapeos del DAT y de la clave controlados por la aplicación se bloquean en memoria y se ponen a cero al liberarlos normalmente. No todos los búferes internos de las bibliotecas están bloqueados. Las entradas, las copias de jobs y las exportaciones mantienen los identificadores originales en disco y la aplicación no los cifra. Protege el almacenamiento según la sensibilidad de los datos.

**Implementación:** [autenticación de la comparación](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/auth.rs), [clave y contenedor](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
