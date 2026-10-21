# Instalación

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Installation) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Instalacion)**

Instala desde el terminal. El script prepara las herramientas de compilación, obtiene el código del proyecto e instala **MatchPoint** para tu usuario. La comparación sigue siendo local.

| Sistema | Vía de instalación |
| --- | --- |
| macOS | Bash, herramientas de Apple y compilación local con Rust |
| Linux | Bash y paquetes de la distribución; Debian/Ubuntu, Fedora, Arch u openSUSE |
| Windows | PowerShell → Ubuntu en **WSL2** → el mismo instalador de Linux |

## macOS y Linux

Ejecuta como usuario normal, en un terminal interactivo:

```sh
curl --proto '=https' --tlsv1.2 -fsSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.sh | bash
```

Al terminar, abre otro terminal y ejecuta:

```sh
matchpoint --version
matchpoint tui
```

**Primer uso:** en macOS, completa la ventana de instalación de las Command Line Tools de Apple y repite el comando. Si falta CMake, se obtiene de la distribución oficial con una suma de comprobación SHA-256. En Linux, el instalador utiliza `sudo` únicamente para instalar paquetes de compilación; la compilación y los ejecutables pertenecen al usuario. La descarga inicial requiere que `curl` ya esté disponible.

## Windows con WSL2

En **PowerShell**:

```powershell
curl.exe --proto '=https' --tlsv1.2 -fSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.ps1 -o install-matchpoint.ps1
if ($LASTEXITCODE -eq 0) { powershell -NoProfile -ExecutionPolicy Bypass -File .\install-matchpoint.ps1 }
```

