#!/usr/bin/env python3
"""Restore the recorded emulator configuration, launchers and maintenance tools."""
import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', type=Path, default=Path.home() / 'Games/Emuladores')
    parser.add_argument('--applications-dir', type=Path,
                        default=Path.home() / '.local/share/applications')
    parser.add_argument('--only', choices=['all', 'controls'], default='all')
    parser.add_argument('--dry-run', action='store_true', help='Validate and list changes without writing')
    args = parser.parse_args()
    package = Path(__file__).resolve().parent
    manifest = json.loads((package / 'manifest.json').read_text())
    target = args.target.expanduser().resolve()
    applications = args.applications_dir.expanduser().resolve()
    entries = [entry for entry in manifest['files']
               if args.only == 'all' or entry['group'] == 'controls']
    plans = []
    # Validate the entire selected payload before changing any installed file.
    for entry in entries:
        relative = Path(entry['path'])
        if relative.is_absolute() or '..' in relative.parts:
            raise SystemExit('Invalid manifest path: ' + str(relative))
        source = package / 'files' / relative
        if source.is_symlink() or not source.is_file():
            raise SystemExit('Missing or invalid source: ' + str(source))
        data = source.read_bytes()
        if hashlib.sha256(data).hexdigest() != entry['sha256']:
            raise SystemExit('Payload checksum mismatch: ' + str(relative))
        if relative.parts[0] == 'Emuladores':
            destination = target.joinpath(*relative.parts[1:])
            allowed_root = target
        elif relative.parts[0] == 'applications':
            destination = applications.joinpath(*relative.parts[1:])
            allowed_root = applications
        else:
            raise SystemExit('Unknown destination: ' + str(relative))
        if destination.is_symlink() or not destination.resolve().is_relative_to(allowed_root):
            raise SystemExit('Destination escapes its root through a symlink: ' + str(destination))
        text = data.decode('utf-8').replace('/home/ale/Games/Emuladores', str(target))
        text = text.replace('/home/ale', str(Path.home()))
        plans.append((entry, destination, text.encode('utf-8')))
    backup = target / 'Respaldos-configuracion' / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    changed = 0
    for entry, destination, data in plans:
        if destination.is_file() and destination.read_bytes() == data:
            # A correct script may still have lost its executable bit.
            if not args.dry_run:
                destination.chmod(entry['mode'])
            continue
        changed += 1
        print(('WOULD RESTORE ' if args.dry_run else 'RESTORE ') + str(destination))
        if args.dry_run:
            continue
        if destination.exists():
            if not destination.is_file():
                raise SystemExit('Destination is not a regular file: ' + str(destination))
            saved = backup / entry['path']
            saved.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(destination, saved)
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_name(destination.name + '.restore-tmp')
        # Do not follow a stale or externally supplied temporary symlink.
        descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, entry['mode'])
        with os.fdopen(descriptor, 'wb') as output:
            output.write(data)
        temporary.replace(destination)
        destination.chmod(entry['mode'])
    if not args.dry_run and args.only == 'all':
        for system in ['gb', 'gbc', 'gba', 'snes', 'arcade', 'neogeo']:
            (target / 'ROMs' / system).mkdir(parents=True, exist_ok=True)
        (target / 'Archivos').mkdir(exist_ok=True)
        (target / 'PS2/Juegos').mkdir(parents=True, exist_ok=True)
        ps2 = target / 'ROMs/ps2'
        if not ps2.exists() and not ps2.is_symlink():
            ps2.symlink_to('../PS2/Juegos', target_is_directory=True)
    print(f'Validated {len(plans)} files; {changed} changes' + (' (dry run).' if args.dry_run else '.'))
    if backup.exists():
        print('Previous files saved in: ' + str(backup))
    if not args.dry_run:
        print('Restart ES-DE and any emulator to load the restored configuration.')
        print('Emulator binaries, cores, games and BIOS must already be supplied separately.')


if __name__ == '__main__':
    main()
