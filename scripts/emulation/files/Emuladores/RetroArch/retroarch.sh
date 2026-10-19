#!/bin/bash
unset MESA_GL_VERSION_OVERRIDE
exec /home/ale/Games/Emuladores/RetroArch/local/usr/bin/retroarch --config /home/ale/Games/Emuladores/RetroArch/retroarch.cfg "$@"
