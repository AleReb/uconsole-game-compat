# Biblioteca retro en uConsole: ES-DE, RetroArch y PS2

Configuración guardada el 19 de octubre de 2026 para Debian ARM64 con escritorio
Hyprland/Wayland y GPU V3D. La biblioteca funciona dentro del sistema instalado.
Los archivos reproducibles están en [scripts/emulation](../scripts/emulation/README.md).

## Restaurar lo configurado

Cierra ES-DE y los emuladores. Desde la raíz de este repositorio:

```bash
python3 scripts/emulation/restore.py --dry-run
python3 scripts/emulation/restore.py
```

La primera ejecución comprueba los hashes y muestra el plan. La segunda instala
los scripts y ajustes en `~/Games/Emuladores` y los accesos en el menú de
aplicaciones. Antes de reemplazar un archivo distinto guarda su copia en
`~/Games/Emuladores/Respaldos-configuracion/<fecha>/`.

Para restaurar únicamente la configuración de controles y preferencias:

```bash
python3 scripts/emulation/restore.py --only controls --dry-run
python3 scripts/emulation/restore.py --only controls
```

Se puede elegir otra ubicación con `--target` y otro directorio de accesos con
`--applications-dir`. El restaurador adapta las rutas de la instalación original.
No ejecuta pruebas, no descarga juegos ni instala automáticamente los emuladores.

## Componentes y lanzadores

| Componente | Configuración guardada |
| --- | --- |
| ES-DE 3.5.0 ARM64 | Sistemas personalizados, preferencias, teclado y perfil SDL GameController |
| RetroArch 1.20 | GL, PulseAudio, perfil uConsole, partidas y estados en carpetas locales |
| Game Boy | Gambatte |
| Game Boy Color / Advance | mGBA |
| SNES | Snes9x |
| Arcade | MAME 2003 Plus |
| Neo Geo | FinalBurn Neo |
| PS2 | ARMSX2 oficial y perfiles experimentales independientes |

Los accesos se llaman **Biblioteca de juegos retro** y **Actualizar biblioteca de
juegos**. Los comandos habituales son:

```bash
~/Games/Emuladores/Abrir-Biblioteca.sh
~/Games/Emuladores/Actualizar-biblioteca.sh
~/Games/Emuladores/Actualizar-caratulas.sh
```

`Abrir-Biblioteca.sh` conserva `MESA_GL_VERSION_OVERRIDE=3.3` para ES-DE en esta
instalación. Los lanzadores de RetroArch y PS2 retiran esa variable antes de
abrir los emuladores. La interfaz utiliza el AppRun **extraído**, por lo que
reemplazar solo el AppImage no actualiza el ejecutable que se abre.

Los binarios se suministran aparte: ES-DE en `ES-DE/squashfs-root/AppRun`,
RetroArch en `RetroArch/local/usr/bin/retroarch`, los núcleos en
`RetroArch/local/usr/lib/aarch64-linux-gnu/libretro` y ARMSX2 en
`PS2/squashfs-root/AppRun`. En la instalación de referencia `squashfs-root` de
ES-DE es un enlace a `AppDir`. Los emuladores, dependencias y núcleos no están
incluidos en este repositorio.

## Controles finales: Fn + G

El firmware QMK usado como referencia distingue Fn + G (mando) de Shift + Fn + G
(modo de juego por teclado). El GUID observado por SDL de ES-DE es
`0300de1fedfe00000000000011010000`: dos ejes, once botones y nombre de hardware
`Clockwork uConsole Keyboard`.

| Control físico | Función |
| --- | --- |
| Cruceta | Navegar |
| A / B | Aceptar / volver |
| Start | Start; menú de ES-DE |
| Select | Select; opciones de lista de ES-DE |
| `[` | R, hombro derecho |
| `]` | L, hombro izquierdo |
| Escape | Abrir menú de biblioteca o emulador |

Los Start/Select son los botones físicos, **no** los corchetes. El perfil SDL
normaliza los botones raw 5/4 a Start/Back, y 6/7 a L/R. Los ejes raw 1 y 0 se
traducen a cruceta vertical y horizontal. ES-DE necesita tanto
`controllers/es_controller_mappings.cfg` como una entrada `type="controller"`
en `settings/es_input.xml`; el antiguo formato `joystick` no basta.

El teclado complementa el mando: Enter acepta, Escape abre el menú y los
corchetes son L/R. Los Shift físicos L/R conservan accesos de navegación en
ES-DE. RetroArch tiene su perfil independiente `Autoconfig/sdl2`; en modo de
teclado usa Enter/Shift derecho para Start/Select y los corchetes para L/R.

Backspace está asignado a volver en ES-DE, pero el usuario informó que no hace
nada allí y que sí borra texto en otras aplicaciones. **Ese problema sigue
pendiente**: la ventana de diagnóstico no recibió pulsaciones y no se ha
confirmado una corrección. B permite volver con el mando.

