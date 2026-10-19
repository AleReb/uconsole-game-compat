#!/usr/bin/env python3
"""Importa carátulas públicas de Libretro sin modificar ajustes ni gamelists."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict, Counter
from urllib.request import Request, urlopen
from urllib.parse import quote, unquote
from html import unescape
import json
import fcntl
import re
import time
import unicodedata
import xml.etree.ElementTree as ET
from urllib.error import HTTPError

BASE = Path('/home/ale/Games/Emuladores')
MEDIA = BASE / 'ES-DE/downloaded_media'
CACHE = BASE / 'ES-DE/indices-caratulas'
CACHE.mkdir(parents=True, exist_ok=True)
SYSTEMS = {
    'gb': 'Nintendo - Game Boy',
    'gbc': 'Nintendo - Game Boy Color',
    'gba': 'Nintendo - Game Boy Advance',
    'snes': 'Nintendo - Super Nintendo Entertainment System',
    'ps2': 'Sony - PlayStation 2',
    'arcade': 'MAME',
    'neogeo': 'MAME',
}
ALIASES = {
    'For the Frog the Bell Tolls': 'Kaeru no Tame ni Kane wa Naru',
    "Gargoyle's Quest II - The Demon Darkness": 'Makaimura Gaiden - The Demon Darkness',
    'Gen the Carpenter': 'Daiku no Gen-san - Kachikachi no Tonkachi ga Kachi',
    'Rhythm Heaven Silver': 'Rhythm Tengoku',
    'Dragon Quest III - And into the Legend...': 'Dragon Quest III - Soshite Densetsu e...',
    'Dragon Quest VI - Realms of Revelation': 'Dragon Quest VI - Maboroshi no Daichi',
    'Go for it! Goemon - The Twinkling Journey - The Reason I became a Dancer': 'Ganbare Goemon Kirakira Douchuu - Boku ga Dancer ni Natta Wake',
    'Go for it! Goemon 2 - The Strange General McGuinness': 'Ganbare Goemon 2 - Kiteretsu Shougun Magginesu',
    'Go for it! Goemon 3 - The Mecha Leg Hold of Jurokube Shishi': 'Ganbare Goemon 3 - Shishi Juurokubee no Karakuri Manjigatame',
    'King of Demons': 'Majuu Ou',
    'Mobile Suit Gundam Wing - Endless Duel': 'Shin Kidou Senki Gundam W - Endless Duel',
    'Mysterious Dungeon 2 - Shiren the Wanderer': 'Fushigi no Dungeon 2 - Fuurai no Shiren',
    'Torneco no Daibouken - Fushigi no Dungeon': 'Torneko no Daibouken - Fushigi no Dungeon',
    'Violinist of Hameln, The': 'Hameln no Violin Hiki',
}


def get(url):
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={'User-Agent': 'BibliotecaRetro-Covers/1.0'}), timeout=40) as response:
                return response.read()
        except Exception as error:
            if (isinstance(error, HTTPError) and error.code in {400, 401, 403, 404}) or attempt == 2:
                raise
            time.sleep(1 + attempt)


def norm(title):
    title = unicodedata.normalize('NFKD', title).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', title)


def title_key(title):
    return norm(re.split(r'\s*[\[(]', title)[0])


def load_index(system, library):
    folder = 'https://thumbnails.libretro.com/' + quote(library, safe='') + '/Named_Boxarts/'
    cached = CACHE / (system + '.html')
    if not cached.exists():
        data = get(folder)
        cached.write_bytes(data)
    source = cached.read_text()
    names = sorted(set(unquote(unescape(href)) for href in re.findall(r'href="([^"]+)"', source)
                       if href.lower().endswith('.png')))
    if not names:
        raise RuntimeError('Índice vacío: ' + system)
    exact = {norm(Path(name).stem): name for name in names}
    titles = defaultdict(list)
    for name in names:
        titles[title_key(Path(name).stem)].append(name)
    print(f'Índice {system}: {len(names)} imágenes', flush=True)
    return folder, exact, titles


def match(title, index):
    folder, exact, titles = index
    base_title = re.split(r'\s*[\[(]', title)[0]
    if base_title in ALIASES:
        title = title.replace(base_title, ALIASES[base_title], 1)
    direct = exact.get(norm(title))
    if direct:
        return folder + quote(direct, safe=''), direct, 'nombre exacto'
    candidates = titles.get(title_key(title), [])
    if not candidates:
        return None
    def rank(name):
        score = 0
        for region in ['USA', 'Europe', 'World', 'Japan']:
            if region.lower() in title.lower() and region.lower() in name.lower():
                score += 20
        if 'USA' in name:
            score += 3
        if 'Europe' in name:
            score += 2
        if any(x in name.lower() for x in ['proto', 'beta', 'demo', 'sample']):
            score -= 40
        return score, -len(name), name
    chosen = max(candidates, key=rank)
    return folder + quote(chosen, safe=''), chosen, 'mismo título; edición alternativa'


def download(row):
    dest = MEDIA / row['sistema'] / 'covers' / (row['archivo'] + '.png')
    if dest.exists():
        row['estado'] = 'existente'
        return row
    try:
        try:
            data = get(row['url'])
        except HTTPError as error:
            if error.code != 404:
                raise
            data = get(row['url_alternativa'])
        if not data.startswith(b'\x89PNG\r\n\x1a\n') or not data.endswith(b'\x00\x00\x00\x00IEND\xaeB\x60\x82') or len(data) < 100:
            raise ValueError('La respuesta no es una imagen PNG válida')
        dest.parent.mkdir(parents=True, exist_ok=True)
        temporary = dest.with_suffix('.png.part')
        temporary.write_bytes(data)
        temporary.replace(dest)
        row['estado'] = 'descargada'
    except Exception as error:
        row['estado'] = 'error'
        row['error'] = str(error)
    return row


def main():
    mamefile = BASE / 'ES-DE/AppDir/usr/share/es-de/resources/MAME/mamenames.xml'
    mameroot = ET.fromstring('<root>' + mamefile.read_text() + '</root>')
    mamenames = {x.findtext('mamename'): x.findtext('realname') for x in mameroot.findall('game')}
    old_mame = CACHE / 'mame2003-plus.xml'
    if old_mame.exists():
        mamenames.update({x.get('name'): x.findtext('description') for x in ET.parse(old_mame).getroot().findall('game')})
    indexes = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        pending = {pool.submit(load_index, s, library): s for s, library in SYSTEMS.items()}
        for future in as_completed(pending):
            indexes[pending[future]] = future.result()
    rows = []
    jobs = []
    for system in SYSTEMS:
        for rom in sorted((BASE / 'ROMs' / system).iterdir()):
            if not rom.is_file() or rom.suffix.lower() not in {'.zip', '.gb', '.gbc', '.gba', '.sfc', '.smc', '.iso', '.chd', '.cso'}:
                continue
            title = mamenames.get(rom.stem, rom.stem) if system in {'arcade', 'neogeo'} else rom.stem
            row = {'sistema': system, 'archivo': rom.stem, 'titulo': title}
            found = match(title, indexes[system])
            if found:
                repository = SYSTEMS[system].replace(' ', '_')
                raw_url = 'https://raw.githubusercontent.com/libretro-thumbnails/' + repository + '/master/Named_Boxarts/' + quote(found[1], safe='')
                row.update(url=raw_url, url_alternativa=found[0], imagen_origen=found[1], coincidencia=found[2])
                jobs.append(row)
            else:
                row['estado'] = 'sin coincidencia'
                rows.append(row)
    print(f'Coincidencias: {len(jobs)}; sin coincidencia: {len(rows)}', flush=True)
    with ThreadPoolExecutor(max_workers=6) as pool:
        pending = [pool.submit(download, row) for row in jobs]
        for count, future in enumerate(as_completed(pending), 1):
            rows.append(future.result())
            if count % 50 == 0:
                print(f'Procesadas {count}/{len(jobs)} carátulas', flush=True)
    summary = {}
    for system in SYSTEMS:
        summary[system] = dict(Counter(row['estado'] for row in rows if row['sistema'] == system))
    report = {'fuente': 'https://thumbnails.libretro.com/', 'resumen': summary, 'juegos': rows}
    (BASE / 'ES-DE/caratulas-informe.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)


if __name__ == '__main__':
    with (CACHE / 'descarga.lock').open('w') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit('Ya hay una actualización de carátulas en ejecución.')
        main()
