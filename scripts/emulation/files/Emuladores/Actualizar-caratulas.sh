#!/bin/bash
set -euo pipefail
base=/home/ale/Games/Emuladores
python3 -u "$base/actualizar-caratulas.py" 2>&1 | tee -a "$base/ES-DE/caratulas-descarga.log"
