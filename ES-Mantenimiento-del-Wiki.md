# Mantenimiento de la Wiki

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Manutencao-do-Wiki) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Maintaining-the-Wiki) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Mantenimiento-del-Wiki)**

Esta Wiki es la documentación canónica de MatchPoint. El repositorio principal mantiene los enlaces de entrada, los avisos legales y la ayuda integrada en el programa. Las guías, los contratos y los procedimientos completos se mantienen aquí.

## Editar desde GitHub

Abre la página, elige **Edit**, revisa en **Preview** y guarda con un mensaje que describa el cambio. Verifica los enlaces y la navegación después de guardar. La lectura de la Wiki es pública; la escritura sigue los permisos del repositorio y queda restringida a los responsables autorizados.

## Editar mediante Git

La Wiki es un repositorio separado del código:

```sh
git clone https://github.com/osvaldoandrade/matchpoint.wiki.git
cd matchpoint.wiki
git branch --show-current
git pull --ff-only
```

Edita los archivos `.md` en la raíz. El nombre del archivo determina la dirección de la página; mantén slugs estables, sin acentos ni caracteres especiales, y títulos en el idioma de la página dentro del contenido. `_Sidebar.md` define la navegación y `_Footer.md` define el pie de página.

```sh
git diff --check
git diff
git add Home.md _Sidebar.md PAGINA-EDITADA.md
git commit -m "Clarify matching recovery workflow"
git push origin HEAD
```

`PAGINA-EDITADA.md` es un marcador: sustitúyelo por los archivos editados. Publica en la rama predeterminada de la **Wiki**, consultada con `git branch --show-current`; no tiene por qué llamarse igual que la rama del código. Las ramas de trabajo solo se muestran a los lectores cuando sus cambios llegan a la rama predeterminada de la Wiki.

## Revisar un cambio

| Cambio | Páginas que se deben comprobar |
| --- | --- |
| Comando u opción | Referencia de la CLI, Primeros pasos, ayuda integrada |
| Configuración | Configuración, Autenticación, Descargas |
| Regla o formato | Datasets, contratos DAT, PGMENC01, fixtures |
| Job/resultado | Jobs, Resultados, Operación |
| Memoria/rendimiento | Arquitectura, Memoria, Desarrollo |
| Compilación/distribución | Instalación, Desarrollo, Distribución para macOS |

Mantén los ejemplos ejecutables, las URL ficticias y la ausencia de secretos. Distingue el contrato admitido, la prueba sintética, la medición local y la validación real de la integración. No publiques promesas de rendimiento ni marques una distribución como lista solo porque la compilación haya pasado.

## Historial y recuperación

Usa `git log` y `git show` en el clon de la Wiki para revisar versiones. Para deshacer contenido publicado, prefiere un nuevo commit de corrección o un `git revert` revisado; conserva el historial y evita el force-push.

Los cambios en el código y en la Wiki tienen commits separados. Haz referencias cruzadas mediante los hashes cuando haya un cambio de comportamiento y valida la documentación frente a la versión correspondiente del ejecutable. Guarda un clon actualizado para copias de seguridad y revisión sin conexión.

**Referencia de la plataforma:** [editar páginas localmente](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages), [barra lateral y pie de página](https://docs.github.com/en/communities/documenting-your-project-with-wikis/creating-a-footer-or-sidebar-for-your-wiki).

## Idiomas y equivalencia

Home ofrece **Português · English · Español**. Cada idioma tiene las mismas 23 páginas: `PT-BR-*`, `EN-*` y `ES-*`. El selector en la parte superior de cada página lleva al mismo tema en los otros idiomas. La barra lateral se comparte en toda la Wiki; sus índices agrupan los idiomas explícitamente.

Las páginas portuguesas sin prefijo siguen disponibles para conservar los enlaces antiguos, con una indicación de la página localizada correspondiente. Usa las direcciones con prefijo en los enlaces nuevos. Home sin prefijo permanece como entrada general.

No hay traducción ni sincronización automáticas. Cuando cambie un contrato, comando o procedimiento, actualiza las tres versiones en el mismo conjunto de publicación. Conserva los flags, los nombres de los campos, los bytes mágicos, los ejemplos ejecutables, las unidades y los límites; traduce la explicación. Comprueba los tres enlaces equivalentes y los destinos internos antes del push. La licencia MIT del código y la licencia de cada asset de terceros siguen siendo las mismas en todos los idiomas.

---

[← Centro de documentación](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio) · [Glosario](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)
