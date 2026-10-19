#!/bin/bash
set -euo pipefail
base=/home/ale/Games/Emuladores
"$base/Actualizar-paquetes.sh"
"$base/Actualizar-caratulas.sh"
echo 'Actualización terminada. Vuelve a abrir la biblioteca para ver los juegos y las carátulas nuevas.'
