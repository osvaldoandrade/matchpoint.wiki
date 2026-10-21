# Contrato PGMBLOOM nativo v1

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-nativo) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Native-DAT-format) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-nativo)**

Un DAT nativo contiene un único miembro GZip simple, sin filename/comment/extra opcionales. La descompresión produce exactamente una cabecera de **128 bytes** y el array de bits. Los enteros son sin signo en **little-endian**; el FPP es IEEE-754 f64 little-endian.

| Desplazamiento | Bytes | Contenido |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMBLOOM` |
| 8 | 2 | Versión = 1 |
| 10 | 2 | Tamaño de la cabecera = 128 |
| 12 | 4 | Algoritmo de hash = 1 |
| 16 | 8 | Bits `m`: positivo y múltiplo de 64 |
| 24 | 4 | Sondeos `k`: 1–32 |
| 28 | 4 | Transformación: 0 UTF-8, 1 SHA-256 hex, 2 SHA-256 raw |
| 32 | 8 | Capacidad esperada positiva |
| 40 | 8 | Insertados, hasta la capacidad; los duplicados se cuentan de forma conservadora |
| 48 | 8 | Objetivo FPP; valor predeterminado 0,001 |
| 56 | 16 | Semilla |
| 72 | 8 | Bytes del payload = `m / 8` |
| 80 | 32 | SHA-256 de `header[0..80] + header[112..128] + payload` |
| 112 | 4 | Flags: bit 0 = trim; los demás a cero |
| 116 | 12 | Reservados a cero |

## Algoritmo de consulta

```text
digest = SHA256(ASCII("PGMBLOOM/v1") || seed[16] || clave_transformada)
h1 = uint64_le(digest[0..8])
h2 = uint64_le(digest[8..16]) OR 1
para i de 0 a k-1:
    bit = (h1 + i*h2) mod m
    consultar payload[bit/8] & (1 << (bit mod 8))
```

La suma es exacta, **sin desbordamiento modular de u64**; u128 es suficiente. Los bits son LSB-first. La clave solo es un posible miembro cuando todos los bits consultados están activados.

## Dimensionamiento y validación

El builder parte de `m = ceil(-n ln(p) / ln(2)^2)`, redondea a un múltiplo de 64, utiliza `p=0,0008` para dimensionar frente al objetivo declarado `0,001`, un mínimo de 4.096 bits y un `k` óptimo redondeado entre 1 y 32. Los parámetros deben respetar el límite de FPP estimado y la capacidad.

La semilla de producción utiliza 16 bytes aleatorios. La transformación y el trim están en la cabecera y deben coincidir con la regla del consumidor. Se validan la versión, el algoritmo, los flags, el tamaño, el CRC GZip, la suma de comprobación y la memoria; los bytes adicionales o los contenedores desconocidos son errores.

Esta disposición es diferente de la [cabecera de 64 bytes del proveedor](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-proveedor), aunque ambas comienzan con `PGMBLOOM`. El cliente detecta explícitamente la disposición y no convierte una en otra.

**Implementación:** [formato nativo y builder](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/format.rs), [reglas](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/rules.rs).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
