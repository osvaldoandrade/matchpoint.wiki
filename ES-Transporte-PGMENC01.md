# Contrato de transporte PGMENC01

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01)**

El DAT entregado a la aplicación es un contenedor autenticado **AES-256-GCM**. Todos los enteros son sin signo en **big-endian**. El payload sin cifrar es un DAT nativo o del proveedor, raw/GZip según su formato.

## Estructura del cuerpo HTTP

```text
header[32] || nonce[12] || ciphertext[N] || GCM_tag[16] || SHA256_trailer[32]
tamaño total = N + 92
```

| Desplazamiento | Bytes | Contenido |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMENC01` |
| 8 | 4 | Versión = 1 |
| 12 | 4 | Algoritmo = 1, AES-256-GCM |
| 16 | 8 | Longitud `N` del DAT serializado sin cifrar |
| 24 | 8 | Reservados a cero |
| 32 | 12 | Nonce/IV |
| 44 | N | Texto cifrado |
| `44 + N` | 16 | Etiqueta GCM |
| `60 + N` | 32 | SHA-256 de todos los bytes anteriores |

La cabecera completa `body[0..32]` es el **AAD**. El nonce debe ser único en cada cifrado con la misma clave.

## Orden obligatorio de validación

1. Exigir al menos 92 bytes y validar el identificador mágico, la versión, el algoritmo y los ceros reservados.
2. Validar, sin desbordamiento, que `N + 92` sea igual al tamaño del cuerpo.
3. Comparar `SHA256(body[0..len-32])` con el tráiler `body[len-32..len]`.
4. Abrir GCM con una clave de 32 bytes, nonce `body[32..44]`, texto cifrado/etiqueta `body[44..len-32]` y **AAD exacto `body[0..32]`**.
5. Solo después autenticar la disposición interna, descomprimir cuando corresponda y validar la suma de comprobación y los límites del Bloom.

El SHA-256 del archivo completo es diferente del tráiler y no sustituye GCM. Un atacante que recalcule el SHA público aún debe superar la autenticación GCM.

## Clave y fallos

La clave introducida utiliza Base64 estándar con padding y representa exactamente 32 bytes, normalmente 44 caracteres. El **cuerpo HTTP es binario**, no Base64. No hay derivación de contraseña, CBC, selección automática de algoritmo, nonce o etiqueta de tamaño variable ni alternativa con AAD vacío o sin cabecera.

Una clave, cabecera, tamaño, SHA, nonce, texto cifrado o etiqueta incorrectos interrumpen la carga. Una sesión cifrada no acepta una respuesta sin cifrar como alternativa. La clave permanece local y nunca forma parte de una solicitud HTTP, de Settings ni de un job.

La huella digital utilizada en la reanudación es el digest del Bloom verificado, **no** el tráiler PGMENC01 ni el hash de todo el texto cifrado. Dos contenedores con nonces diferentes pueden representar la misma referencia lógica.

## Interoperabilidad

Consulta los [vectores sintéticos independientes](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/aes-gcm-vectors.json) y el [generador Python](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/generate_encrypted_vectors.py). El vector vacío solo valida la estructura de enmarcado autenticada y no es un Bloom válido. Las claves públicas de prueba no son credenciales operativas.

**Implementación:** [validación y apertura GCM](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
