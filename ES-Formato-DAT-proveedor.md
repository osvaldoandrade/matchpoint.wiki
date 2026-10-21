# Contrato PGMBLOOM de proveedor v1

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-provedor) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Provider-DAT-format) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-proveedor)**

Formato de lectura independiente del [nativo](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-nativo). El contenido sin cifrar es raw o un miembro GZip simple, con **cabecera de 64 bytes**, array de bits y tráiler SHA-256 de 32 bytes. Los enteros y el f64 son **big-endian**.

| Desplazamiento | Bytes | Contenido |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMBLOOM` |
| 8 | 4 | Versión = 1 |
| 12 | 4 | Algoritmo digest-probe = 1 |
| 16 | 4 | `k`, de 1 a 32 |
| 20 | 4 | Reservado a cero |
| 24 | 8 | `m` bits: positivo y múltiplo de 8 |
| 32 | 8 | Capacidad positiva |
| 40 | 8 | Insertados, hasta la capacidad |
| 48 | 8 | FPP nominal finito: `0 < p <= 0,001` |
| 56 | 8 | Reservado a cero |
| 64 | `m/8` | Array de bits LSB-first |
| `64 + m/8` | 32 | `SHA256(header + bits)` |

## Digest y sondeos

La consulta utiliza un digest SHA-256 de 32 bytes. Para una entrada original, selecciona SHA-256. Para una entrada que ya contiene hashes, selecciona None y proporciona exactamente 64 caracteres ASCII hexadecimales; las letras mayúsculas y minúsculas se decodifican en los mismos bytes.

```text
h1 = uint64_be(digest[0..8])
h2 = uint64_be(digest[8..16]) OR 1
para i de 0 a k-1:
    bit = ((h1 + i*h2) mod 2^64) mod m
    consultar payload[bit/8] & (1 << (bit mod 8))
```

El **desbordamiento modular sin signo de 64 bits es obligatorio**. No utilices el hash con semilla y dominio ni la suma u128 del formato nativo. No vuelvas a aplicar un hash al texto hexadecimal existente. Un digest inválido o una clave normalizada vacía es un error, no `false`.

## Identidad y rechazo

El tráiler verificado identifica la cabecera y el payload decodificados y es la huella digital fijada en el job. Los cambios de cifrado o de compresión no sustituyen esta identidad por un hash del texto cifrado.

Los parámetros se comprueban antes de la asignación de memoria y deben caber en el presupuesto. La validación admite hasta un 1% de diferencia relativa entre el FPP estimado de diseño y el nominal debido al redondeo de `k`, manteniendo el techo absoluto de 0,001. Los tamaños incoherentes, las versiones, algoritmos o valores reservados desconocidos, el GZip adicional y las sumas de comprobación inválidas abortan la operación.

La instantánea es inmutable: el codificador nativo no inserta ni reescribe sus bits. La API de consulta puede fallar (`Result<bool, Error>`), y los jobs propagan los errores antes de publicar una salida completa.

**Implementación:** [lector y consultas](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/format/provider.rs), [vectores independientes](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/provider-v1-vectors.json).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
