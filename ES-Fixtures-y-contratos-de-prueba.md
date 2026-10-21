# Fixtures y contratos de prueba

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Fixtures-e-contratos-de-teste) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Fixtures-and-test-contracts) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Fixtures-y-contratos-de-prueba)**

Los vectores del repositorio son pequeños y sintéticos. Verifican la interoperabilidad de bytes y el rechazo de errores sin cargar una referencia operativa ni identificar a personas reales.

## Vectores nativos

En `tests/fixtures/bloom/`, los archivos `python-v1-0.dat`, `python-v1-1.dat` y `python-v1-2.dat` se generaron de forma independiente con la biblioteca estándar de Python (`hashlib`, `struct`, `gzip`). Representan identity, SHA-256 hex y SHA-256 raw.

Parámetros: semilla `00..0f`, 4.096 bits, 16 sondeos, capacidad 4, insertados 4, objetivo 0,001, sin normalización. Claves sintéticas: `00012345678`, `partner-abc`, `a:b` y `ç`. Los casos comprueban ceros iniciales, separadores y UTF-8.

## Vectores de proveedor

`provider-v1.dat` y `provider-v1.dat.gz` representan los mismos digests sintéticos. Parámetros: 19.176 bits (alineados a bytes, no múltiplo de 64), 13 sondeos, capacidad 1.000, insertados 4 y FPP nominal 0,0001.

El [archivo de vectores](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/provider-v1-vectors.json) registra los digests, las posiciones de los sondeos y los controles negativos. La generación utiliza la cabecera `>8sIIIIQQQdQ`, bits LSB-first, h1/h2 big-endian y desbordamiento modular u64. Ningún bit de un proveedor real forma parte de estos archivos.

## Vectores PGMENC01

`aes-gcm-vectors.json` y `*-gcm*.enc` se producen con AESGCM de Python `cryptography` más `struct/hashlib`, independientemente del lector Rust. La cabecera completa es AAD, el nonce comienza en el desplazamiento 32 y el SHA externo cierra el contenedor. Los hashes del tráiler y del archivo completo se registran por separado.

```sh
python3 tests/fixtures/bloom/generate_encrypted_vectors.py
```

`cryptography` solo es necesario para regenerar estos vectores. Revisa cualquier cambio de bytes y metadatos conjuntamente. Las claves y los nonces públicos de las fixtures nunca deben utilizarse en producción. El contenedor vacío verifica el enmarcado y la autenticación, no un Bloom utilizable.

## Datasets grandes locales

Los archivos de `test-data/` son artefactos locales ignorados por Git. Una fixture sintética de referencia utiliza un millón de SHA-256 hexadecimales en minúsculas de identificadores distintos de 11 dígitos, sin puntuación, sal ni salto de línea en el valor al que se aplica el hash; su CSV tiene la cabecera `cpf_sha256`. Para este tipo de columna que ya contiene hashes, usa `none` al consultar el DAT de proveedor y evita aplicar el hash dos veces.

Estos archivos grandes no son una dependencia de la suite normal. Para una fixture local nueva, registra la semilla y el algoritmo, el recuento, la codificación, la suma de comprobación y la validación independiente, sin incorporar datos de personas ni contenido operativo al repositorio.

## Contrato simulado de la biblioteca histórica

`ContractMode::SimulatedFixtureV1` se aplica exclusivamente al adaptador de pruebas de loopback de la biblioteca. No es el contrato de comparación de la CLI actual.

| Solicitud/respuesta | Regla de la fixture |
| --- | --- |
| Token | POST JSON a `/oauth/token`; respuesta Bearer con expiración |
| Intención sintética | POST JSON a `/v1/intent`, campo `cpf` de prueba |
| Idempotencia opcional | Cabecera `Idempotency-Key` con `job_id:row_id`, sin identificador |
| Pruebas de la respuesta | `fixture_version = 1`, `disposition = closed`, `request_id` y `customer_evidence` opcional |
| Pruebas sobre el cliente | `customer` / `not_customer` / nulo; solo las pruebas explícitas determinan el booleano |

Las respuestas fuera de este contrato no inventan un éxito de negocio. La ejecución depende de loopback, del modo de prueba y de un contrato explícito. Consulta el [simulador](https://github.com/osvaldoandrade/matchpoint/blob/main/src/sim.rs), los [contratos de dominio](https://github.com/osvaldoandrade/matchpoint/blob/main/src/domain/mod.rs) y el [pipeline de prueba](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/pipeline.rs).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
