#!/bin/bash
cd /home/ale/Games/Emuladores/PS2 || exit 1
exec ./squashfs-root/AppRun -datapath /home/ale/Games/Emuladores/PS2/Datos "$@"
