# Primeros pasos

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Primeiros-passos) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Getting-started) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Primeros-pasos)**

Al completar esta guía, habrás validado la instalación y sabrás ejecutar un job completo. El instalador proporciona el comando `matchpoint`; el nombre `pgm-data` sigue disponible para los mismos comandos.

## 1. Valida la instalación sin acceder a servicios

Sigue [Instalación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Instalacion) y confirma:

```sh
matchpoint --version
matchpoint --help
```

Crea un pequeño dataset sintético para aprender a seleccionar la clave:

```sh
mkdir matchpoint-demo
cd matchpoint-demo
cat > customers.csv <<'CSV'
customer_id,segment
customer-000042,retail
customer-000099,business
customer-000042,retail
CSV
```

Puedes validar el productor local sin credenciales:

```sh
pgm-data bloom build --input customers.csv --key customer_id \
  --transform sha256 --output reference.dat
pgm-data bloom inspect reference.dat
```

`build` genera un DAT nativo binario sin cifrado; `inspect` verifica ese archivo local y muestra metadatos en JSON. Su consumo por la aplicación requiere la integración descrita a continuación. No dirijas la descarga cifrada a este archivo sin el contenedor [PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01).

## 2. Reúne los datos de la integración

Solicita al responsable de la referencia: URL HTTPS del token, URL HTTPS del DAT, client ID, client secret, ámbito cuando sea necesario y la clave AES-256 en Base64. Confirma también si las claves de referencia se transformaron con SHA-256 y qué reglas de espacios y codificación se utilizaron.

Las URL de los ejemplos utilizan `example.com`; sustitúyelas por las URL aprobadas de tu integración. Introduce los secretos únicamente en los campos enmascarados o en las solicitudes de entrada oculta.

## 3. Abre y configura la interfaz

```sh
matchpoint tui
```

1. En Home, pulsa **F2**, abre **Settings → API**, rellena **DAT URL** y guarda con **Ctrl+S**.
2. Vuelve a Home y rellena **Client ID**, **Client secret**, **Token URL** y **DAT key**. La clave debe usar Base64 estándar con padding y representar exactamente 32 bytes.
3. Usa **Sign in**. Un token válido desbloquea el espacio de trabajo. La autenticidad de la clave AES se comprobará al abrir el primer DAT.
4. Pulsa **N**. Introduce `customers.csv`, la clave `customer_id`, la transformación correspondiente a la referencia y el número de hilos.
5. Pulsa **Enter**. El job prepara la entrada, obtiene el token/DAT, valida el filtro y compara los registros localmente.
6. En **Jobs**, confirma **COMPLETED**, consulta la ruta absoluta de **Result** y pulsa **K** para verificar la integridad.

El resultado principal se guarda en `./result-JOB_ID.txt`, fijado en el directorio de inicio del job. Este destino se mantiene después de una pausa o un reinicio.

## Alternativa por CLI en macOS

```sh
pgm-data bloom configure \
  --token-url https://auth.example.com/token \
  --dat-url https://data.example.com/filter.dat \
  --client-id YOUR_CLIENT_ID --scope reference.read --oauth
pgm-data auth credentials
pgm-data match --input customers.csv --key customer_id \
  --transform sha256 --threads 4 --output results.txt
```

La persistencia de `auth credentials` utiliza el Keychain de macOS. En Linux/WSL2, usa el inicio de sesión de la TUI, que mantiene las credenciales en RAM durante la sesión. `auth credentials` solicita los secretos sin mostrarlos. `match` solicita la clave AES sin mostrarla e imprime el estado y el destino del resultado; no imprime las líneas del resultado en stdout. Lee [Autenticación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Autenticacion-y-secretos) para entender la diferencia entre la sesión de la TUI y las credenciales de la CLI.

**Si la operación falla:** conserva el UUID, corrige la causa y reanuda el mismo job. Consulta [Jobs y recuperación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Jobs-y-recuperacion).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
