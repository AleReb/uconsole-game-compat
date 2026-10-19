from pathlib import Path
import os,subprocess,time,json,re
base=Path('/home/ale/Games/Emuladores/PS2')
root=base/'Compilacion-Pi5'
out=root/'pruebas'
state=out/'estado-comparacion.p2s'
env=os.environ.copy()
profile=json.loads((root/'entorno.json').read_text())
results=[]
for label in ['Oficial','Pi5','Pi5-agrupacion']:
 log=out/(label+'.log')
 runenv=env.copy()
 if label=='Oficial':
  args=[str(base/'squashfs-root/AppRun'),'-datapath',str(base/'Datos'),'-gamecfg',str(base/'Datos/ARMSX2/gamesettings/Shadow-OpenGL.ini'),'-logfile',str(log),'-nofullscreen','-statefile',str(state),'--',str(base/'Juegos/Shadow of the Colossus.iso')]
 else:
  config=root/'build-pi5/bin/inis/PCSX2.ini'
  s=config.read_text()
  s=re.sub(r'CoalesceRenderPasses = .*','CoalesceRenderPasses = '+('true' if label.endswith('agrupacion') else 'false'),s)
  config.write_text(s)
  runenv.update(profile)
  args=[str(root/'build-pi5/bin/armsx2-sdl'),'--state-from-file',str(state),str(base/'Juegos/Shadow of the Colossus.iso')]
 print('INICIANDO',label,flush=True)
 with (out/(label+'-salida.log')).open('w') as stream:
  proc=subprocess.Popen(args,stdout=stream,stderr=subprocess.STDOUT,env=runenv,start_new_session=True)
  start=time.monotonic()
  time.sleep(4)
  for w in json.loads(subprocess.check_output(['hyprctl','clients','-j'])):
   if w['pid']==proc.pid:
    address='address:'+w['address']
    subprocess.run(['hyprctl','dispatch','focuswindow',address],stdout=subprocess.DEVNULL)
    if w['fullscreen']:subprocess.run(['hyprctl','dispatch','fullscreen','0'],stdout=subprocess.DEVNULL)
    if not w['floating']:subprocess.run(['hyprctl','dispatch','togglefloating',address],stdout=subprocess.DEVNULL)
    subprocess.run(['hyprctl','dispatch','resizewindowpixel','exact 640 480,'+address],stdout=subprocess.DEVNULL)
    subprocess.run(['hyprctl','dispatch','movewindowpixel','exact 630 40,'+address],stdout=subprocess.DEVNULL)
    if not w['pinned']:subprocess.run(['hyprctl','dispatch','pin',address],stdout=subprocess.DEVNULL)
    subprocess.run(['hyprctl','dispatch','focuswindow',address],stdout=subprocess.DEVNULL)
  while time.monotonic()-start<70 and proc.poll() is None:
   time.sleep(1)
   if int(time.monotonic()-start)==35:subprocess.run(['grim',str(out/(label+'.png'))],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if proc.poll() is None:
   proc.terminate()
   try:proc.wait(timeout=8)
   except subprocess.TimeoutExpired:proc.kill();proc.wait()
 if label!='Oficial':
  p=root/'build-pi5/bin/logs/emulog.txt'
  if p.exists():shutil_copy=p.read_text(errors='replace');log.write_text(shutil_copy)
 data=log.read_text(errors='replace') if log.exists() else ''
 stdout=(out/(label+'-salida.log')).read_text(errors='replace')
 samples=re.findall(r'PerfLog: ([0-9.]+) fps[^\n]*',data or stdout)
 row={'perfil':label,'samples_fps':samples,'exit':proc.returncode,'seconds':round(time.monotonic()-start,1)}
 results.append(row);(out/'resultados.json').write_text(json.dumps(results,indent=2));print(json.dumps(row),flush=True)
print('PRUEBA TERMINADA',flush=True)
