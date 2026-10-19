from pathlib import Path
import os,json,subprocess,time
root=Path('/home/ale/Games/Emuladores/PS2/Compilacion-Pi5')
env=os.environ.copy();env.update(json.loads((root/'entorno.json').read_text()))
args=['gdb','--batch','--nx','-ex','set pagination off','-ex','handle SIGSEGV nostop noprint pass','-ex','handle SIGBUS nostop noprint pass','-ex','run','-ex','thread apply all bt','--args',str(root/'build-pi5/bin/armsx2-sdl'),'--state-from-file',str(root/'pruebas/estado-comparacion.p2s'),str(root.parent/'Juegos/Shadow of the Colossus.iso')]
with (root/'depuracion-salida.log').open('w') as f:
 p=subprocess.Popen(args,env=env,stdout=f,stderr=subprocess.STDOUT)
 time.sleep(12)
 subprocess.run(['hyprctl','dispatch','focuswindow','class:^(armsx2-sdl)$'],stdout=subprocess.DEVNULL)
 subprocess.run(['hyprctl','dispatch','sendshortcut',', Escape, class:^(armsx2-sdl)$'],stdout=subprocess.DEVNULL)
 try:p.wait(timeout=25)
 except subprocess.TimeoutExpired:p.terminate();p.wait(timeout=5)
 print('Depuración terminada:',p.returncode)
