from pathlib import Path
import os,sys,json,fcntl,subprocess,signal
root=Path('/home/ale/Games/Emuladores/PS2/Compilacion-Pi5')
profile=sys.argv[1] if len(sys.argv)>1 else 'normal'
if profile not in ['normal','sin-efectos']:raise SystemExit('Perfil desconocido')
lock=(root/'sesion.lock').open('w')
try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
except BlockingIOError:raise SystemExit('La compilación Pi5 ya tiene una sesión abierta.')
config=root/'build-pi5/bin/inis/PCSX2.ini'
config.write_text((root/'perfiles'/(profile+'.ini')).read_text())
env=os.environ.copy();env.update(json.loads((root/'entorno.json').read_text()))
rom=Path(sys.argv[2]) if len(sys.argv)>2 else root.parent/'Juegos/Shadow of the Colossus.iso'
if not rom.is_file():raise SystemExit('No se encuentra el juego: '+str(rom))
args=[str(root/'build-pi5/bin/armsx2-sdl'),str(rom)]
p=subprocess.Popen(args,env=env)
signal.signal(signal.SIGTERM,lambda *_:p.terminate())
signal.signal(signal.SIGINT,lambda *_:p.send_signal(signal.SIGINT))
raise SystemExit(p.wait())
