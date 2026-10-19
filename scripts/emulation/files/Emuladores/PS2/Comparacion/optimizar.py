from pathlib import Path
import subprocess,time,json,re,signal
base=Path('/home/ale/Games/Emuladores/PS2')
out=base/'Comparacion/Optimizacion'
out.mkdir(exist_ok=True)
state=base/'Datos/ARMSX2/sstates/SCUS-97472 (C19A374E).resume.p2s'
results=[]
for label,blend,download in [('Base',1,0),('Mezcla-minima',0,0),('Sin-lecturas',0,2)]:
 renderer=12
 cfg=out/(label+'.ini')
 cfg.write_text('[EmuCore/GS]\nRenderer = '+str(renderer)+'\naccurate_blending_unit = '+str(blend)+'\nHWDownloadMode = '+str(download)+'\n\n[EmuCore]\nSaveStateOnShutdown = false\nAutosaveOnShutdown = false\n')
 log=out/(label+'.log')
 args=[str(base/'squashfs-root/AppRun'),'-datapath',str(base/'Datos'),'-gamecfg',str(cfg),'-logfile',str(log),'-nofullscreen','-statefile',str(state),'--',str(base/'Juegos/Shadow of the Colossus.iso')]
 print('INICIANDO',label,flush=True)
 with (out/(label+'-salida.log')).open('w') as stream:
  proc=subprocess.Popen(args,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
  start=time.monotonic()
  time.sleep(3)
  windows=json.loads(subprocess.check_output(['hyprctl','clients','-j']))
  for win in windows:
   if win['pid']==proc.pid:
    address='address:'+win['address']
    if not win['floating']: subprocess.run(['hyprctl','dispatch','togglefloating',address],stdout=subprocess.DEVNULL)
    subprocess.run(['hyprctl','dispatch','resizewindowpixel','exact 640 480,'+address],stdout=subprocess.DEVNULL)
    subprocess.run(['hyprctl','dispatch','movewindowpixel','exact 630 40,'+address],stdout=subprocess.DEVNULL)
    if not win['pinned']: subprocess.run(['hyprctl','dispatch','pin',address],stdout=subprocess.DEVNULL)
    subprocess.run(['hyprctl','dispatch','focuswindow',address],stdout=subprocess.DEVNULL)
  while time.monotonic()-start<50 and proc.poll() is None:
   time.sleep(1)
   elapsed=int(time.monotonic()-start)
   if elapsed==35:
    subprocess.run(['grim',str(out/(label+'.png'))],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  if proc.poll() is None:
   proc.terminate()
   try: proc.wait(timeout=8)
   except subprocess.TimeoutExpired: proc.kill();proc.wait()
 data=log.read_text(errors='replace') if log.exists() else ''
 samples=re.findall(r'PerfLog: ([0-9.]+) fps \| EE (\d+)% GS (\d+)% VU (\d+)% GPU (\d+)%',data)
 row={'temperature':Path('/sys/class/thermal/thermal_zone0/temp').read_text().strip(),'cpu_khz':Path('/sys/devices/system/cpu/cpufreq/policy0/scaling_cur_freq').read_text().strip(),'backend':label,'samples':samples,'exit':proc.returncode,'seconds':round(time.monotonic()-start,1),'paused':'(VMManager) Pausing' in data}
 results.append(row)
 (out/'resultados.json').write_text(json.dumps(results,indent=2))
 print(json.dumps(row),flush=True)
print('COMPARACION TERMINADA',flush=True)
