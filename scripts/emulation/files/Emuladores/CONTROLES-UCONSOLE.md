# Controles uConsole de la biblioteca

Activa el modo de mando con **Fn + G**. ES-DE reconoce **Clockwork uConsole FnG**.

| Botón físico | Función |
| --- | --- |
| Cruceta | Navegar |
| A | Aceptar / abrir juego |
| B | Volver / cancelar |
| X / Y | Acciones que indica ES-DE |
| Start | Start / menú principal |
| Select | Select / opciones de lista |
| [ | R, hombro derecho |
| ] | L, hombro izquierdo |
| Escape | Menú |
| Backspace | Volver en ES-DE; tecla física en diagnóstico |

Los botones físicos Start/Select vuelven a usarse como tales; los corchetes son L/R. En ES-DE se conservan también los L/R superiores por Shift izquierdo/derecho. RetroArch usa el mismo mapa de mando: Start=botón 5, Select=botón 4, L=botón 6 (]), R=botón 7 ([).

Sin Fn + G se dispone de flechas, Enter para aceptar, Escape para menú y Backspace para volver en ES-DE; ]/[ siguen asignados a L/R. En RetroArch, fuera del modo de mando, Enter es Start y Shift derecho es Select.

Escape abre el menú en RetroArch, sin terminar directamente el proceso; para regresar al catálogo, vuelve al menú principal y elige Quit RetroArch. PS2 conserva Escape para OpenPauseMenu en el emulador oficial y en las variantes Pi 5 y Aether.

Archivos: `ES-DE/controllers/es_controller_mappings.cfg`, `ES-DE/settings/es_input.xml`, `RetroArch/Autoconfig/sdl2/Clockwork_uConsole_FnG.cfg` y `RetroArch/retroarch.cfg`. Los perfiles de referencia están en `ES-DE/perfiles` y los respaldos en `ES-DE/settings/respaldos`. La prueba de Backspace se guarda en `ES-DE/perfiles/prueba-backspace.json` cuando se realiza.

Los cambios se cargan al volver a abrir la biblioteca o el emulador correspondiente. Estos controles de biblioteca y RetroArch no sustituyen los controles propios de PS2.