El bootstrap comprueba Ubuntu y solicita WSL2. En el primer uso, Windows puede requerir privilegios de administrador, la activación de la virtualización y un reinicio. Abre Ubuntu una vez, crea tu usuario normal de Linux, sal y repite el comando. Los pasos de instalación y reinicio siguen el [procedimiento oficial de Microsoft](https://learn.microsoft.com/en-us/windows/wsl/install).

Después, abre **Ubuntu** y usa `matchpoint tui`. La aplicación y Rust quedan dentro de Linux. Los archivos de Windows son accesibles en `/mnt/c`; conserva el estado de los jobs y el clon en el sistema de archivos de Linux, dentro del directorio personal, para preservar los bloqueos y la semántica de los archivos. Este flujo no ofrece un `.exe` nativo.

Para seleccionar una distribución ya instalada:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\install-matchpoint.ps1 -Distribution Ubuntu-24.04
```

## Acceso al código y herramientas

El pequeño repositorio [matchpoint-install](https://github.com/osvaldoandrade/matchpoint-install) distribuye únicamente los scripts. El [código de la aplicación](https://github.com/osvaldoandrade/matchpoint) es público; la clonación predeterminada no requiere iniciar sesión en GitHub.

Si tu entorno exige autenticación de Git, se reutilizan las credenciales ya configuradas. Cuando es necesario, el instalador obtiene la GitHub CLI oficial, verifica la suma de comprobación y abre el flujo estándar de inicio de sesión en el navegador. El instalador no solicita tokens como parámetros. En un terminal sin interacción y con acceso restringido, configura el acceso de Git antes de instalar.

Rust sigue la versión exacta de `rust-toolchain.toml`, actualmente **1.94.0**. Se reutiliza una toolchain compatible existente; si es necesario, el instalador utiliza el [rustup oficial](https://rust-lang.github.io/rustup/installation/index.html), sin cambiar tu toolchain predeterminada. La compilación ejecuta `cargo build --locked --release --bin pgm-data --target-dir target`.

La instalación puede tardar unos minutos la primera vez y necesita red, espacio para las dependencias y memoria de compilación. Configura las URL, las credenciales y la clave DAT en la TUI según [Primeros pasos](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Primeros-pasos).

## Destinos y opciones

| Contenido | Destino predeterminado |
| --- | --- |
| Comandos `matchpoint` y `pgm-data` | `~/.local/bin` |
| Clon gestionado | `~/.local/share/matchpoint/source` |
| Ejecutables por commit y herramientas auxiliares | `~/.local/lib/matchpoint` |
| Registro con el commit y la versión de Rust utilizados | `~/.local/share/matchpoint/installation.txt` |
| Configuración de PATH | `~/.local/share/matchpoint/env` |

El instalador añade una línea identificada a los perfiles de Bash/Zsh y conserva los perfiles que sean enlaces simbólicos. Muestra cómo activar el PATH en el terminal actual. Para inspeccionar el script o pasar opciones, descárgalo primero:

```sh
curl --proto '=https' --tlsv1.2 -fSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.sh -o install-matchpoint.sh
bash install-matchpoint.sh --help
bash install-matchpoint.sh --prefix "$HOME/.local" --no-path
```

| Opción | Efecto |
| --- | --- |
| `--prefix /ruta/absoluta` | Cambia el clon, las herramientas y el destino de los comandos |
| `--ref TAG_O_COMMIT` | Compila la referencia de Git elegida; el valor predeterminado es `main` |
| `--skip-system-deps` | Requiere que las herramientas de compilación ya estén instaladas |
| `--no-path` | Conserva los perfiles del shell; invoca el ejecutable mediante su ruta absoluta |

Si ya existe un `pgm-data` de `make install` o de otro instalador, el nuevo flujo se niega a sobrescribirlo. Elimínalo mediante el mecanismo que lo instaló o selecciona otro prefijo. No uses `make uninstall` para eliminar los enlaces simbólicos de este instalador.

## Actualizar y volver a una versión

Repite el mismo comando de instalación. El instalador rechaza los clones con cambios locales, los directorios sin marcador de propiedad y los comandos de otros instaladores. Una compilación fallida conserva el ejecutable anterior. Las versiones anteriores permanecen en `lib/matchpoint/versions`.

Para volver a un commit aprobado, ejecuta de nuevo `bash install-matchpoint.sh --ref COMMIT`. El código se recompila antes de sustituir los comandos. Antes de actualizar, cierra la aplicación y conserva tus jobs.

## Fallos y diagnóstico

La última línea indica `result`, `stage` y `elapsed_seconds`. Corrige la causa indicada y vuelve a ejecutar; nunca incluyas contraseñas, tokens ni claves en los comandos de diagnóstico.

| Situación | Acción |
| --- | --- |
| Acceso denegado al repositorio | Confirma que la cuenta utilizada tenga acceso y que se haya completado el inicio de sesión en GitHub |
| Herramientas de Apple en instalación | Completa el diálogo y vuelve a ejecutar |
| WSL solicita un reinicio o un usuario | Completa el paso de Windows/Ubuntu y repite |
| Clon con cambios locales | Conserva el trabajo antes de actualizar; el instalador no ejecuta un reset |
| Otro instalador en ejecución | Espera; si hubo un cierre forzado, confirma que no haya ningún proceso activo antes de eliminar el directorio vacío `lib/matchpoint/install.lock` |
| La compilación ha fallado | Revisa el primer mensaje de Cargo, la red y el espacio; el ejecutable anterior se conserva |
| No se encuentra `matchpoint` | Abre otro terminal o carga el archivo `share/matchpoint/env` que muestra el instalador |
| El DAT falla en `mlock` | Consulta [Memoria y paralelismo](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Memoria-y-paralelismo); instalar el programa no modifica los límites de memoria del sistema |

## Dónde se guardan los datos

El espacio de nombres de datos sigue siendo `pgm-data`; instalar o actualizar no configura credenciales ni mueve datasets, jobs o resultados.

| Entorno | Directorio predeterminado |
| --- | --- |
| macOS | `~/Library/Application Support/pgm-data` |
| Linux y WSL2 | `$XDG_DATA_HOME/pgm-data` o `~/.local/share/pgm-data` |
| Sobrescritura explícita | Valor de `PGM_DATA_HOME` |

Un `PGM_DATA_HOME` relativo se resuelve a partir del proceso. Para un entorno aislado, usa una ruta absoluta. `matchpoint doctor` comprueba información local; no valida el acceso al servidor.

## Compilación manual y paquetes

El flujo anterior sigue disponible para desarrollo:

```sh
git clone https://github.com/osvaldoandrade/matchpoint.git
cd matchpoint
cargo build --locked --release --bin pgm-data
./target/release/pgm-data --help
```

Para `.pkg`, `.dmg` y el lanzador de Ghostty, consulta [Distribución para macOS](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Distribucion-macOS) e [Interfaz del terminal](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Interfaz-de-terminal).

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
