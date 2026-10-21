# Interfaz del terminal

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Interface-terminal) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Terminal-interface) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Interfaz-de-terminal)**

Abre `pgm-data tui` o ejecuta `pgm-data` en un terminal interactivo. Home comienza en **Sign in**. Las acciones que necesitan la referencia solo están disponibles después de la autenticación.

## Flujo de trabajo

```mermaid
flowchart LR
    A[Sign in] --> B[Home]
    B --> C[New Job]
    C --> D[Preparación y DAT]
    D --> E[Jobs y actividad]
    E --> F[Resultado completo]
    B --> G[Settings]
    E --> H[Pausa]
    H --> E
```

**New Job** contiene la ruta del dataset, la columna clave, la transformación y los hilos. Los valores predeterminados de cabecera, delimitador y trim están en **Settings → Rules**. El job conserva una copia de estas reglas, aunque los valores predeterminados cambien después.

## Atajos por contexto

| Contexto | Tecla | Acción |
| --- | --- | --- |
| Cualquier pantalla | F1 | Abrir el manual con búsqueda |
| Cualquier pantalla | Ctrl+C | Salir con cancelación y limpieza coordinadas |
| Home antes del inicio de sesión | F2 | Abrir la configuración avanzada |
| Home | N / J / S | New Job / Jobs / Settings |
| Home con sesión iniciada | L | Cerrar la sesión local |
| Home | Tab / Shift+Tab, flechas | Seleccionar una opción |
| Jobs | ↑ / ↓ | Seleccionar un job |
| Jobs | R / P | Ejecutar o reanudar / pausar de forma segura |
| Jobs | T | Cambiar los hilos del job detenido |
| Jobs | K / E | Verificar sumas de comprobación / exportar una copia adicional |
| Jobs | X o Delete | Abrir la confirmación de eliminación |
| Jobs | D | Precargar el DAT para el siguiente job |
| Formularios | Tab / Shift+Tab | Moverse entre campos |
| Formularios | Ctrl+U | Vaciar el campo que tiene el foco |
| Settings | Ctrl+S | Guardar la pestaña actual |
| Fuera de los editores | Q | Salir |

Las letras escritas en un campo son texto; no se deben utilizar los atajos como si el campo no estuviera en edición. **Esc** vuelve atrás o cancela según el contexto. En la confirmación de eliminación, **Cancel** es la opción inicial.

## Paleta de comandos

Fuera de los formularios, `/` abre sugerencias. Usa las flechas para seleccionar, **Tab** para completar, **Enter** para ejecutar y **Esc** para cerrar.

```text
/new      /jobs      /settings   /help
/download /run       /pause      /threads
/token    /refresh   /delete     /quit
```

La paleta ofrece acciones de la aplicación. No admite secretos ni argumentos arbitrarios. `/token` y `/refresh` requieren una sesión autenticada.

## Leer la actividad

**LIVE ACTIVITY** distingue la copia y lectura de la entrada, el token, la espera de las cabeceras del DAT, la transferencia/reintento, el descifrado, la verificación y la comparación. Muestra el tiempo real incluso cuando el servidor todavía no ha enviado bytes. Un total desconocido no genera un porcentaje artificial.

## Manual y apariencia

En F1, usa **Tab/Shift+Tab** o **h/l** para los capítulos, **j/k** para las líneas, **Space/b** para las páginas, `/` para buscar y **n/N** para los resultados. **q/Esc** restaura la pantalla anterior y su formulario. La búsqueda del manual no ejecuta comandos.

**Settings → Appearance** ofrece IBM VGA/Menlo, tamaño de 12 a 28, movimiento de 0 a 3 y escenas visuales. Para cambiar la fuente del terminal es necesario volver a abrir el lanzador de Ghostty; la aplicación no cambia la fuente de la ventana actual. En Ghostty, **Cmd +/−** ajusta el tamaño y **Cmd 0** restaura el valor predeterminado.

La fuente PxPlus IBM VGA 8x16 es de VileR y se distribuye sin modificaciones bajo CC BY-SA 4.0. Los avisos y la licencia permanecen en `assets/fonts/`.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
