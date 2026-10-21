# Resultados e integridad

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Resultados-e-integridade) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Results-and-integrity) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Resultados-e-integridad)**

Un job completo produce **una línea por registro de entrada**, en el mismo orden, incluidos los duplicados. La clave escrita es la original, aunque la consulta utilice trim o SHA-256.

```text
customer-000042: true
customer-000099: false
customer-000042: true
"key:with:separator": false
```

Los ejemplos muestran la sintaxis; no afirman la presencia de estas claves en una referencia.

## Interpretar el booleano

| Valor | Interpretación |
| --- | --- |
| `false` | Los sondeos excluyen la clave de la referencia, bajo las mismas reglas de representación |
| `true` | Todos los bits consultados están presentes; puede haber un falso positivo |

El DAT nativo declara un objetivo del 0,1% de falsos positivos. El lector del proveedor acepta un objetivo nominal hasta ese límite. Es una propiedad probabilística de diseño, no la tasa observada garantizada en cada archivo. Los positivos que requieran certeza necesitan validación en una fuente autorizada. El resultado describe la instantánea, no una base de datos en tiempo real.

El archivo no tiene cabecera. Las claves con dos puntos, barras invertidas, comillas, caracteres de control o espacios exteriores utilizan el escape de cadenas JSON antes de `: true|false`. Esto mantiene una línea física por registro, incluso para las claves procedentes de un CSV multilínea.

## Resultado principal y exportación

| Operación | Destino |
| --- | --- |
| New Job, `match`, `job create` | `./result-JOB_ID.txt`, fijado en el directorio de creación |
| `match --output FILE` | Archivo principal elegido |
| `match --output DIRECTORY` | Directorio existente con nombre generado por UUID |
| E o `job export` | Copia adicional; de forma predeterminada, en el directorio actual |
| Job histórico sin `output_path` | Ubicación interna original |

Jobs muestra la ruta **absoluta** del resultado. Reanudar desde otra carpeta no cambia el destino principal. Exportar al propio archivo principal verifica e informa del mismo archivo sin copiarlo.

La publicación final es atómica y no sobrescribe un destino existente, incluidos los enlaces simbólicos rotos. La copia entre sistemas de archivos utiliza un archivo temporal exclusivo en el destino. Los archivos parciales permanecen en el almacenamiento del job y no son resultados completos.

## Confirmar la integridad

```sh
pgm-data job status JOB_ID
pgm-data job checksum JOB_ID
pgm-data job export JOB_ID --output verified-copy.txt
```

Confirma `COMPLETED` y `SHA-256 MATCH`. `checksum` comprueba la entrada copiada y el resultado publicado; para los jobs incompletos, comprueba el parcial confirmado cuando corresponde. La exportación requiere un estado completo y una verificación válida.

Las sumas de comprobación detectan corrupción y cambios; no prueban la identidad del productor. El contenedor GCM autentica el DAT con la clave compartida. Un error de análisis, clave, suma de comprobación o E/S interrumpe el job; nunca se convierte en `false`.

Al eliminar el estado de un job, se conservan el resultado principal externo y sus exportaciones. Guarda estas salidas según tu política de retención: contienen las claves originales en texto, sin cifrado de la aplicación.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
