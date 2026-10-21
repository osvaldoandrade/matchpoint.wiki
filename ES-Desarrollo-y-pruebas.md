# Desarrollo y pruebas

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Desenvolvimento-e-testes) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Development-and-testing) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Desarrollo-y-pruebas)**

El crate y los binarios mantienen el espacio de nombres `pgm-data`. El producto y su documentación utilizan **MatchPoint**. El código del proyecto utiliza la [licencia MIT](https://github.com/osvaldoandrade/matchpoint/blob/main/LICENSE), también declarada mediante `license = "MIT"` en el manifiesto. `publish = false` mantiene deshabilitada la publicación en el registro de crates; esto no modifica la licencia. La fuente VGA de terceros mantiene su licencia CC BY-SA 4.0 y su atribución en `assets/fonts/`.

## Preparar el entorno

```sh
git clone https://github.com/osvaldoandrade/matchpoint.git
cd matchpoint
cargo build --locked --bin pgm-data
cargo run --locked --bin pgm-data -- --help
```

El proyecto fija Rust 1.94.0, incluidos rustfmt y Clippy. Usa `Cargo.lock`. Después de obtener las dependencias por primera vez, `--offline` permite realizar las comprobaciones con la caché local.

## Comprobación antes de publicar

```sh
bash -n install.sh
python3 tests/installers.py
pwsh -NoProfile -File tests/installers.Tests.ps1
cargo fmt --all -- --check
cargo clippy --locked --all-targets --all-features -- -D warnings
cargo test --locked --all-targets --all-features
cargo build --locked --release --bin pgm-data --bin pgm-bench
```

El CI de `.github/workflows/ci.yml` ejecuta comprobaciones de formato, Clippy, contratos del instalador y pruebas en macOS y Linux para pushes y pull requests. El job de seguridad ejecuta RustSec/Cargo Audit y Gitleaks con los datos sensibles ocultos en la salida. Un job de Windows verifica el bootstrap PowerShell con WSL simulado; esto no demuestra la instalación en un equipo Windows real. La compilación release anterior es una comprobación local adicional; no sustituye la publicación ni la firma de una distribución.

En Linux, las pruebas con filtros grandes requieren un límite suficiente de memoria bloqueada. El CI aumenta ese límite únicamente en el proceso de pruebas; la instalación del usuario no modifica la política del sistema. La prueba PowerShell requiere que PowerShell esté disponible y no instala WSL.

## Qué evidencias aportan las pruebas

| Área | Comprobación |
| --- | --- |
| Formatos y cifrado | Vectores independientes, cabeceras, sumas de comprobación, GCM/AAD y rechazo de corrupción |
| Datos | CSV multilínea, Parquet/códec/proyección, cadenas, orden, duplicados y errores de clave |
| Red | Fixtures HTTP locales, reintentos, Range, ETag, plazos y recuperación de interrupciones |
| Sesión | Inicio de sesión, credenciales en RAM, renovación, cambio de perfil y rechazo de flags para secretos |
| Jobs | Checkpoint, pausa, reanudación, fijación de la referencia, publicación y exportación sin sobrescritura |
| Memoria y concurrencia | Referencia compartida, denegación de mlock, workers y limpieza |
| Interfaz | Renderizado en tamaños diferentes, foco, formularios, ayuda y navegación |
| Instalador | Git real en una fixture, actualización, referencia inválida, rutas con espacios, autenticación denegada, suma de comprobación, fallo de compilación, propiedad, bloqueo y PATH |
| Paquete | Instalación y desinstalación restringidas a las rutas previstas |

Las fixtures sintéticas y los servidores de loopback no demuestran la aceptación de un servicio real. Las pruebas de renderizado no sustituyen una sesión en el terminal nativo. Verifica cada integración y plataforma en su contexto.

Si un sandbox impide `bind` de loopback con `PermissionDenied`, ejecuta las mismas pruebas en un entorno autorizado que permita servidores locales. No elimines escenarios ni cambies su significado para eludir esa limitación.

## Pruebas y rendimiento específicos

```sh
cargo test --locked --test matching_outputs
cargo test --locked --test matching_auth
cargo test --locked --test resident_parallel
cargo run --locked --release --bin pgm-bench -- --rows 1000000
```

El benchmark utiliza datos sintéticos locales. Registra el hardware, el formato, el número de líneas, las reglas, los hilos y el tamaño del filtro para comparar resultados. Una medición sintética no garantiza el rendimiento con datos reales.

## Higiene y contribución

Los datasets locales y los artefactos de `test-data/`, `target/` y `dist/` no se incluyen en Git. El directorio `tests/fixtures/` contiene únicamente vectores sintéticos pequeños. Usa Gitleaks antes de publicar cambios de credenciales, ejemplos o fixtures y revisa los archivos preparados para el commit.

Mantén la ayuda integrada y los ejemplos de CLI compatibles con el ejecutable. Actualiza esta Wiki junto con los cambios de comportamiento y sigue [Mantenimiento de la Wiki](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Mantenimiento-del-Wiki). Las licencias y atribuciones de terceros permanecen junto a sus respectivos assets; la fuente VGA es CC BY-SA 4.0 y se mantiene sin modificaciones.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
