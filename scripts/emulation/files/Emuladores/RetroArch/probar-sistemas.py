from pathlib import Path
import subprocess,json
root=Path('/home/ale/Games/Emuladores/RetroArch');out=root/'Pruebas';out.mkdir(exist_ok=True)
results=[]
for system,core in [('gb','gambatte'),('gbc','gambatte'),('gba','mgba'),('snes','snes9x')]:
 files=sorted((root.parent/'ROMs'/system).glob('*.zip'))
 rom=next((p for p in files if 'Kirby' in p.name),files[0])
 args=[str(root/'retroarch.sh'),'--verbose','--max-frames=180','--max-frames-ss','--max-frames-ss-path='+str(out/(system+'.png')),'-L',str(root/'local/usr/lib/aarch64-linux-gnu/libretro'/(core+'_libretro.so')),str(rom)]
 with (out/(system+'.log')).open('w') as f:
  try:r=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT,timeout=30);code=r.returncode
  except subprocess.TimeoutExpired:code='timeout'
 row={'sistema':system,'juego':rom.name,'salida':code,'captura':(out/(system+'.png')).exists()}
 results.append(row);print(json.dumps(row),flush=True)
(out/'resultados.json').write_text(json.dumps(results,indent=2))
