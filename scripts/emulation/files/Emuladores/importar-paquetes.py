from pathlib import Path
import zipfile,shutil,json,datetime
base=Path('/home/ale/Games/Emuladores')
source=Path('/home/ale/Downloads')
known={'Nintendo - Game Boy':'gb','Nintendo - Game Boy Color':'gbc','Nintendo - Game Boy Advance':'gba','Nintendo - SNES':'snes','Arcade - Mame 2003 Plus':'arcade','SNK - NEO GEO':'neogeo'}
results=[]
for prefix,system in known.items():
 for pack in source.glob(prefix+'*.zip'):
  title=pack.stem.split(' (')[0]
  if title!=prefix:continue
  target=base/'ROMs'/system;target.mkdir(parents=True,exist_ok=True)
  archive=base/'Archivos'/pack.name
  with zipfile.ZipFile(pack) as z:
   bad=z.testzip()
   if bad:raise RuntimeError('Paquete dañado: '+pack.name+' / '+bad)
   for item in z.infolist():
    name=Path(item.filename).name
    if not name or not name.lower().endswith(('.zip','.gb','.gbc','.gba','.sfc','.smc')):continue
    if system=='neogeo' and name.lower()=='neogeo.zip':
     bios=base/'RetroArch/BIOS/fbneo/neogeo.zip';bios.parent.mkdir(parents=True,exist_ok=True)
     if not bios.exists():bios.write_bytes(z.read(item))
     continue
    dest=target/name
    if not dest.exists():dest.write_bytes(z.read(item))
  if not archive.exists():shutil.move(str(pack),str(archive))
  results.append({'paquete':archive.name,'sistema':system})
for pack in source.glob('Burnout 3 - Takedown*.7z'):
 archive=base/'PS2/Instaladores'/pack.name
 if not archive.exists():shutil.move(str(pack),str(archive))
 import subprocess
 iso=base/'PS2/Juegos/Burnout 3 - Takedown.iso'
 if not iso.exists():subprocess.run(['7z','x','-y','-o'+str(iso.parent),str(archive),'*.iso'],check=True)
 results.append({'paquete':archive.name,'sistema':'ps2'})
counts={s:len([p for p in (base/'ROMs'/s).iterdir() if p.is_file() and p.suffix.lower() in {'.zip','.gb','.gbc','.gba','.smc','.sfc','.iso','.chd','.cso'}]) for s in ['gb','gbc','gba','snes','ps2','arcade','neogeo'] if (base/'ROMs'/s).exists()}
report={'actualizado':datetime.datetime.now().isoformat(timespec='seconds'),'importados':results,'juegos':counts,'total':sum(counts.values())}
(base/'inventario.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
