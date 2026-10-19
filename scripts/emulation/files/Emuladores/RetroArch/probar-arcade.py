from pathlib import Path
import json
import subprocess

root = Path('/home/ale/Games/Emuladores/RetroArch')
out = root / 'Pruebas'
results = []
for name in ['pacman', 'sf2', '1942']:
    rom = root.parent / 'ROMs/arcade' / (name + '.zip')
    shot = out / ('arcade-' + name + '.png')
    args = [str(root / 'retroarch.sh'), '--verbose', '--max-frames=300',
            '--max-frames-ss', '--max-frames-ss-path=' + str(shot),
            '-L', str(root / 'local/usr/lib/aarch64-linux-gnu/libretro/mame2003_plus_libretro.so'), str(rom)]
    with (out / ('arcade-' + name + '.log')).open('w') as log:
        try:
            code = subprocess.run(args, stdout=log, stderr=subprocess.STDOUT, timeout=35).returncode
        except subprocess.TimeoutExpired:
            code = 'timeout'
    row = {'juego': rom.name, 'salida': code, 'captura': shot.exists()}
    results.append(row)
    print(json.dumps(row), flush=True)
(out / 'arcade-resultados.json').write_text(json.dumps(results, indent=2))
