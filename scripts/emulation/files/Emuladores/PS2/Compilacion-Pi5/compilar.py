from pathlib import Path
import os,subprocess,json,time
root=Path('/home/ale/Games/Emuladores/PS2/Compilacion-Pi5')
src=root.parent/'ARMSX2-Pi5-src'
prefix=root/'local/usr'
env=os.environ.copy()
env['PKG_CONFIG_PATH']=str(prefix/'lib/aarch64-linux-gnu/pkgconfig')+':'+str(prefix/'lib/pkgconfig')+':'+str(prefix/'share/pkgconfig')
env['LD_LIBRARY_PATH']=str(prefix/'lib/aarch64-linux-gnu')+':'+str(prefix/'lib')
env['CMAKE_BUILD_PARALLEL_LEVEL']='2'
(root/'entorno.json').write_text(json.dumps({k:env[k] for k in ['PKG_CONFIG_PATH','LD_LIBRARY_PATH']}))
def run(label,args):
 print(label,flush=True)
 (root/'estado.txt').write_text(label+'\n')
 with (root/(label+'.log')).open('w') as f:r=subprocess.run(args,env=env,stdout=f,stderr=subprocess.STDOUT)
 if r.returncode:print('FALLO',label,r.returncode,flush=True);raise SystemExit(r.returncode)
common=['-G','Ninja','-DCMAKE_BUILD_TYPE=Release','-DCMAKE_INSTALL_PREFIX='+str(prefix),'-DCMAKE_PREFIX_PATH='+str(prefix),'-DCMAKE_C_COMPILER=clang','-DCMAKE_CXX_COMPILER=clang++']
for name,version,flags in [('plutovg','1.3.2',['-DPLUTOVG_BUILD_EXAMPLES=OFF']),('plutosvg','0.0.7',['-DPLUTOSVG_BUILD_EXAMPLES=OFF','-DPLUTOSVG_ENABLE_FREETYPE=ON'])]:
 build=root/('build-'+name)
 run('configurar-'+name,['cmake','-S',str(root/'fuentes'/(name+'-'+version)),'-B',str(build)]+common+['-DBUILD_SHARED_LIBS=ON']+flags)
 run('compilar-'+name,['cmake','--build',str(build),'--parallel','2'])
 run('instalar-'+name,['cmake','--install',str(build)])
args=['cmake','-S',str(src),'-B',str(root/'build-pi5')]+common+[
 '-DCMAKE_C_FLAGS=-mcpu=cortex-a76 -march=armv8.2-a+crypto',
 '-DCMAKE_CXX_FLAGS=-mcpu=cortex-a76 -march=armv8.2-a+crypto',
 '-DCMAKE_INTERPROCEDURAL_OPTIMIZATION=ON','-DLTO_PCSX2_CORE=ON',
 '-DCMAKE_EXE_LINKER_FLAGS=-fuse-ld=lld','-DCMAKE_SHARED_LINKER_FLAGS=-fuse-ld=lld',
 '-DENABLE_QT_UI=OFF','-DENABLE_SDL_FRONTEND=ON','-DENABLE_TESTS=OFF','-DENABLE_RECOMPILER_TEST_HOOKS=OFF',
 '-DENABLE_GS_DEBUG_LABELS=OFF','-DENABLE_SETCAP=OFF','-DUSE_BACKTRACE=OFF',
 '-DX11_API=ON','-DWAYLAND_API=ON','-DCMAKE_BUILD_RPATH='+env['LD_LIBRARY_PATH'].replace(':',';'),
 '-DCMAKE_INCLUDE_PATH='+str(prefix/'include')+';'+str(prefix/'include/aarch64-linux-gnu'),
 '-DCMAKE_LIBRARY_PATH='+str(prefix/'lib/aarch64-linux-gnu')+';'+str(prefix/'lib')]
run('configurar-armsx2',args)
run('compilar-armsx2',['nice','-n','10','cmake','--build',str(root/'build-pi5'),'--target','pcsx2-sdl','--parallel','2'])
(root/'estado.txt').write_text('COMPILACION TERMINADA\n')
print('COMPILACION TERMINADA',flush=True)
