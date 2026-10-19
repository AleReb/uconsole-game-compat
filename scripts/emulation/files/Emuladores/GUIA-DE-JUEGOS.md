# Guía de la biblioteca de juegos

Instalación en `/home/ale/Games/Emuladores`. Documento preparado el 19 de octubre de 2026.

La biblioteca funciona dentro del escritorio de Debian. ES-DE muestra el catálogo y abre el emulador correspondiente. No requiere arrancar otro sistema operativo.

## Abrir y cerrar

Busca **Biblioteca de juegos retro** en el menú de aplicaciones. También puedes abrir una terminal y ejecutar:

```bash
/home/ale/Games/Emuladores/Abrir-Biblioteca.sh
```

Selecciona una consola y después un juego. Evita abrir otra copia de la biblioteca si ya está en ejecución. Para cerrar, usa la opción de salir del menú de ES-DE.

El lanzador incluye el ajuste gráfico que necesita esta instalación en la Pi 5; utiliza ese script en lugar de abrir directamente el AppImage.

## Sistemas disponibles

El inventario guardado al preparar la guía contiene 1.240 entradas:

| Consola | Juegos | Emulador predeterminado |
| --- | ---: | --- |
| Game Boy | 150 | RetroArch / Gambatte |
| Game Boy Color | 100 | RetroArch / mGBA |
| Game Boy Advance | 150 | RetroArch / mGBA |
| Super Nintendo | 325 | RetroArch / Snes9x |
| PlayStation 2 | 2 | ARMSX2 |
| Arcade | 375 | RetroArch / MAME 2003 Plus |
| Neo Geo | 138 | RetroArch / FinalBurn Neo |

Los títulos de PS2 son Shadow of the Colossus y Burnout 3: Takedown. Se comprobó el arranque de un juego por cada sistema Nintendo; no se han probado todos los títulos. El catálogo no mejora por sí mismo el rendimiento de PS2.

## Controles y partidas

Los controles de la biblioteca se configuran desde el menú de ES-DE y son independientes de los del emulador. Se conserva tu configuración actual.

Controles de teclado configurados para RetroArch:

| Acción | Tecla |
| --- | --- |
| Cruceta | Flechas |
| Botones principales | X / Z |
| Start | Enter (o botón físico Start en Fn + G) |
| Select | Shift derecho (o botón físico Select en Fn + G) |
| Menú de RetroArch | Escape |
| Salir del juego y volver al catálogo | Menú principal de RetroArch → Quit RetroArch |

Los juegos con más botones pueden necesitar ajustes desde Escape. Con un mando, revisa la asignación dentro del emulador además de configurarlo en ES-DE.

Para conservar una partida, guarda desde el propio juego. RetroArch también permite guardar y cargar estados desde su menú Escape. Los estados automáticos al abrir y cerrar están desactivados.

En PS2, Escape abre el menú del emulador oficial y Alt + Enter alterna pantalla completa. Para terminar la sesión, cierra el emulador y vuelve a la biblioteca.

## Añadir los paquetes descargados

Espera a que el navegador termine las descargas. Después ejecuta:

```bash
/home/ale/Games/Emuladores/Actualizar-paquetes.sh
```

El importador revisa `/home/ale/Downloads` y reconoce estos nombres de paquetes:

- `Nintendo - Game Boy.zip`
- `Nintendo - Game Boy Color.zip`
- `Nintendo - Game Boy Advance.zip`
- `Nintendo - SNES.zip`
- `Arcade - Mame 2003 Plus.zip`
- `SNK - NEO GEO.zip`
- `Burnout 3 - Takedown*.7z`

Para los paquetes Nintendo y Arcade también admite copias con un sufijo como ` (1)` antes de `.zip`. No reconoce automáticamente cualquier nombre de paquete ni otras consolas.

El proceso comprueba la integridad de los ZIP Nintendo, extrae los juegos a la carpeta correspondiente y conserva los paquetes originales en `Archivos`. Los juegos que ya existen por nombre se omiten. Burnout se conserva en `PS2/Instaladores` y su ISO se extrae a `PS2/Juegos` si aún no existe. Los archivos `.crdownload` se dejan intactos.

Al terminar se muestra el recuento y se actualiza `inventario.json`. Cierra y vuelve a abrir ES-DE para que aparezcan los juegos nuevos. El importador se ejecuta manualmente; no vigila las descargas en segundo plano.

### Añadir juegos sueltos

Copia cada juego a su carpeta:

| Sistema | Carpeta | Formatos habituales |
| --- | --- | --- |
| Game Boy | `ROMs/gb` | `.gb`, `.zip` |
| Game Boy Color | `ROMs/gbc` | `.gbc`, `.zip` |
| Game Boy Advance | `ROMs/gba` | `.gba`, `.zip` |
| SNES | `ROMs/snes` | `.sfc`, `.smc`, `.zip` |
| PS2 | `PS2/Juegos` | `.iso`, `.chd`, `.cso` |
| Arcade MAME 2003 Plus | `ROMs/arcade` | `.zip` |
| Neo Geo | `ROMs/neogeo` | `.zip` |

