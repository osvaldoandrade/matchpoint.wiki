# Referencia de la CLI

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Referencia-CLI) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-CLI-reference) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Referencia-CLI)**

El ejecutable es `pgm-data`. Cada comando acepta `--help`; `-h` muestra la ayuda breve y `--help` incluye los ejemplos disponibles.

## Comandos principales

| Comando | Resultado |
| --- | --- |
| `pgm-data tui` | Abre Home y la sesión interactiva |
| `pgm-data doctor` | Muestra la configuración local de la fuente de datos, los jobs y la precarga en RAM |
| `pgm-data manual` | Manual en texto, adecuado para una tubería |
| `pgm-data manual --roff` | Manual en formato Unix man |
| `pgm-data --version` | Versión del ejecutable |
| `pgm-data match --input FILE` | Prepara y ejecuta un job persistente |

Sin subcomando, la TUI se abre cuando stdout es un terminal; sin terminal, el programa termina con código 2. `manual` funciona sin abrir el almacenamiento ni el Keychain.

## Configuración y autenticación

```sh
pgm-data bloom configure --token-url https://auth.example.com/token \
  --dat-url https://data.example.com/filter.dat \
  --client-id YOUR_CLIENT_ID --scope reference.read --oauth
pgm-data auth credentials
pgm-data auth get-token
pgm-data auth refresh-token
pgm-data bloom download
```

`bloom configure` acepta `--dat-url` (`--url` es un alias), `--token-url`, `--client-id`, `--scope`, `--oauth [true|false]` y `--allow-http-loopback [true|false]`. Las opciones omitidas conservan el valor guardado. La antigua `--reset-token-url` solo se acepta cuando coincide con la URL común del token; se rechaza una URL de renovación independiente.

`auth credentials` solicita el client secret y un refresh token opcional mediante entradas ocultas. `bloom token` configura un bearer estático mediante una entrada oculta. No hay flags para tokens, secretos ni la clave AES. Los comandos que descargan o consumen un DAT solicitan la clave AES en un terminal interactivo en cada proceso.

## Comparación y reglas

```sh
pgm-data match --input customers.csv --key customer_id \
  --transform sha256 --threads 8 --output results.txt
pgm-data match --input events.parquet --key device_id --transform sha256
pgm-data match --input keys.csv --key '#2' --headers false --delimiter ';'
```

| Opción | Valores y comportamiento |
| --- | --- |
| `--input FILE` | CSV o Parquet; obligatorio |
| `--output FILE_OR_DIRECTORY` | Destino principal; valor predeterminado `./result-JOB_ID.txt` |
| `--key NAME` | Nombre exacto de la columna o índice de base 1, como `'#2'`; alias `--key-column` |
| `--headers true\|false` | Presencia de cabecera CSV |
| `--delimiter CHAR\|tab` | Separador ASCII CSV |
| `--transform none\|sha256\|sha256-raw` | Representación para la consulta |
| `--trim true\|false` | Eliminar espacios exteriores solo para la consulta |
| `--threads N` | 1–256 workers; utiliza el valor predeterminado guardado si se omite |

Las reglas omitidas en `match` y `job create` utilizan los valores predeterminados guardados. Para el productor `bloom build`, se utilizan los valores predeterminados nativos. Protege `'#2'` con comillas en el shell.

## Jobs

```sh
pgm-data job create --input customers.csv --key customer_id --transform sha256
pgm-data job list
pgm-data job status JOB_ID
pgm-data job run JOB_ID --threads 4
pgm-data job resume JOB_ID --threads 8
pgm-data job threads JOB_ID --threads 2
pgm-data job checksum JOB_ID
pgm-data job export JOB_ID --output exported-results.txt
pgm-data job delete JOB_ID --yes
```

`run` y `resume` tienen el mismo comportamiento. Los jobs se pueden seleccionar por UUID o por un prefijo sin ambigüedad. `create` fija el destino en el directorio de creación; no dispone de `--output`. `match --output` permite elegir el destino principal. `job export` crea una copia adicional y, de forma predeterminada, utiliza el directorio actual. La CLI pausa con **Ctrl+C**; no hay un subcomando `job pause` en la interfaz actual.

## Productor e inspección

```sh
pgm-data bloom build --input members.csv --key member_id \
  --transform sha256 --output native.dat
pgm-data bloom inspect native.dat --max-memory-mib 512
```

Son operaciones sobre archivos locales sin cifrado. `inspect` muestra JSON que incluye `wire_format`, parámetros y la huella digital. No descifra PGMENC01.

## Salidas y códigos

| Código | Significado |
| --- | --- |
| 0 | Comando completado; una pausa ordenada también puede devolver 0 |
| 1 | Error de ejecución |
| 2 | Error de argumentos de Clap o inicio interactivo sin terminal |

Para confirmar que el procesamiento se ha completado, consulta `job status` y exige `state = COMPLETED`; el código 0 por sí solo no basta. Las líneas de la comparación se guardan en el archivo de resultados, no en stdout.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
