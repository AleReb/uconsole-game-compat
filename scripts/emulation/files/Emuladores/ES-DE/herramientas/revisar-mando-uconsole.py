import ctypes as c, json, os, sys, time
os.environ['SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS']='1'
s=c.CDLL('/home/ale/Games/Emuladores/ES-DE/AppDir/usr/lib/libSDL2-2.0.so.0')
class GUID(c.Structure): _fields_=[('data',c.c_uint8*16)]
s.SDL_Init.argtypes=[c.c_uint32]
s.SDL_GetError.restype=c.c_char_p
s.SDL_JoystickNameForIndex.restype=c.c_char_p
s.SDL_JoystickGetDeviceGUID.restype=GUID
s.SDL_JoystickGetGUIDString.argtypes=[GUID,c.c_char_p,c.c_int]
s.SDL_JoystickOpen.restype=c.c_void_p
s.SDL_JoystickNumAxes.argtypes=[c.c_void_p]
s.SDL_JoystickNumButtons.argtypes=[c.c_void_p]
s.SDL_JoystickNumHats.argtypes=[c.c_void_p]
s.SDL_JoystickClose.argtypes=[c.c_void_p]
if '--tecla' in sys.argv:
 if s.SDL_Init(0x20):raise RuntimeError(s.SDL_GetError())
 s.SDL_CreateWindow.argtypes=[c.c_char_p,c.c_int,c.c_int,c.c_int,c.c_int,c.c_uint32];s.SDL_CreateWindow.restype=c.c_void_p
 s.SDL_CreateRenderer.argtypes=[c.c_void_p,c.c_int,c.c_uint32];s.SDL_CreateRenderer.restype=c.c_void_p
 s.SDL_SetRenderDrawColor.argtypes=[c.c_void_p,c.c_uint8,c.c_uint8,c.c_uint8,c.c_uint8]
 s.SDL_RenderClear.argtypes=[c.c_void_p];s.SDL_RenderPresent.argtypes=[c.c_void_p]
 s.SDL_SetWindowTitle.argtypes=[c.c_void_p,c.c_char_p]
 s.SDL_GetKeyName.argtypes=[c.c_int32];s.SDL_GetKeyName.restype=c.c_char_p
 s.SDL_DestroyRenderer.argtypes=[c.c_void_p];s.SDL_DestroyWindow.argtypes=[c.c_void_p]
 window=s.SDL_CreateWindow(b'Prueba uConsole: pulsa Backspace (Fn+G apagado y encendido)',0x2fff0000,0x2fff0000,720,260,4)
 if not window:raise RuntimeError(s.SDL_GetError())
 renderer=s.SDL_CreateRenderer(window,-1,0)
 event=c.create_string_buffer(56);end=time.monotonic()+45;records=[]
 print('VENTANA LISTA: pulsa Backspace con y sin Fn+G',flush=True)
 while time.monotonic()<end:
  while s.SDL_PollEvent(event):
   raw=event.raw;kind=int.from_bytes(raw[:4],'little')
   if kind==0x100:end=time.monotonic()
   if kind==0x300:
    code=int.from_bytes(raw[20:24],'little',signed=True);scan=int.from_bytes(raw[16:20],'little',signed=True)
    name=s.SDL_GetKeyName(code).decode()
    row={'tecla':name,'keycode':code,'scancode':scan};records.append(row);print(json.dumps(row),flush=True)
    s.SDL_SetWindowTitle(window,('Recibido: '+name+' | pulsa Backspace').encode())
  if renderer:s.SDL_SetRenderDrawColor(renderer,30,70,90,255);s.SDL_RenderClear(renderer);s.SDL_RenderPresent(renderer)
  time.sleep(.02)
 from pathlib import Path
 Path('/home/ale/Games/Emuladores/ES-DE/perfiles/prueba-backspace.json').write_text(json.dumps(records,indent=2))
 if renderer:s.SDL_DestroyRenderer(renderer)
 s.SDL_DestroyWindow(window);s.SDL_Quit();raise SystemExit()
if s.SDL_Init(0x200): raise RuntimeError(s.SDL_GetError())
if '--validar-mapping' in sys.argv:
 s.SDL_RWFromFile.argtypes=[c.c_char_p,c.c_char_p];s.SDL_RWFromFile.restype=c.c_void_p
 s.SDL_GameControllerAddMappingsFromRW.argtypes=[c.c_void_p,c.c_int]
 rw=s.SDL_RWFromFile(b'/home/ale/Games/Emuladores/ES-DE/controllers/es_controller_mappings.cfg',b'rb')
 print('Mapeos cargados:',s.SDL_GameControllerAddMappingsFromRW(rw,1),flush=True)
 s.SDL_GameControllerOpen.argtypes=[c.c_int];s.SDL_GameControllerOpen.restype=c.c_void_p
 s.SDL_GameControllerClose.argtypes=[c.c_void_p]
 print('Reconocido como GameController:',bool(s.SDL_IsGameController(0)),flush=True)
 controller=s.SDL_GameControllerOpen(0)
 print('Apertura GameController:',bool(controller),flush=True)
 if controller:
  class BindValue(c.Union):_fields_=[('button',c.c_int),('axis',c.c_int),('hat',c.c_int*2)]
  class Bind(c.Structure):_fields_=[('kind',c.c_int),('value',BindValue)]
  s.SDL_GameControllerGetBindForButton.argtypes=[c.c_void_p,c.c_int];s.SDL_GameControllerGetBindForButton.restype=Bind
  for label,button in [('Start',6),('Select',4)]:
   binding=s.SDL_GameControllerGetBindForButton(controller,button)
   print(json.dumps({'accion':label,'tipo_binding':binding.kind,'boton_fisico':binding.value.button}),flush=True)
  s.SDL_GameControllerClose(controller)
for i in range(s.SDL_NumJoysticks()):
 j=s.SDL_JoystickOpen(i); g=c.create_string_buffer(33)
 s.SDL_JoystickGetGUIDString(s.SDL_JoystickGetDeviceGUID(i),g,33)
 print(json.dumps({'index':i,'name':s.SDL_JoystickNameForIndex(i).decode(),'guid':g.value.decode(),'axes':s.SDL_JoystickNumAxes(j),'buttons':s.SDL_JoystickNumButtons(j),'hats':s.SDL_JoystickNumHats(j)}))
 if '--capturar' in sys.argv and s.SDL_JoystickNumButtons(j)==11:
  s.SDL_JoystickGetAxis.argtypes=[c.c_void_p,c.c_int]; s.SDL_JoystickGetAxis.restype=c.c_int16
  s.SDL_JoystickGetButton.argtypes=[c.c_void_p,c.c_int];s.SDL_JoystickGetButton.restype=c.c_uint8
  end=time.monotonic()+40; start=time.monotonic(); previous=None
  records=[]
  print('CAPTURA DE MANDO ACTIVA: 40 segundos',flush=True)
  while time.monotonic()<end:
   s.SDL_JoystickUpdate()
   axes=[s.SDL_JoystickGetAxis(j,k) for k in range(2)]
   buttons=[k for k in range(11) if s.SDL_JoystickGetButton(j,k)]
   state=(axes,buttons)
   if state!=previous:
    row={'segundos':round(time.monotonic()-start,2),'ejes':axes,'botones':buttons}
    print(json.dumps(row),flush=True);records.append(row);previous=state
   time.sleep(.02)
  from pathlib import Path
  Path('/home/ale/Games/Emuladores/ES-DE/perfiles/prueba-mando-real.json').write_text(json.dumps(records,indent=2))
 s.SDL_JoystickClose(j)
s.SDL_Quit()
