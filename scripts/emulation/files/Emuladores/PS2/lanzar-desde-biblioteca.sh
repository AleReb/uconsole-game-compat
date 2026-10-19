#!/bin/bash
unset MESA_GL_VERSION_OVERRIDE
case "${1##*/}" in
  *Shadow*Colossus*) exec /home/ale/Games/Emuladores/PS2/Jugar-Shadow-of-the-Colossus.sh ;;
  *) exec /home/ale/Games/Emuladores/PS2/Abrir-PS2.sh -fastboot -fullscreen -- "$1" ;;
esac
