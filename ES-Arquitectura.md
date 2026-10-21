# Arquitectura de MatchPoint

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Arquitetura) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Architecture) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Arquitectura)**

MatchPoint es una aplicación local con CLI y TUI sobre el mismo servicio de comparación. La red obtiene un token y una referencia DAT; los identificadores del dataset se comparan **localmente**, sin llamadas HTTP por registro.

```mermaid
flowchart TB
    O[Operador] --> UI[TUI y CLI]
    UI --> S[Servicio de comparación]
    S --> I[Copia y validación CSV o Parquet]
    I --> J[(Job y checkpoint en disco)]
    S --> A[OAuth]
    A --> P[Endpoint de token]
    S --> D[Descarga de DAT limitada]
    D --> R[Endpoint DAT]
    D --> G[PGMENC01 y AES-GCM]
    G --> V[Validar PGMBLOOM]
    V --> M[Referencia inmutable en RAM bloqueada]
    I --> C[Coordinador de lectura y orden]
    M --> W[Pool de workers]
    C --> W
    W --> C
    C --> J
    J --> F[Publicación atómica del resultado]
```

## Límites y responsabilidades

| Área | Responsabilidad | Código |
| --- | --- | --- |
| Entrada del ejecutable | Seleccionar los comandos actuales, el registro y el terminal | [main](https://github.com/osvaldoandrade/matchpoint/blob/main/src/main.rs) |
| CLI | Opciones, solicitudes de entrada oculta y destinos de salida | [matching/cli](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/cli.rs) |
| TUI | Inicio de sesión, navegación, formularios, actividad y jobs | [matching/ui](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/ui.rs) |
| Configuración | Límites, reglas y metadatos externos | [matching/mod](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/mod.rs) |
| Autenticación | Perfil, tokens y renovación limitada | [matching/auth](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/auth.rs) |
| Transferencia | HTTP, reintentos y recuperación exacta | [matching/download](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/download.rs) |
| Referencia | GCM, formatos, RAM y propiedad | [crypto](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs), [source](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/source.rs) |
| Datos | CSV/Parquet, representación y salida de la clave | [dataset](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/dataset.rs), [rules](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/rules.rs) |
| Ejecución | Fijación, checkpoint, pool y publicación | [jobs](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/jobs.rs), [parallel](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/parallel.rs), [output](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/output.rs) |

Hay componentes de procesamiento remoto/SQLite que se mantienen en la biblioteca por compatibilidad y para pruebas. No definen los comandos de comparación enrutados por `src/main.rs` y no deben utilizarse para describir el flujo actual.

## Invariantes de diseño

- Un job fija la entrada, la regla, la referencia y el destino; la reanudación no cambia silenciosamente esa identidad.
- Todos los workers comparten una asignación inmutable del filtro.
- El orden y los duplicados se conservan en el procesamiento paralelo.
- Los errores de entrada, transporte, GCM, suma de comprobación o regla finalizan la operación antes de la publicación completa.
- El DAT descargado y la referencia decodificada no se almacenan en caché en disco.
- Las credenciales y la precarga están vinculadas al perfil exacto de origen y autenticación.
- La publicación y la exportación conservan los destinos existentes.

## Decisiones y consecuencias

El Bloom reduce el coste de representación, pero los positivos son probabilísticos. La fijación de la instantánea ofrece coherencia en la reanudación, pero requiere que esa instantánea esté disponible después de reiniciar. La RAM bloqueada protege los mapeos controlados, pero la carga falla si el sistema deniega `mlock`. La entrada y los checkpoints persistentes permiten la recuperación, pero requieren espacio en disco y protección de los identificadores originales.

Estos contratos se documentan en esta Wiki junto con sus consecuencias operativas: [Memoria](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Memoria-y-paralelismo), [Recuperación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Jobs-y-recuperacion) y [Resultados](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Resultados-e-integridad).

## Decisión: instalación desde el código fuente y WSL2

**Contexto.** La aplicación depende de los bloqueos y la memoria bloqueada de Unix. El código es público en GitHub y la instalación debe comenzar con un comando de terminal. El objetivo es permitir la instalación mediante un comando sin modificar los datos ni la custodia de las credenciales.

**Decisión.** Distribuir únicamente `install.sh` e `install.ps1` en un repositorio de bootstrap accesible. El instalador Unix clona la aplicación, utiliza la versión exacta de Rust y Cargo.lock y publica comandos por usuario. Windows utiliza Ubuntu en WSL2, una elección explícita para conservar el comportamiento de Unix. El instalador se ejecuta por elección del usuario; no se ejecuta al iniciar la aplicación.

**Alternativas.** Un `.exe` nativo requiere portar los bloqueos y la memoria; los paquetes firmados por plataforma requieren un proceso de distribución distinto. Siguen fuera de este flujo. El repositorio dedicado a los scripts mantiene una dirección de distribución separada del código de la aplicación.

**Invariantes y límites de confianza.** El usuario confía en los scripts, el código aprobado, la toolchain de Rust, los registros de dependencias y las distribuciones oficiales de las herramientas. Los archivos se obtienen mediante HTTPS con timeout; GitHub CLI y CMake tienen una versión fijada y una suma de comprobación verificada antes de la extracción. El inicio de sesión utiliza el flujo estándar de GitHub; ningún secreto es un argumento del instalador. Git y Cargo pueden utilizar la configuración que el usuario ya posee. No hay compilación con privilegios, recopilación de telemetría ni modificación de los datos de los jobs.

**Modelo de amenazas.** Los activos son los ejecutables y el clon del usuario, sus perfiles de shell, las credenciales de Git y los datos de la aplicación. El adversario considerado es un origen no autorizado, una descarga corrupta o una ruta preexistente incompatible. El prefijo debe ser privado y pertenecer al usuario que instala; otro proceso con el mismo UID puede modificar sus archivos. La cuenta que mantiene el bootstrap, los proyectos oficiales de origen, Git/Cargo y la configuración local siguen siendo límites de confianza. Una suma de comprobación obtenida del mismo origen detecta corrupción, pero no es una firma independiente frente a un compromiso de ese origen.

| Categoría | Tratamiento |
| --- | --- |
| Suplantación de identidad | HTTPS y autenticación de GitHub cuando el entorno requiera acceso autorizado |
| Manipulación | Sumas de comprobación de herramientas, Cargo.lock, identidad del commit, propiedad y rechazo de enlaces simbólicos |
| Repudio | Recibo local de commit/Rust y estado por fase; no constituye un registro firmado |
| Divulgación de información | Inicio de sesión estándar de GitHub; el instalador no recibe secretos del DAT; diagnóstico sin credenciales |
| Denegación de servicio | Descarga con timeout, bloqueo exclusivo de instalación y repetición manual tras un fallo |
| Elevación de privilegios | sudo restringido a los paquetes del sistema; Cargo y la aplicación se ejecutan como usuario normal |

**Consecuencias.** La primera compilación utiliza red, CPU, memoria y disco. Los paquetes del sistema pueden solicitar sudo; macOS/WSL pueden requerir un paso interactivo y la repetición del comando. Las instalaciones tienen un espacio de nombres marcado, un clon gestionado y versiones por commit. Se rechazan los directorios sin propiedad acreditada, los enlaces simbólicos de destino y los ejecutables ajenos. El código nuevo solo sustituye al ejecutable después de compilar y responder a `--version`.

**Operación y reversión.** La salida registra la fase, el estado y la duración; el recibo registra el commit y la versión de Rust. No existe un servicio permanente de instalación, un panel ni una alerta remota. La reversión recompila un commit aprobado con `--ref`; un fallo de compilación conserva el ejecutable anterior. Un cambio en el instalador se revierte mediante un commit normal, sin reescribir el historial. Los detalles están en [Instalación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Instalacion).

### Autorización de publicación del 20/10/2026

El mantenedor aprobó expresamente esta publicación con la respuesta **“Autorizo.”**, tras recibir el alcance del [PR #1](https://github.com/osvaldoandrade/matchpoint/pull/1), commit `f2ed73d`, y el registro de riesgos. La autorización abarca la fusión, la distribución de los scripts y la actualización de esta Wiki. Al confirmar la visibilidad final, el mantenedor eligió expresamente **“Mantener público”** para el código de la aplicación.

La excepción puntual dispensa, en esta publicación, las dos aprobaciones humanas (una de un sénior/CODEOWNER) y la acreditación completa de los objetivos de cobertura estructural del 90% de los cambios/85% del paquete y de mutación del 70%. Estas métricas no se midieron; siete mutantes de comportamiento detectados son una muestra y no equivalen a una puntuación completa.

La [ejecución de CI aprobada](https://github.com/osvaldoandrade/matchpoint/actions/runs/39526526876) superó las comprobaciones de macOS, Linux, PowerShell Windows y seguridad. Se validaron compilaciones e instalaciones reales en macOS/Linux, 19 contratos del instalador, cinco contratos PowerShell y 253 pruebas Rust por plataforma. No se realizó una instalación completa en un equipo Windows/WSL real. La publicación se incorporó a `main` mediante el commit `8f0b56c`, después de que pasara el CI del commit `4c81e67`. La excepción no modifica la política para cambios futuros.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
