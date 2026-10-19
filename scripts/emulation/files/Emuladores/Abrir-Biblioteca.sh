#!/bin/bash
export MESA_GL_VERSION_OVERRIDE=3.3
exec /home/ale/Games/Emuladores/ES-DE/squashfs-root/AppRun --home /home/ale/Games/Emuladores --no-update-check "$@"
