from pathlib import Path
import subprocess,time,json
root=Path('/home/ale/Games/Emuladores/RetroArch');out=root/'Pruebas'
rom=next((root.parent/'ROMs/gb').glob('*Kirby*.zip'))
log=(out/'menu-escape.log').open('w')
p=subprocess.Popen([str(root/'retroarch.sh'),'--verbose','-L',str(root/'local/usr/lib/aarch64-linux-gnu/libretro/gambatte_libretro.so'),str(rom)],stdout=log,stderr=subprocess.STDOUT)
try:
 address=None
 for _ in range(60):
  if p.poll() is not None:raise RuntimeError('RetroArch terminó antes de la prueba')
  clients=json.loads(subprocess.check_output(['hyprctl','-j','clients'],text=True))
  match=next((x for x in clients if x.get('pid')==p.pid),None)
  if match:address=match['address'];break
  time.sleep(.2)
 if not address:raise RuntimeError('No se encontró la ventana de prueba')
 time.sleep(2)
 result=subprocess.run(['hyprctl','dispatch','sendshortcut',',Escape,address:'+address],capture_output=True,text=True)
 if result.returncode:raise RuntimeError(result.stderr or result.stdout)
 time.sleep(1)
 alive=p.poll() is None
 if not alive:raise RuntimeError('Escape cerró el emulador')
 subprocess.run(['grim',str(out/'menu-escape.png')],check=True)
 print(json.dumps({'escape_no_cierra_juego':alive,'envio_tecla':result.stdout.strip(),'captura':str(out/'menu-escape.png')}),flush=True)
finally:
 p.terminate()
 try:p.wait(timeout=8)
 except subprocess.TimeoutExpired:p.kill();p.wait()
 log.close()