Estas rutas son relativas a `/home/ale/Games/Emuladores`. `ROMs/ps2` es un enlace a `PS2/Juegos`; ambas muestran los mismos archivos.

Los ZIP individuales de Nintendo se abren directamente. Un paquete que contiene muchos juegos debe extraerse primero en juegos individuales. Para archivos añadidos manualmente basta con reabrir la biblioteca; el inventario JSON solo se recalcula cuando ejecutas el importador.

## Respaldar partidas y ajustes

Cierra los juegos y la biblioteca antes de hacer una copia. Guarda estas carpetas:

- `ES-DE/settings`: tus controles y preferencias de la biblioteca.
- `ES-DE/custom_systems`: consolas y comandos de lanzamiento.
- `ES-DE/gamelists` y `ES-DE/downloaded_media`, si existen: catálogo, metadatos e imágenes.
- `RetroArch/Partidas`, `RetroArch/Estados`, `RetroArch/BIOS` y `RetroArch/retroarch.cfg`.
- `PS2/Datos`: configuración, tarjetas de memoria y estados del ARMSX2 oficial.
- Si usas la compilación experimental, conserva también `PS2/Compilacion-Pi5/build-pi5/bin`; tiene datos independientes.

La forma más completa de respaldar esta instalación es copiar toda la carpeta `Emuladores` a otro disco. Incluye juegos, paquetes y archivos de compilación, por lo que puede ocupar bastante espacio. Para conservar también las opciones de núcleos o remapeos que RetroArch haya creado fuera de esta carpeta, copia `/home/ale/.config/retroarch` si existe.

## Actualizar la interfaz y los emuladores

**`Actualizar-paquetes.sh` solo importa juegos.** No descarga nuevas versiones de ES-DE, RetroArch, sus núcleos ni ARMSX2. Las actualizaciones de Debian tampoco sustituyen automáticamente estos programas locales.

Versiones registradas al montar la biblioteca: ES-DE 3.5.0 ARM64, RetroArch 1.20 y ARMSX2 nightly 20261018. No se comprueba aquí si hay versiones posteriores.

Procedimiento de mantenimiento:

1. Cierra la biblioteca y todos los emuladores.
2. Respalda las partidas, los controles y la versión que funciona.
3. Obtén la nueva versión para Linux ARM64/aarch64 del proyecto correspondiente. No uses una versión x86-64.
4. Actualiza un componente cada vez, conservando la versión anterior para poder volver atrás.
5. Prueba la apertura del catálogo, un juego de cada sistema afectado, los controles, el sonido y una partida guardada antes de retirar la copia anterior.

Detalles de esta instalación que hay que respetar:

- **ES-DE:** el lanzador ejecuta `ES-DE/squashfs-root/AppRun`. Cambiar únicamente `ES-DE-aarch64.AppImage` no actualiza lo que se abre. Hay que preparar la nueva extracción y mantener `settings` y `custom_systems`. Conserva el argumento `--home /home/ale/Games/Emuladores` y el ajuste `MESA_GL_VERSION_OVERRIDE=3.3` del lanzador.
- **RetroArch y núcleos:** están extraídos localmente en `RetroArch/local`, con el ejecutable en `usr/bin/retroarch` y los núcleos en `usr/lib/aarch64-linux-gnu/libretro`. Hay que comprobar sus dependencias para Debian ARM64 y conservar `retroarch.cfg`, partidas y estados. El lanzador es `RetroArch/retroarch.sh`.
- **ARMSX2 oficial:** se abre desde `PS2/squashfs-root/AppRun`. Sustituir solamente `PS2/ARMSX2.AppImage` no cambia el ejecutable utilizado. Conserva `PS2/Datos`, `PS2/BIOS`, los juegos y los scripts de lanzamiento.
- **Compilación Pi 5:** es un componente experimental separado. Su procedimiento y dependencias están en `PS2/Compilacion-Pi5/LEEME.txt`; no se actualiza con el importador de paquetes.

Los estados de emulación pueden depender de la versión del emulador. Conserva también partidas guardadas desde el propio juego antes de actualizar.

## PS2 y las variantes experimentales

La biblioteca utiliza ARMSX2 oficial como opción predeterminada. Shadow usa su perfil OpenGL configurado. Para abrir directamente el emulador:

```bash
/home/ale/Games/Emuladores/PS2/Abrir-PS2.sh
```

Para abrir Shadow con su configuración habitual:

```bash
/home/ale/Games/Emuladores/PS2/Jugar-Shadow-of-the-Colossus.sh
```

La definición de PS2 también incluye dos emuladores alternativos: **ARMSX2 Pi5 (experimental)** y **ARMSX2 Pi5 - sin efectos (Shadow)**. Se eligen desde las opciones de emulador alternativo de ES-DE; si todavía no aparecen, vuelve a abrir la biblioteca.

La variante sin efectos está preparada únicamente para la edición de Shadow con CRC `C19A374E`. Sus parches no tienen todavía una validación funcional completa ni una mejora de FPS demostrada. La compilación experimental usa partidas separadas de la instalación oficial y puede presentar fallos. Conserva el emulador oficial como referencia.