El diagnóstico guardado puede repetirse con:

```bash
python3 ~/Games/Emuladores/ES-DE/herramientas/revisar-mando-uconsole.py --tecla
```

Abre una ventana durante 45 segundos para probar Backspace con y sin Fn + G.
`--validar-mapping` comprueba los enlaces SDL y `--capturar` registra únicamente
ejes y botones del mando durante 40 segundos.

Escape en RetroArch se asignó a `input_menu_toggle` y se desasignó de
`input_exit_emulator`; desde el menú principal, Quit RetroArch regresa al
catálogo. PS2 ya tenía Escape como OpenPauseMenu. La prueba que envió Escape
desde Hyprland no demuestra la apertura de menú con el controlador udev;
se registra esa limitación en `validation.json`.

## Juegos nuevos y carátulas

`Actualizar-biblioteca.sh` importa paquetes completos y después busca
carátulas. El importador reconoce los paquetes nombrados Game Boy, Game Boy
Color, Game Boy Advance, SNES, Arcade MAME 2003 Plus, SNK Neo Geo y el archivo
7z de Burnout configurado. Deja las descargas `.crdownload` sin tocar y
conserva los paquetes del usuario en `Archivos` o `PS2/Instaladores`.

Los ZIP individuales se conservan para abrirlos desde sus núcleos. La BIOS
Neo Geo proporcionada por el usuario se separa del catálogo y se coloca en
`RetroArch/BIOS/fbneo`. No se proporciona ninguna BIOS aquí.

El script de carátulas consulta la colección pública de Libretro, busca por
título y región y conserva un informe con las fuentes. No sobrescribe por
defecto las imágenes existentes. Algunas descargas fallaron y se observó una
carátula de Burnout vacía; los metadatos no deben interpretarse como una
garantía de que todas las imágenes sean válidas. Las imágenes no se guardan en
este repositorio: se vuelven a obtener con el script.

El inventario local de referencia tenía 1.240 entradas: 150 GB, 100 GBC,
150 GBA, 325 SNES, 375 Arcade, 138 Neo Geo y dos PS2. Son recuentos de archivos,
no una lista de compatibilidad completamente probada. Se comprobó el arranque
de un título por sistema Nintendo, tres Arcade y tres Neo Geo.

## PS2 y compilación experimental

El perfil habitual de Shadow usa OpenGL, resolución nativa y mezcla mínima.
Vulkan también está disponible. Las muestras obtenidas en escenas distintas
no permiten declarar una mejora sostenida ni recomendar la compilación local
por un porcentaje de FPS.

En `files/Emuladores/PS2/Compilacion-Pi5` quedan el script de compilación, las
dependencias anotadas, los perfiles y el diff de teclado/pausa del frontend SDL.
Base: ARMSX2 `0d525e4bdb02c1111dc47e313ee460481c11874d`. Se usaron clang 19,
`-mcpu=cortex-a76 -march=armv8.2-a+crypto`, Release y ThinLTO. La compilación
oficial ya usaba LTO. El helper espera las dependencias locales previamente
preparadas; no es un instalador completo desde cero.

`interfaz-pi5.patch` se aplica con `git apply` sobre esa revisión del código
fuente. El diff modifica código del proyecto ARMSX2 y conserva su licencia
upstream; debe distribuirse y usarse conforme a esa licencia. El perfil
experimental sin efectos contiene cuatro escrituras PNACH para Shadow
SCUS-97472, CRC C19A374E, atribuidas a Gabominated. No modifica la ISO; su
mejora y estabilidad no están verificadas. La compilación experimental usa
datos de partida separados del emulador oficial.

## Actualizar los programas

El importador actualiza el catálogo y las carátulas, no las versiones de los
emuladores. Para actualizar ES-DE, RetroArch, núcleos o ARMSX2: cerrar los
programas, respaldar configuración y partidas, preparar una versión ARM64,
actualizar el ejecutable extraído y comprobar un juego y los controles antes
de retirar la versión anterior. Mantener las carpetas de datos del usuario.

La guía de uso completa y el mapa de controles quedan también en los archivos
restaurables `GUIA-DE-JUEGOS.md` y `CONTROLES-UCONSOLE.md`.

Fuentes: [ES-DE](https://es-de.org/),
[configuración de mandos de RetroArch](https://docs.libretro.com/guides/controller-autoconfiguration/),
[carátulas de Libretro](https://github.com/libretro-thumbnails/libretro-thumbnails),
[ARMSX2](https://github.com/ARMSX2/ARMSX2),
[teclado QMK de referencia](https://github.com/AleReb/qmk-uconsole),
[parches de Gabominated](https://github.com/Gabominated/PCSX2/blob/main/PCSX2%20Patches/SCUS-97472_C19A374E.pnach).
