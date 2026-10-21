# Producir y servir un DAT

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Producao-de-DAT) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Producing-DAT-files) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Produccion-de-DAT)**

El productor define la referencia; el consumidor debe utilizar la misma selección, representación y transformación de la clave. El builder proporcionado genera el formato **nativo PGMBLOOM v1** en GZip. No reescribe instantáneas del formato del proveedor.

## Generar y verificar el formato nativo

```sh
pgm-data bloom build --input members.csv --key member_id \
  --transform sha256 --output native.dat
pgm-data bloom inspect native.dat
```

También se puede utilizar Parquet. El builder utiliza los valores predeterminados de las reglas nativas; indica explícitamente las reglas compartidas. Dimensiona con margen para el objetivo declarado del 0,1%, un mínimo de 4.096 bits y entre 1 y 32 sondeos, y rechaza el exceso de capacidad.

`build` e `inspect` trabajan con archivos locales **sin contenedor cifrado**. No existe un subcomando de cifrado en la CLI actual. El productor externo debe envolver los bytes completos del DAT en [PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01) para las descargas de la aplicación.

## Responsabilidades de la integración

| Elemento | Requisito |
| --- | --- |
| Codificación | Identificadores UTF-8 o representación acordada; sin normalización implícita |
| Reglas | Columna, trim y transformación iguales en el productor y el consumidor |
| Formato | [Nativo](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-nativo) o [Proveedor v1](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-proveedor), con cabeceras y sumas de comprobación correctas |
| Cifrado | AES-256-GCM; cabecera completa como AAD; nonce único por clave |
| Transporte | HTTPS, cuerpo binario, sin redirecciones ni Content-Encoding automático |
| Autorización | Contrato de token JSON y Bearer aceptados por el cliente |
| Versionado | Instantánea y huella digital estables durante una descarga y disponibles para la reanudación |
| Range opcional | ETag fuerte y respuestas 206 exactas; requerido solo para el modo paralelo o la recuperación segura |

Comparte la clave AES mediante un canal apropiado fuera de la Wiki. El cliente nunca la envía en la descarga. Un nuevo nonce GCM puede generar otro texto cifrado del mismo Bloom; la identidad del job es la huella digital del **Bloom verificado sin cifrado**, no el SHA del archivo cifrado completo.

## Validar antes de poner a disposición

1. Genera vectores independientes para la cabecera, el hash y los sondeos.
2. Comprueba el DAT local con `bloom inspect` y compara los parámetros y la huella digital.
3. Comprueba el contenedor, el AAD y el SHA externo con una implementación independiente.
4. Prueba una integración controlada con claves sintéticas conocidas y controles negativos.
5. Valida los límites reales de tamaño y memoria y la política de instantáneas para la reanudación.

No publiques bits reales de la referencia, identificadores, credenciales ni claves en el repositorio. Los [fixtures del proyecto](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Fixtures-y-contratos-de-prueba) son sintéticos y sirven para la interoperabilidad, no para el uso operativo.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