## Si algo falla

- **No aparecen juegos nuevos:** comprueba que la descarga terminó, que el archivo quedó en la carpeta correcta y vuelve a abrir ES-DE. Otros sistemas o nombres de paquetes requieren configurar su importación.
- **Un juego vuelve inmediatamente al catálogo:** revisa el emulador asignado. Los registros de la biblioteca están en `ES-DE/logs/es_log.txt`; los del ARMSX2 oficial, en `PS2/Datos/ARMSX2/logs`.
- **No responde el mando:** configura los controles tanto en ES-DE como en el emulador del juego.
- **PS2 va lento:** la interfaz de biblioteca no elimina los límites de emulación de la Pi 5. La compilación experimental y los parches no tienen una mejora sostenida comprobada.
- **Una actualización falla:** restaura la versión anterior y los ajustes respaldados. Conserva las tarjetas de memoria y partidas actuales antes de restaurar datos antiguos.

## Incorporación de Arcade (19 de octubre)

Se añadieron 375 archivos del paquete MAME 2003 Plus, cuyo ZIP exterior pasó la comprobación de integridad. Los ZIP individuales se conservan sin descomprimir, con sus nombres originales; el paquete completo está en `Archivos`. El núcleo ARM64 se obtuvo del servidor oficial de Libretro.

Pac-Man, Street Fighter II y 1942 cargaron con salida normal y generaron capturas en `RetroArch/Pruebas/arcade-*.png`. Es una comprobación de arranque, no una prueba completa de jugabilidad: algunos muestran el aviso inicial de MAME que requiere confirmación. Los demás títulos no se han probado individualmente.

Los juegos Arcade deben corresponder a la versión del núcleo; algunos pueden necesitar archivos padre o BIOS junto al ZIP del juego. Documentación: https://docs.libretro.com/library/mame2003_plus/

Cierra y vuelve a abrir la biblioteca para que aparezca la consola Arcade. El importador ya reconoce futuros paquetes con el mismo nombre.

## Carátulas

Las carátulas se guardan en `ES-DE/downloaded_media/<sistema>/covers`, con el nombre del archivo del juego y extensión `.png`. ES-DE las reconoce directamente; no es necesario modificar las ROMs ni los archivos de partidas.

Para buscar carátulas de juegos añadidos después, ejecuta:

```bash
/home/ale/Games/Emuladores/Actualizar-caratulas.sh
```

El proceso consulta la colección pública de Libretro, omite imágenes que ya existen y registra resultados y fuentes por juego en `ES-DE/caratulas-informe.json`. Si no encuentra la misma edición, puede utilizar una carátula del mismo título de otra región o revisión; queda indicado en el informe. Los títulos sin coincidencia se dejan pendientes. Al terminar, vuelve a abrir la biblioteca si las imágenes todavía no aparecen.

También puedes añadir manualmente una imagen PNG en la carpeta `covers` de la consola, usando exactamente el nombre del juego sin su extensión original. Ejemplo: `ROMs/arcade/pacman.zip` utiliza `ES-DE/downloaded_media/arcade/covers/pacman.png`.

### Actualizar juegos y carátulas con un solo comando

```bash
/home/ale/Games/Emuladores/Actualizar-biblioteca.sh
```

Primero importa los paquetes terminados y después busca las carátulas. Para actualizar únicamente las imágenes utiliza `Actualizar-caratulas.sh`. El registro de las descargas queda en `ES-DE/caratulas-descarga.log`. Puedes repetir el comando después de una interrupción: conserva las imágenes descargadas y reintenta las pendientes. Un bloqueo impide ejecutar dos procesos de carátulas a la vez. Estos scripts no actualizan las versiones de los emuladores.

También está disponible **Actualizar biblioteca de juegos** en el menú de aplicaciones. Abre una terminal con el progreso de importación y descarga. Es una actualización manual con un solo lanzamiento; no hay una tarea periódica en segundo plano.

## Incorporación de Neo Geo (19 de octubre)

Se importaron 138 juegos de `SNK - NEO GEO.zip`, conservado en `Archivos`. La BIOS incluida en ese paquete se guardó en `RetroArch/BIOS/fbneo/neogeo.zip`, separada de los juegos del catálogo. FinalBurn Neo es el núcleo configurado para esta consola. Se comprobó el arranque durante 600 fotogramas y la generación de capturas de Metal Slug, The King of Fighters 98 y Garou. Los demás juegos no se han probado individualmente.

Los scripts `Actualizar-biblioteca.sh` y `Actualizar-caratulas.sh` incluyen Neo Geo. Para ver la consola nueva vuelve a abrir ES-DE. La tarea de carátulas iniciada durante esta instalación se ejecuta como servicio temporal de usuario `caratulas-retro`; no configura una tarea periódica. Su progreso se consulta en `ES-DE/caratulas-descarga.log`.

Los controles actuales de uConsole se detallan en `CONTROLES-UCONSOLE.md`. En Fn + G, Start y Select usan sus botones físicos, [ es R y ] es L. Escape abre los menús tanto en la biblioteca como en RetroArch y PS2; en la biblioteca, Backspace permite volver.
