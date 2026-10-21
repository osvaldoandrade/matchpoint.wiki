# Distribución en macOS

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Distribuicao-macOS) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-macOS-distribution) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Distribucion-macOS)**

El Makefile ofrece instalación de usuario, binarios, paquetes e imagen de disco. Generar un `.pkg` o `.dmg` localmente no equivale a una versión firmada, notarizada y publicada.

## Objetivos disponibles

| Objetivo | Resultado |
| --- | --- |
| `make build` | Binario release para la máquina actual |
| `make dist` | Binario en `dist/` y SHA256SUMS |
| `make pkg` | Paquete de componentes sin firma |
| `make dmg` | Imagen con paquete, suma de comprobación y enlace a la documentación |
| `make sign` | Intenta utilizar una firma Developer ID Application disponible |
| `make notarize NOTARY_PROFILE=...` | Envío a notarytool y aplicación del sello de notarización |
| `make verify-dist` | Comprueba las sumas de comprobación y enumera el payload del paquete |
| `make install` / `make uninstall` | Instalación y eliminación del binario de usuario |

Los identificadores y las rutas del paquete siguen en el espacio de nombres `pgm-data`. El nombre del destino predeterminado es `aarch64-apple-darwin`; la variable `TARGET` **etiqueta el archivo** y no configura por sí sola la compilación cruzada. Compila en el entorno y la arquitectura previstos o prepara explícitamente una toolchain compatible antes de distribuir para otro destino.

## Producir un paquete local

```sh
make dist
make pkg
make dmg
make verify-dist
```

`pkgbuild`, `hdiutil`, `codesign` y `notarytool` requieren las herramientas de Apple adecuadas. La versión utilizada en los nombres y los metadatos procede de `VERSION`; mantenla alineada con el manifiesto. El comando de generación no instala el paquete en el sistema.

El payload utiliza `/usr/local/pgm-data`, con un enlace de acceso cuando está permitido. El preinstall se niega a sustituir un binario ajeno en la ubicación de acceso. El uninstall proporcionado elimina únicamente las rutas de instalación previstas y conserva los directorios de datos del usuario.

## Firma y notarización

Usa identidades existentes en el Keychain y un perfil de notarytool configurado previamente. No incluyas contraseñas, tokens de Apple ni certificados privados en variables de comandos compartidos, commits ni en la Wiki. El objetivo de firma informa cuando no encuentra una identidad; un mensaje de objetivo completado no demuestra una firma válida.

notarytool recibe el DMG ya generado. Comprueba la firma, la aceptación de la notarización, el sello, las sumas de comprobación finales y una instalación real antes de considerar el artefacto una distribución lista. Si modificas un artefacto después de generar `SHA256SUMS`, regenera y verifica la suma de comprobación de ese artefacto.

## Actualización, datos y vuelta a una versión

Detén la aplicación y conserva una copia coherente de los jobs, las preferencias y los resultados externos antes de cambiar los binarios. La política actual no almacena el DAT en disco; un binario antiguo con caché no debe ejecutarse simultáneamente. Volver a un ejecutable anterior no restaura una instantánea eliminada, los secretos de sesión ni los datos internos que se hayan eliminado.

Guarda el último artefacto validado y su suma de comprobación fuera de `dist/` antes de usar `make clean`, ya que este objetivo elimina `target/` y `dist/`. La licencia de la fuente y su atribución permanecen en `assets/fonts/` dentro del código fuente.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
