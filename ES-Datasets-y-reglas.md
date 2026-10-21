# Datasets y reglas de comparación

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Datasets-e-regras) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Datasets-and-rules) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Datasets-y-reglas)**

El dominio del identificador es libre: clientes, dispositivos, productos, cuentas o eventos. Selecciona una columna y reproduce exactamente la representación utilizada por el productor de la referencia.

## Formatos admitidos

| Formato | Selección de la clave | Observaciones |
| --- | --- | --- |
| CSV | Nombre exacto de la cabecera o `#N` de base 1 | La cabecera, el delimitador y el trim son explícitos |
| CSV sin cabecera | `#N` | Usa `--headers false` |
| Parquet | Nombre exacto o `#N` de columna de primer nivel | Cadenas UTF-8 o enteros con representación decimal |

El lector de Parquet proyecta solo la columna seleccionada en lotes de hasta 8.192 líneas. Admite uncompressed, Snappy, GZip, LZ4, Zstd y Brotli. Se rechazan los nulos, los números de coma flotante y las claves anidadas. Usa cadenas cuando los ceros a la izquierda formen parte de la identidad.

El analizador CSV respeta las comillas, los escapes y los campos multilínea. No divide el archivo en líneas en bruto para paralelizarlo. Una clave vacía, una columna ausente, una cabecera seleccionada duplicada o un CSV inválido interrumpen la operación. Las claves deben tener entre 1 y 4.096 bytes UTF-8.

## Elegir la transformación

| Referencia | Entrada | Transformación |
| --- | --- | --- |
| Nativa | Bytes UTF-8 utilizados sin hash | `none`, si el DAT se produjo así |
| Nativa | Identificadores que se transformarán en SHA-256 hexadecimal | `sha256`, igual que el productor |
| Nativa | Identificadores que se transformarán en un digest binario | `sha256-raw`, igual que el productor |
| Proveedor v1 | Identificadores originales | `sha256` o `sha256-raw` |
| Proveedor v1 | Digest SHA-256 ya representado en 64 caracteres hexadecimales | `none` |

Para el DAT nativo, el hexadecimal y el digest binario son representaciones diferentes. Para el DAT del proveedor, la consulta utiliza los 32 bytes del digest; el texto hexadecimal existente se decodifica directamente. No apliques SHA-256 por segunda vez a una columna que ya contiene hashes.

`--trim true` elimina los espacios Unicode exteriores **solo para la consulta**. No se elimina automáticamente la puntuación, no se cambian las mayúsculas y minúsculas ni se convierten numéricamente las cadenas. El resultado conserva la clave original. Un DAT nativo incorpora transform/trim y rechaza las reglas incompatibles.

## Ejemplos

```sh
pgm-data match --input customers.csv --key customer_id --transform sha256
pgm-data match --input hashes.csv --key customer_sha256 --transform none
pgm-data match --input events.parquet --key device_id --transform sha256 --threads 8
pgm-data match --input legacy.csv --key '#2' --headers false --delimiter ';'
pgm-data match --input keys.tsv --key identifier --delimiter tab --trim true
```

Los comandos de comparación solicitan la clave AES mediante una entrada oculta y utilizan la fuente de datos configurada previamente. Para claves compuestas, genera primero una columna de cadenas determinista y acuerda con el productor el orden, el separador, la codificación y el escape.

## Preparación e identidad

El job copia la entrada a su almacenamiento y registra SHA-256, la regla y el recuento. Una reanudación valida la copia y la regla fijadas. Cambiar el archivo original después de la preparación no modifica la copia del job. Reserva espacio para el dataset original, la copia interna y el resultado.

Consulta [Resultados e integridad](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Resultados-e-integridad) y [Producción de DAT](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Produccion-de-DAT).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
